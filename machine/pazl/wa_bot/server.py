"""Вебхук WhatsApp для бота ремонтов. Запуск (когда будет номер LamaLux и ключи Meta в .env):
    python -m wa_bot.server --port 8088
Наружу — только за HTTPS-прокси (nginx) по адресу, указанному в настройках приложения Meta.
GET — проверка Meta (hub.verify_token), POST — сообщения (подпись X-Hub-Signature-256 обязательна).
Новая заявка — строка в data/tickets.jsonl и вызов notify() (куда слать LamaLux — решим с ними).
"""
from __future__ import annotations

import argparse
import json
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import smtplib
import ssl

from base import mail

from . import cloud
from .flow import Flow, summary

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
MAX_BODY = 1_000_000


def load_env() -> dict:
    cfg = {}
    p = ROOT / ".env"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip().strip('"')
    return cfg


def ticket_text(t: dict) -> tuple[str, str]:
    subj = f"Solicitud {t['id']} · {t.get('kind', '')} · {t.get('place', '')}"[:150]
    body = (f"Nueva solicitud del bot de WhatsApp\n\nNº: {t['id']}\nFecha: {t.get('created', '')}\n"
            f"WhatsApp del cliente: +{t.get('wa_id', '')}  (https://wa.me/{t.get('wa_id', '')})\n\n"
            + summary(t) + "\n\nLas fotos están en el chat de WhatsApp del cliente.\n")
    return subj, body


def notify(ticket: dict, cfg: dict | None = None, smtp_factory=None) -> bool:
    """Заявка → письмо менеджеру LamaLux (TICKETS_TO + SMTP_* из .env, те же, что у рассылки).
    Без настроек — только строка в лог; заявка в любом случае уже в data/tickets.jsonl."""
    cfg = cfg if cfg is not None else load_env()
    print("новая заявка:", ticket["id"], ticket.get("kind"), flush=True)
    to = cfg.get("TICKETS_TO")
    if not to or mail.missing(cfg):
        return False
    subj, body = ticket_text(ticket)
    port = int(cfg["SMTP_PORT"])
    factory = smtp_factory or (lambda: smtplib.SMTP_SSL(cfg["SMTP_HOST"], port, context=ssl.create_default_context(),
                                                        timeout=30)
                               if port == 465 else smtplib.SMTP(cfg["SMTP_HOST"], port, timeout=30))
    try:
        with factory() as s:
            if port != 465 and hasattr(s, "starttls"):
                s.starttls(context=ssl.create_default_context())
            s.login(cfg["SMTP_USER"], cfg["SMTP_PASSWORD"])
            m = mail.build_message(cfg, to, subj, body)
            del m["List-Unsubscribe"]                 # внутреннее письмо, не рассылка
            s.send_message(m)
        return True
    except (OSError, smtplib.SMTPException) as ex:
        print("письмо о заявке не ушло:", type(ex).__name__, flush=True)
        return False


def make_handler(cfg: dict, flow: Flow, send=cloud.send_text):
    lock = threading.Lock()              # сервер многопоточный, а состояние диалогов — один файл

    class H(BaseHTTPRequestHandler):
        timeout = 10                              # медленный клиент не держит поток вечно (ревью 27.11)

        def log_message(self, format, *args):    # noqa: A002 — без тел и заголовков в логе
            pass

        def do_GET(self):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(self.path).query))
            if q.get("hub.mode") == "subscribe" and cfg.get("WA_VERIFY_TOKEN") and \
                    q.get("hub.verify_token") == cfg["WA_VERIFY_TOKEN"]:
                self._reply(200, q.get("hub.challenge", "").encode())
            else:
                self._reply(403, b"forbidden")

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            if n <= 0 or n > MAX_BODY:
                return self._reply(413, b"bad size")
            body = self.rfile.read(n)
            if not cloud.verify_signature(cfg.get("WA_APP_SECRET", ""), body,
                                          self.headers.get("X-Hub-Signature-256", "")):
                return self._reply(401, b"bad signature")
            try:
                items = cloud.parse_webhook(json.loads(body))
            except ValueError:
                return self._reply(400, b"bad json")
            self._reply(200, b"ok")             # Meta ждёт быстрый 200, иначе повторяет
            for wa_id, msg in items:
                with lock:
                    replies, ticket = flow.handle(wa_id, msg)
                for text in replies:
                    try:
                        send(cfg["WA_TOKEN"], cfg["WA_PHONE_ID"], wa_id, text)
                    except Exception as ex:     # noqa: BLE001 — сеть/лимит Meta: логируем, сервер живёт
                        print("не отправилось:", type(ex).__name__, flush=True)
                if ticket:
                    notify(ticket, cfg)

        def _reply(self, code: int, data: bytes):
            self.send_response(code)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
    return H


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8088)
    p.add_argument("--host", default="127.0.0.1")
    a = p.parse_args()
    cfg = load_env()
    need = [k for k in ("WA_TOKEN", "WA_PHONE_ID", "WA_APP_SECRET", "WA_VERIFY_TOKEN") if not cfg.get(k)]
    if need:
        raise SystemExit("не хватает в .env: " + ", ".join(need))
    flow = Flow(DATA / "wa_state.json", DATA / "tickets.jsonl")
    print(f"вебхук на {a.host}:{a.port}", flush=True)
    ThreadingHTTPServer((a.host, a.port), make_handler(cfg, flow)).serve_forever()


if __name__ == "__main__":
    main()
