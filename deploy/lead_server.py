#!/usr/bin/env python3
"""Приём заявок lamalux.online: каждую сохраняет на сервере и отправляет письмом.

nginx передаёт сюда POST /api/lead (127.0.0.1:8091). Заявка сразу пишется строкой JSON в
/var/lib/lamalux-leads/leads.jsonl (это и есть архив всех заявок). Потом письмо уходит через SMTP Brevo
(порт 587; у Hetzner закрыт порт 25). Настройки в /etc/lamalux/leads.env: SMTP_USER, SMTP_PASS, MAIL_FROM, MAIL_TO.
Если письмо не ушло, заявка остаётся в outbox.jsonl, и служба повторяет отправку каждые 5 минут.
Только стандартная библиотека Python. Служба: deploy/lamalux-leads.service.
"""
import json
import os
import re
import threading
import time
import smtplib
import ssl
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DATA = os.environ.get("LEADS_DIR", "/var/lib/lamalux-leads")
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp-relay.brevo.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
SMTP_USER, SMTP_PASS = os.environ.get("SMTP_USER", ""), os.environ.get("SMTP_PASS", "")
MAIL_FROM = os.environ.get("MAIL_FROM", "solicitudes@lamalux.online")
MAIL_TO = [a.strip() for a in os.environ.get("MAIL_TO", "info@lamalux.com").split(",") if a.strip()]
PORT = int(os.environ.get("LEADS_PORT", "8091"))
LEADS, OUTBOX = os.path.join(DATA, "leads.jsonl"), os.path.join(DATA, "outbox.jsonl")
LOCK = threading.Lock()
VIA = {"whatsapp": "WhatsApp", "email": "email", "call": "llamada", "phone": "llamada", "quiz": "cuestionario", "referido": "programa de referidos"}


def s(v, n=2000):
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(v if v is not None else ""))[:n]


def append(path, rec):
    with LOCK, open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def mail_payload(r):
    c = r.get("click") or {}
    camp = [f"{k}: {s(c[k], 200)}" for k in ("utm_source", "utm_medium", "utm_campaign", "utm_term", "gclid") if c.get(k)]
    via = VIA.get(r.get("via"), s(r.get("via"), 40) or "web")
    body = "\n".join([
        "Nueva solicitud desde lamalux.online", "",
        s(r.get("text"), 5000), "",
        f"Canal elegido: {via}",
        f"Origen: {s(r.get('source'), 80) or 'web'}",
        f"Página: {s(r.get('page'), 500)}",
        "Publicidad: " + (", ".join(camp) if camp else "no (visita orgánica o directa)"),
        f"Fecha: {r['received']}",
        f"Ref: {s(r.get('ref'), 40)}",
    ])
    m = re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", s(r.get("text"), 5000))
    return {"subject": f"Nueva solicitud {s(r.get('ref'), 40)} ({via})".strip(),
            "body": body, "replyTo": m.group(0) if m else ""}


def send(r):
    if not (SMTP_USER and SMTP_PASS):
        return False
    from email.message import EmailMessage
    from email.utils import formataddr, make_msgid
    p = mail_payload(r)
    msg = EmailMessage()
    msg["From"] = formataddr(("Web LamaLux", MAIL_FROM))
    msg["To"] = ", ".join(MAIL_TO)
    msg["Subject"] = p["subject"]
    msg["Message-ID"] = make_msgid(domain="lamalux.online")
    if p["replyTo"]:
        msg["Reply-To"] = p["replyTo"]
    msg.set_content(p["body"])
    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as smtp:
            smtp.starttls(context=ssl.create_default_context())
            smtp.login(SMTP_USER, SMTP_PASS)
            smtp.send_message(msg)
        return True
    except Exception as e:  # noqa: BLE001
        print("mail error:", type(e).__name__, str(e)[:200], flush=True)
        return False


def deliver(r):
    if not send(r):
        append(OUTBOX, r)


def retry_loop():
    while True:
        time.sleep(300)
        if not os.path.exists(OUTBOX):
            continue
        with LOCK:
            lines = open(OUTBOX, encoding="utf-8").read().splitlines()
            os.remove(OUTBOX)
        for ln in lines:
            try:
                deliver(json.loads(ln))
            except ValueError:
                pass


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _end(self, code):
        self.send_response(code)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_POST(self):
        if self.path.split("?")[0] != "/api/lead":
            return self._end(404)
        n = int(self.headers.get("Content-Length") or 0)
        if n <= 0 or n > 32768:
            return self._end(413)
        try:
            d = json.loads(self.rfile.read(n).decode("utf-8"))
            assert isinstance(d, dict) and s(d.get("text")).strip()
        except Exception:  # noqa: BLE001
            return self._end(400)
        if d.get("website"):  # поле-ловушка для ботов
            return self._end(204)
        rec = {"received": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
               "ip": self.headers.get("X-Real-IP", ""), "ua": s(self.headers.get("User-Agent"), 300),
               **{k: (d[k] if k == "click" and isinstance(d.get(k), dict) else s(d.get(k), 5000))
                  for k in ("ref", "via", "source", "text", "page", "ts", "click") if k in d}}
        append(LEADS, rec)
        threading.Thread(target=deliver, args=(rec,), daemon=True).start()
        self._end(204)


if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    threading.Thread(target=retry_loop, daemon=True).start()
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
