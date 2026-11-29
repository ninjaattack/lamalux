import hashlib
import hmac
import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from datetime import datetime, timedelta
from http.server import ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from wa_bot import cloud, server  # noqa: E402
from wa_bot.flow import T, Flow  # noqa: E402

NOW = datetime(2026, 12, 1, 10, 0)


def txt(s):
    return {"type": "text", "text": s, "media_id": ""}


class FlowTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.p = Path(self.d.name)
        self.f = Flow(self.p / "st.json", self.p / "t.jsonl")

    def tearDown(self):
        self.d.cleanup()

    def say(self, s, t=NOW, user="34600"):
        return self.f.handle(user, txt(s) if isinstance(s, str) else s, t)

    def test_breakdown_full_path(self):
        self.assertEqual(self.say("Hola")[0], [T["menu"]])
        self.assertEqual(self.say("7")[0], [T["menu_again"]])
        self.assertEqual(self.say("1")[0], [T["place"]])
        self.assertEqual(self.say("Hola, Lavandería Sol, Valencia")[0], [T["machine"]])   # «Hola» — не перезапуск
        self.say("Secadora LMX-25")
        self.assertEqual(self.say({"type": "image", "text": "", "media_id": "m1"})[0], [T["photo_ok"]])
        self.assertEqual(self.say("No calienta, error E21")[0], [T["urgency"]])
        out, _ = self.say("1")
        self.assertIn("Lavandería Sol", out[0])
        self.assertIn("secadora", out[0])
        out, ticket = self.say("1")
        self.assertEqual(ticket["id"], "R-20261201-001")
        self.assertEqual((ticket["kind"], ticket["machine"], ticket["stopped"], ticket["photos"]),
                         ("avería", "secadora", True, ["m1"]))
        self.assertIn("R-20261201-001", out[0])
        # следующий диалог того же человека начинается с меню, номер заявки растёт
        self.assertEqual(self.say("hola")[0], [T["menu"]])
        for s in ("2", "Lav X, Madrid", "3", "pierde agua", "Mapfre 123", "2"):
            self.say(s)
        _, t2 = self.say("1")
        self.assertEqual((t2["id"], t2["kind"], t2["insurance"], t2["machine"]),
                         ("R-20261201-002", "seguro", "Mapfre 123", "torre lavadora+secadora"))

    def test_human_handoff_and_restart_and_timeout(self):
        self.say("buenas")
        out, t = self.say("3")
        self.assertEqual(t["kind"], "persona")
        self.say("hola")
        self.say("1")
        out, _ = self.say("menu")
        self.assertEqual(out, [T["restart"], T["menu"]])
        self.say("1")
        out, _ = self.say("Lav", NOW + timedelta(hours=25))     # сутки молчал → заново
        self.assertEqual(out, [T["restart"], T["menu"]])

    def test_state_survives_restart(self):
        self.say("hola")
        self.say("1")
        f2 = Flow(self.p / "st.json", self.p / "t.jsonl")
        self.assertEqual(f2.handle("34600", txt("Lav Sol"), NOW)[0], [T["machine"]])


def payload(frm, body):
    return {"entry": [{"changes": [{"value": {"messages": [{"from": frm, "type": "text", "text": {"body": body}}]}}]}]}


class CloudTest(unittest.TestCase):
    def test_signature(self):
        b = b'{"a":1}'
        sig = "sha256=" + hmac.new(b"sec", b, hashlib.sha256).hexdigest()
        self.assertTrue(cloud.verify_signature("sec", b, sig))
        self.assertFalse(cloud.verify_signature("sec", b + b" ", sig))
        self.assertFalse(cloud.verify_signature("", b, sig))
        self.assertFalse(cloud.verify_signature("sec", b, ""))

    def test_parse(self):
        p = payload("346", "hola")
        p["entry"][0]["changes"][0]["value"]["messages"].append(
            {"from": "347", "type": "image", "image": {"id": "img9", "caption": "foto"}})
        p["entry"][0]["changes"].append({"value": {"statuses": [{"id": "x"}]}})
        self.assertEqual(cloud.parse_webhook(p), [("346", {"type": "text", "text": "hola", "media_id": "", "id": ""}),
                                                  ("347", {"type": "image", "text": "foto", "media_id": "img9", "id": ""})])

    def test_signature_non_ascii_header(self):
        self.assertFalse(cloud.verify_signature("sec", b"{}", "sha256=ñññ"))


class DedupTest(unittest.TestCase):
    def test_meta_redelivery_ignored(self):
        with tempfile.TemporaryDirectory() as d:
            f = Flow(Path(d) / "s.json", Path(d) / "t.jsonl")
            f.handle("1", dict(txt("hola"), id="wamid.A"), NOW)
            self.assertEqual(f.handle("1", dict(txt("1"), id="wamid.B"), NOW)[0], [T["place"]])
            self.assertEqual(f.handle("1", dict(txt("1"), id="wamid.B"), NOW), ([], None))   # повтор
            f.handle("1", dict(txt("Lav Sol"), id="wamid.C"), NOW)
            self.assertEqual(f.state["1"]["data"]["place"], "Lav Sol")


class ServerTest(unittest.TestCase):
    def test_webhook_end_to_end(self):
        cfg = {"WA_TOKEN": "t", "WA_PHONE_ID": "p", "WA_APP_SECRET": "sec", "WA_VERIFY_TOKEN": "vt"}
        sent = []
        with tempfile.TemporaryDirectory() as d:
            flow = Flow(Path(d) / "s.json", Path(d) / "t.jsonl")
            srv = ThreadingHTTPServer(("127.0.0.1", 0), server.make_handler(
                cfg, flow, send=lambda tok, pid, to, text: sent.append((to, text))))
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            try:
                ok = urllib.request.urlopen(f"{base}/?hub.mode=subscribe&hub.verify_token=vt&hub.challenge=42").read()
                self.assertEqual(ok, b"42")
                with self.assertRaises(urllib.error.HTTPError) as e:
                    urllib.request.urlopen(f"{base}/?hub.mode=subscribe&hub.verify_token=no&hub.challenge=42")
                self.assertEqual(e.exception.code, 403)
                body = json.dumps(payload("34600", "hola")).encode()
                good = "sha256=" + hmac.new(b"sec", body, hashlib.sha256).hexdigest()
                for sig, code in (("sha256=00", 401), (good, 200)):
                    req = urllib.request.Request(base, data=body, method="POST",
                                                 headers={"X-Hub-Signature-256": sig, "Content-Type": "application/json"})
                    try:
                        self.assertEqual(urllib.request.urlopen(req).status, code)
                    except urllib.error.HTTPError as ex:
                        self.assertEqual(ex.code, code)
                for _ in range(50):
                    if sent:
                        break
                    threading.Event().wait(0.02)
                self.assertEqual(sent, [("34600", T["menu"])])
            finally:
                srv.shutdown()
                srv.server_close()


if __name__ == "__main__":
    unittest.main()
