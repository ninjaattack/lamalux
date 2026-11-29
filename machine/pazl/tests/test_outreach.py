import email
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from base import calls, mail  # noqa: E402
from base.common import ref_code, row  # noqa: E402
from base.crm import CRM  # noqa: E402
from base.segments import SEG_CHAIN, SEG_COLADA, SEG_INDEP  # noqa: E402

TPL = ROOT / "офферы" / "шаблоны"
CFG = {"SMTP_HOST": "smtp.x", "SMTP_PORT": "465", "SMTP_USER": "u", "SMTP_PASSWORD": "p",
       "FROM_EMAIL": "ventas@lamalux.es", "FIRMANTE": "Carlos", "TELEFONO": "+34 600 000 000",
       "WEB": "lamalux.es", "FROM_NAME": "LamaLux", "PAUSE_MIN": "0", "PAUSE_MAX": "0"}
NOW = datetime(2026, 12, 1, 10, 0)


def lead(i, seg=SEG_INDEP, email_="", phone="", note="", kind="self", mobile=""):
    return row(key=f"ov:{i}", name=f"Lav {i}", segment=seg, kind=kind, email=email_ or f"l{i}@lav{i}.es",
               phone=phone, note=note, province="Valencia", city="Valencia", mobile=mobile, lat=39.4, lon=-0.3)


class CrmTest(unittest.TestCase):
    def test_persist_and_find_by_email_when_key_changes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "crm.json"
            c = CRM(p)
            c.event(lead(1), "email1", "independent_1", NOW)
            c.save()
            c2 = CRM(p)
            moved = dict(lead(1), key="g:new")              # после пересборки точку нашёл Google
            self.assertEqual(c2.stage(moved), "письмо 1")
            self.assertEqual(c2.last_event_at(moved, "email1"), NOW)

    def test_baja_is_sticky(self):
        with tempfile.TemporaryDirectory() as d:
            c = CRM(Path(d) / "crm.json")
            c.event(lead(1), "baja", "", NOW)
            c.event(lead(1), "email2", "", NOW)
            self.assertEqual(c.stage(lead(1)), "отписался")
            self.assertTrue(c.stopped(lead(1)))
            with self.assertRaises(ValueError):
                c.event(lead(1), "nonsense")


class PlanTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.crm = CRM(Path(self.d.name) / "crm.json")

    def tearDown(self):
        self.d.cleanup()

    def test_rules(self):
        rows = [lead(1), lead(2, SEG_COLADA), lead(3, SEG_CHAIN),
                lead(4, note="общая почта (5 точек)"),          # почта сети — нет
                lead(5, email_="l1@lav1.es"),                    # тот же адрес — одно письмо
                lead(6, kind="dry"), lead(7, email_="кривой@"),
                lead(8)]
        self.crm.event(lead(8), "baja", "", NOW)
        items = mail.plan(rows, self.crm, NOW, limit=100)
        self.assertEqual([(r["key"], t) for r, t, _ in items],
                         [("ov:1", "independent_1"), ("ov:2", "colada_1"), ("ov:3", "chain_1")])
        self.assertEqual(len(mail.plan(rows, self.crm, NOW, limit=2)), 2)

    def test_second_letter_after_days_only_for_independent(self):
        rows = [lead(1), lead(2, SEG_COLADA)]
        for r in rows:
            self.crm.event(r, "email1", "", NOW)
        self.assertEqual(mail.plan(rows, self.crm, NOW + timedelta(days=5), 100), [])
        later = mail.plan(rows, self.crm, NOW + timedelta(days=6), 100)
        self.assertEqual([(r["key"], t, e) for r, t, e in later], [("ov:1", "independent_2", "email2")])
        self.crm.event(rows[0], "replied", "", NOW)
        self.assertEqual(mail.plan(rows, self.crm, NOW + timedelta(days=9), 100), [])


class RenderSendTest(unittest.TestCase):
    def test_all_templates_render_and_have_optout(self):
        for name in ("independent_1", "independent_2", "colada_1", "chain_1"):
            subj, body = mail.render(TPL, name, CFG)
            self.assertTrue(subj and "{" not in subj + body, name)
            self.assertIn("baja", body, name)
            self.assertIn("Carlos", body)

    def test_render_refuses_unfilled(self):
        with self.assertRaises(ValueError):
            mail.render(TPL, "independent_1", dict(CFG, TELEFONO=""))

    def test_send_records_each_and_handles_refused(self):
        import smtplib
        sent = []

        class FakeSMTP:
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def login(self, u, p): self.user = u
            def send_message(self, m):
                if m["To"] == "bad@x.es":
                    raise smtplib.SMTPRecipientsRefused({"bad@x.es": (550, b"no")})
                sent.append(m)

        with tempfile.TemporaryDirectory() as d:
            crm = CRM(Path(d) / "crm.json")
            items = [(lead(1), "independent_1", "email1"), (lead(2, email_="bad@x.es"), "colada_1", "email1")]
            n = mail.send(items, TPL, CFG, crm, log=lambda s: None, smtp_factory=FakeSMTP, sleep=lambda s: None)
            self.assertEqual(n, 1)
            self.assertEqual(sent[0]["List-Unsubscribe"], "<mailto:ventas@lamalux.es?subject=baja>")
            self.assertIn("LamaLux", sent[0]["From"])
            self.assertEqual(CRM(Path(d) / "crm.json").stage(lead(1)), "письмо 1")     # сохранено на диск
            self.assertEqual(crm.stage(lead(2, email_="bad@x.es")), "не доставлено")

    def test_send_refuses_without_config(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                mail.send([], TPL, {"SMTP_HOST": "x"}, CRM(Path(d) / "c.json"), log=print)

    def test_preview_marks_missing(self):
        with tempfile.TemporaryDirectory() as d:
            ps = mail.preview([(lead(1), "independent_1", "email1")], TPL, {}, Path(d))
            text = ps[0].read_text(encoding="utf-8")
            self.assertIn("[FIRMANTE]", text)
            self.assertIn("l1@lav1.es", text)


def reply(frm, body, subject="Re: Más lavados", html=False):
    m = EmailMessage()
    m["From"], m["Subject"] = frm, subject
    if html:
        m.set_content("<div>" + body.replace("\n", "<br>") + "</div>", subtype="html")
    else:
        m.set_content(body)
    return email.message_from_bytes(m.as_bytes())


OUR_QUOTE = ("El 1 dic 2026, Carlos <ventas@lamalux.es> escribió:\n> Hola,\n> ...\n"
             "> Si no quiere recibir más correos nuestros, responda «baja» y no volveremos a escribirle.")


class ReplyTest(unittest.TestCase):
    def test_interest_with_quote_is_not_baja(self):
        ev, a = mail.classify_reply(reply("Pepe <L1@lav1.es>", "Me interesa, llámeme.\n\n" + OUR_QUOTE))
        self.assertEqual((ev, a), ("replied", "l1@lav1.es"))

    def test_interest_in_html_reply_without_gt_quote(self):
        body = "Me interesa\nEl 1 dic 2026, Carlos escribió:\nSi no quiere recibir más correos nuestros, responda «baja»"
        self.assertEqual(mail.classify_reply(reply("p@x.es", body, html=True))[0], "replied")

    def test_baja(self):
        self.assertEqual(mail.classify_reply(reply("p@x.es", "BAJA, gracias"))[0], "baja")
        self.assertEqual(mail.classify_reply(reply("p@x.es", "ok", subject="baja"))[0], "baja")
        self.assertEqual(mail.classify_reply(reply("p@x.es", "ok", subject="RE: Baja"))[0], "baja")
        self.assertEqual(mail.classify_reply(reply("p@x.es", "No me escriban más, por favor"))[0], "baja")
        self.assertEqual(mail.classify_reply(reply("p@x.es", "Por favor, denme de baja de su lista"))[0], "baja")

    def test_baja_word_inside_interest_is_reply(self):
        for body in ("Tenemos un local en planta baja de 40 m2, ¿qué cabría?",
                     "Ahora es temporada baja, llámeme en enero por favor y lo hablamos con calma."):
            self.assertEqual(mail.classify_reply(reply("p@x.es", body + "\n\n" + OUR_QUOTE))[0], "replied", body)

    def test_auto_reply(self):
        m = reply("p@x.es", "Estoy de vacaciones hasta el 10")
        m["Auto-Submitted"] = "auto-replied"
        self.assertEqual(mail.classify_reply(m)[0], "auto")
        self.assertEqual(mail.classify_reply(reply("p@x.es", "x", subject="Respuesta automática: Más lavados"))[0], "auto")

    def test_bounce(self):
        b = reply("MAILER-DAEMON@mx.x", "Delivery failed\nFinal-Recipient: rfc822; Gone@lav9.es\n", subject="Undelivered")
        self.assertEqual(mail.classify_reply(b), ("bounce", "gone@lav9.es"))

    def test_real_dsn_multipart_report(self):
        raw = (b"From: Mail Delivery System <MAILER-DAEMON@mx.x>\r\nTo: ventas@lamalux.es\r\n"
               b"Subject: Undelivered Mail\r\nMIME-Version: 1.0\r\n"
               b'Content-Type: multipart/report; report-type=delivery-status; boundary="B"\r\n\r\n'
               b"--B\r\nContent-Type: text/plain\r\n\r\nCould not deliver.\r\n"
               b"--B\r\nContent-Type: message/delivery-status\r\n\r\n"
               b"Reporting-MTA: dns; mx.x\r\n\r\nFinal-Recipient: rfc822; Gone@Lav9.es\r\nAction: failed\r\n"
               b"Status: 5.1.1\r\n\r\n"
               b"--B\r\nContent-Type: message/rfc822\r\n\r\nMessage-ID: <abc@lamalux.es>\r\nTo: gone@lav9.es\r\n"
               b"Subject: x\r\n\r\nhola\r\n--B--\r\n")
        m = email.message_from_bytes(raw)
        self.assertEqual(mail.classify_reply(m), ("bounce", "gone@lav9.es"))
        self.assertIn("<abc@lamalux.es>", mail.our_msgids(m, mail._text(m)))

    def test_imap_date_english(self):
        self.assertEqual(mail.imap_date(datetime(2026, 11, 7)), "07-Nov-2026")

    def test_inbox_readonly_and_updates_crm(self):
        msgs = [reply("l1@lav1.es", "Me interesa"), reply("l2@lav2.es", "baja"), reply("otro@x.es", "hola")]

        class FakeIMAP:
            def __init__(self): self.calls = []
            def login(self, u, p): pass
            def select(self, box, readonly=False): self.calls.append(("select", readonly))
            def search(self, *_): return "OK", [b"1 2 3"]
            def fetch(self, num, what):
                self.calls.append(("fetch", what))
                return "OK", [(b"x", msgs[int(num) - 1].as_bytes())]
            def logout(self): pass

        fake = FakeIMAP()
        with tempfile.TemporaryDirectory() as d:
            crm = CRM(Path(d) / "crm.json")
            rows = {"l1@lav1.es": lead(1), "l2@lav2.es": lead(2)}
            st = mail.inbox(dict(CFG, IMAP_HOST="imap.x"), crm, rows, NOW, log=lambda s: None,
                            imap_factory=lambda: fake)
            self.assertEqual(st, {"replied": 1, "baja": 1, "bounce": 0, "auto": 0, "чужие": 1, "уже были": 0})
            self.assertEqual((crm.stage(lead(1)), crm.stage(lead(2))), ("ответил", "отписался"))
            self.assertIn(("select", True), fake.calls)
            self.assertTrue(all("PEEK" in c[1] for c in fake.calls if c[0] == "fetch"))


class ReviewRegressions(unittest.TestCase):
    """Находки ревью 27.11 — каждая воспроизведена и закрыта."""

    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.crm = CRM(Path(self.d.name) / "crm.json")

    def tearDown(self):
        self.d.cleanup()

    def test_baja_survives_email_case_and_key_change(self):
        self.crm.event(dict(lead(1), key="osm:node/1", email="Info@Lav.es"), "baja", "", NOW)
        rebuilt = dict(lead(2), key="ov:abc", email="info@lav.es")
        self.assertEqual(mail.plan([rebuilt], self.crm, NOW, 100), [])

    def test_crm_finds_by_any_source_id(self):
        self.crm.event(dict(lead(1), key="ov:A", ov_id="A", email="", phone=""), "call", "", NOW)
        now_google_first = dict(lead(1), key="g:G", google_id="G", ov_id="A", email="", phone="")
        self.assertEqual(self.crm.stage(now_google_first), "звонок")

    def test_shared_phone_does_not_merge_crm_records(self):
        a = lead(1, phone="+34900000000", note="общий номер сети (110 точек)")
        b = lead(2, phone="+34900000000", note="общий номер сети (110 точек)")
        self.crm.event(a, "baja", "", NOW)
        self.assertEqual(self.crm.stage(b), "")
        self.assertEqual(len(mail.plan([b], self.crm, NOW, 100)), 1)

    def test_daily_limit_counts_earlier_runs(self):
        rows = [lead(i) for i in range(30)]
        for r in rows[:15]:
            self.crm.event(r, "email1", "", NOW.replace(hour=9), auto=True)
        self.assertEqual(len(mail.plan(rows, self.crm, NOW, 20)), 5)
        self.assertEqual(len(mail.plan(rows, self.crm, NOW + timedelta(days=1), 20)), 15)

    def test_auto_events_do_not_roll_back_manual_stage(self):
        r = lead(1)
        self.crm.event(r, "email1", "", NOW, auto=True)
        self.crm.event(r, "deal", "", NOW)
        self.crm.event(r, "replied", "", NOW, auto=True)
        self.assertEqual(self.crm.stage(r), "сделка")

    def test_smtp_4xx_not_bounce_5xx_bounce_data_error_skips(self):
        import smtplib

        class S:
            def __init__(self): self.sent = []
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def login(self, u, p): pass
            def send_message(self, m):
                to = m["To"]
                if to == "grey@x.es":
                    raise smtplib.SMTPRecipientsRefused({to: (451, b"greylisted")})
                if to == "gone@x.es":
                    raise smtplib.SMTPRecipientsRefused({to: (550, b"no such user")})
                if to == "spam@x.es":
                    raise smtplib.SMTPDataError(554, b"rejected")
                self.sent.append(to)

        s = S()
        items = [(lead(i, email_=e), "independent_1", "email1")
                 for i, e in enumerate(["grey@x.es", "gone@x.es", "spam@x.es", "ok@x.es"])]
        n = mail.send(items, TPL, CFG, self.crm, log=lambda x: None, smtp_factory=lambda: s, sleep=lambda x: None)
        self.assertEqual((n, s.sent), (1, ["ok@x.es"]))
        st = [self.crm.stage(r) for r, _, _ in items]
        self.assertEqual(st, ["", "не доставлено", "не доставлено", "письмо 1"])
        rec = self.crm.find(items[3][0])
        self.assertTrue(rec["msgids"] and rec["msgids"][0].startswith("<"))

    def _fake_imap(self, msgs):
        class F:
            def login(self, u, p): pass
            def select(self, box, readonly=False): pass
            def search(self, *_): return "OK", [" ".join(str(i + 1) for i in range(len(msgs))).encode()]
            def fetch(self, num, what): return "OK", [(b"x", msgs[int(num) - 1].as_bytes())]
            def logout(self): pass
        return lambda: F()

    def test_reply_from_other_address_found_by_message_id(self):
        r = lead(1, email_="info@lav1.es")
        self.crm.event(r, "email1", "", NOW, msgid="<m1@lamalux.es>", auto=True)
        m = reply("Dueño <dueno.personal@gmail.com>", "baja")
        m["In-Reply-To"] = "<m1@lamalux.es>"
        st = mail.inbox(dict(CFG, IMAP_HOST="i"), self.crm, {}, NOW, lambda s: None, imap_factory=self._fake_imap([m]))
        self.assertEqual(st["baja"], 1)
        self.assertEqual(self.crm.stage(r), "отписался")

    def test_repeat_inbox_does_not_duplicate_or_roll_back(self):
        r = lead(1)
        m = reply("l1@lav1.es", "Me interesa")
        m["Message-ID"] = "<their1@lav1.es>"
        rows = {"l1@lav1.es": r}
        mail.inbox(dict(CFG, IMAP_HOST="i"), self.crm, rows, NOW, lambda s: None, imap_factory=self._fake_imap([m]))
        self.crm.event(r, "interested", "", NOW)
        st = mail.inbox(dict(CFG, IMAP_HOST="i"), self.crm, rows, NOW, lambda s: None, imap_factory=self._fake_imap([m]))
        self.assertEqual((st["уже были"], self.crm.stage(r)), (1, "интерес"))
        self.assertEqual(sum(1 for h in self.crm.find(r)["history"] if h["event"] == "replied"), 1)
        self.crm.save()
        self.assertEqual(CRM(Path(self.d.name) / "crm.json").seen_msgids, ["<their1@lav1.es>"])


class TrackingAndWaTest(unittest.TestCase):
    def test_ref_code_stable_and_link(self):
        a = lead(1, phone="+34611111111")
        moved = dict(a, key="g:other")                       # пересборка сменила key — код тот же
        ref = ref_code(a)
        self.assertEqual(ref, ref_code(moved))
        self.assertRegex(ref, r"^[a-z2-9]{6}$")
        self.assertEqual(mail.tracked_link("https://lamalux.online/", a, "e"), f"https://lamalux.online/?r={ref}&c=e")

    def test_letters_carry_tracked_link_and_3b(self):
        subj, body = mail.render(TPL, "colada_1", CFG, lead(1))
        self.assertIn("https://lamalux.es/?r=", body)
        self.assertIn("&c=e", body)
        self.assertIn("Bonito, barato y bueno", body)
        self.assertIn("entrega en pocos días", mail.render(TPL, "independent_1", CFG, lead(1))[1])

    def test_wa_texts(self):
        for name in ("wa_independent", "wa_colada", "wa_chain"):
            t = mail.render_wa(TPL, name, CFG, lead(1))
            self.assertIn("Carlos", t)
            self.assertIn("&c=w", t)
            self.assertIn("no volveremos", t)
            self.assertLess(len(t), 600)
        with self.assertRaises(ValueError):
            mail.render_wa(TPL, "wa_chain", dict(CFG, FIRMANTE=""), lead(1))

    def test_wa_link_encodes(self):
        link = calls.wa_link("+34611111111", "Hola 👋 ¿qué tal? a&b")
        self.assertTrue(link.startswith("https://wa.me/34611111111?text=Hola%20"))
        self.assertNotIn(" ", link)
        self.assertNotIn("&b", link)


class SheetTest(unittest.TestCase):
    def test_spanish_sheet_roundtrip_even_after_key_change(self):
        from base.common import source_ids
        rows = [lead(1, SEG_INDEP, phone="+34622222222", mobile="да"), lead(2, SEG_COLADA, phone="+34960000000")]
        rows[0]["ov_id"] = "1"
        with tempfile.TemporaryDirectory() as d:
            crm = CRM(Path(d) / "crm.json")
            q = calls.queue(rows, crm, wa_text=lambda r: "Hola")
            self.assertEqual([r["segmento"] for r in q], ["independiente", "La Colada (Primus)"])
            self.assertTrue(q[0]["whatsapp"].startswith("https://wa.me/34622222222"))
            self.assertEqual(q[1]["whatsapp"], "")                         # не мобильный
            q[0]["estado"], q[0]["nota"] = "Interesado", "quiere 2 torres"
            q[1]["estado"] = "luego"                                        # незнакомое — не угадываем
            p = Path(d) / "llamadas.csv"
            calls.write(q, p)
            rebuilt = dict(rows[0], key="g:new", google_id="new")          # после пересборки ключ другой
            by_ids = {i: r for r in [rebuilt, rows[1]] for i in source_ids(r)}
            st = calls.import_sheet(p, by_ids, crm, log=lambda s: None)
            self.assertEqual((st["обновлено"], st["не понял estado"]), (1, 1))
            self.assertEqual((crm.stage(rebuilt), crm.find(rebuilt)["note"]), ("интерес", "quiere 2 torres"))
            st2 = calls.import_sheet(p, by_ids, crm, log=lambda s: None)
            self.assertEqual(st2["без изменений"], 1)
            self.assertEqual(calls.queue([rebuilt], crm), [])               # интерес — дальше ведёт человек


class TicketNotifyTest(unittest.TestCase):
    def test_ticket_email(self):
        from wa_bot import server
        got = []

        class S:
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def login(self, u, p): pass
            def send_message(self, m): got.append(m)

        t = {"id": "R-20261201-001", "wa_id": "34600111222", "created": "2026-12-01 10:00", "kind": "seguro",
             "place": "Lav Sol, Valencia", "machine": "secadora", "model": "", "problem": "no calienta",
             "insurance": "Mapfre 1", "stopped": True, "photos": ["m1"]}
        self.assertFalse(server.notify(t, dict(CFG)))                        # нет TICKETS_TO — только лог
        self.assertTrue(server.notify(t, dict(CFG, TICKETS_TO="carlos@lamalux.es"), smtp_factory=S))
        m = got[0]
        self.assertEqual(m["To"], "carlos@lamalux.es")
        self.assertIn("R-20261201-001", m["Subject"])
        self.assertIsNone(m["List-Unsubscribe"])
        body = m.get_content()
        self.assertIn("https://wa.me/34600111222", body)
        self.assertIn("Mapfre 1", body)


class CallsTest(unittest.TestCase):
    def test_queue_order_and_filters(self):
        rows = [lead(1, SEG_CHAIN, phone="+34611111111", mobile="да"),
                lead(2, SEG_INDEP, phone="+34960000000"),
                lead(3, SEG_INDEP, phone="+34622222222", mobile="да"),
                lead(4, SEG_COLADA, phone="+34633333333", mobile="да"),
                lead(5, SEG_INDEP, phone="+34644444444", note="общий номер сети (9 точек)"),
                lead(6, SEG_INDEP),                                          # без телефона
                lead(7, SEG_INDEP, phone="+34655555555")]
        with tempfile.TemporaryDirectory() as d:
            crm = CRM(Path(d) / "crm.json")
            crm.event(rows[6], "no", "", NOW)
            q = calls.queue(rows, crm)
            self.assertEqual([r["id"] for r in q], ["ov:3", "ov:2", "ov:4", "ov:1"])
            self.assertTrue(q[0]["mapa"].startswith("https://www.google.com/maps/search/"))
            calls.write(q, Path(d) / "z.csv")
            self.assertTrue((Path(d) / "z.csv").read_bytes().startswith(b"\xef\xbb\xbf"))


if __name__ == "__main__":
    unittest.main()
