"""Письмо: как от человека, а не как рассылка. Текст и лёгкий HTML в одном письме, без счётчиков открытий,
без скрытых ссылок, одна ссылка на личную страницу, отписка одним нажатием.
Фото колонны (настоящее фото LamaLux) прикладывается внутрь письма, с какого шага задаёт настройка email_photo.
Без данных ящика (SMTP_HOST, SMTP_USER, SMTP_PASS, FROM_EMAIL в окружении) письма не уходят, а складываются
файлами .eml в machine/data/outbox: их можно открыть и посмотреть."""
import html
import os
import re
import smtplib
import ssl
from email.message import EmailMessage
from email.utils import formatdate, make_msgid

from . import db, flow, rules

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO = os.path.join(HERE, "assets", "columna.jpg")
OUTBOX = os.path.join(HERE, "data", "outbox")
BAJA_LINK = {"es": "No quiero recibir más mensajes", "ca": "No vull rebre més missatges", "gl": "Non quero recibir máis mensaxes"}
ALT = {"es": "Columna LamaLux: secadora sobre lavadora", "ca": "Columna LamaLux: assecadora sobre rentadora", "gl": "Columna LamaLux: secadora sobre lavadora"}


def split_body(body):
    """Текст сообщения, подпись и строка отписки: так их собрал texts.email_body."""
    parts = body.split("\n\n")
    return parts[0], (parts[1] if len(parts) > 1 else ""), (parts[2] if len(parts) > 2 else "")


def to_html(body, lang, baja_url, photo_cid=None):
    text, sign, _ = split_body(body)
    def linkify(t):
        return re.sub(r"(https?://[^\s<]+)", r'<a href="\1" style="color:#232ED1">\1</a>', html.escape(t))
    p = 'style="margin:0 0 14px"'
    h = f'<div style="font:16px/1.55 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#151413;max-width:560px">'
    h += f"<p {p}>{linkify(text)}</p>"
    if photo_cid:
        h += f'<p {p}><img src="cid:{photo_cid}" width="200" alt="{html.escape(ALT.get(lang, ALT["es"]))}" style="display:block;border:0;border-radius:10px"></p>'
    h += f'<p {p}>{linkify(sign).replace(chr(10), "<br>")}</p>'
    h += f'<p style="margin:22px 0 0;font-size:13px;color:#6b6862"><a href="{html.escape(baja_url)}" style="color:#6b6862">{BAJA_LINK.get(lang, BAJA_LINK["es"])}</a></p></div>'
    return h


def build(con, m, l):
    """Собрать письмо из строки messages и прачечной."""
    frm = os.environ.get("FROM_EMAIL") or flow.cfg(con, "from_email") or "ventas@lamalux.example"
    baja = f"{flow.cfg(con, 'public_base')}/baja/{l['code']}"
    try:
        from_step = int(flow.cfg(con, "email_photo"))
    except ValueError:
        from_step = 0
    with_photo = bool(from_step) and m["step"] >= from_step and os.path.exists(PHOTO)
    e = EmailMessage()
    e["From"] = f"{flow.cfg(con, 'firmante')} · LamaLux <{frm}>"
    e["To"] = rules.first(l["email"])
    e["Subject"] = m["subject"]
    e["Date"] = formatdate(localtime=True)
    e["Message-ID"] = make_msgid(domain=frm.split("@")[-1])
    e["List-Unsubscribe"] = f"<{baja}>, <mailto:{frm}?subject=BAJA>"
    e["List-Unsubscribe-Post"] = "List-Unsubscribe=One-Click"
    e.set_content(m["body"])
    cid = make_msgid(domain=frm.split("@")[-1])[1:-1] if with_photo else None
    e.add_alternative(f"<!doctype html><html lang=\"{m['lang']}\"><body style=\"margin:0;padding:16px;background:#fff\">{to_html(m['body'], m['lang'], baja, cid)}</body></html>", subtype="html")
    if with_photo:
        with open(PHOTO, "rb") as f:
            e.get_payload()[1].add_related(f.read(), "image", "jpeg", cid=f"<{cid}>", filename="columna-lamalux.jpg")
    return e


def smtp_ready():
    return all(os.environ.get(k) for k in ("SMTP_HOST", "SMTP_USER", "SMTP_PASS", "FROM_EMAIL"))


def send(con, mid, day, smtp_factory=None):
    """Отправить одно письмо. Возвращает (итог, пояснение): sent, dry (ящик не подключён, письмо в outbox), no (нельзя)."""
    m = con.execute("SELECT * FROM messages WHERE id=? AND channel='email' AND status='ready'", (mid,)).fetchone()
    if not m:
        return "no", "нет такого письма в очереди"
    l = con.execute("SELECT * FROM laundries WHERE id=?", (m["laundry_id"],)).fetchone()
    if flow.stopped(con, l):
        return "no", "адрес в стоп-листе"
    ok, why = flow.guard.can_send(con, "email", day)
    if not ok:
        return "no", why
    e = build(con, m, l)
    if not (smtp_factory or smtp_ready()):
        os.makedirs(OUTBOX, exist_ok=True)
        with open(os.path.join(OUTBOX, f"{day}-{l['code']}-{m['step']}.eml"), "wb") as f:
            f.write(bytes(e))
        return "dry", "ящик не подключён, письмо сохранено в outbox"
    factory = smtp_factory or _smtp
    try:
        with factory() as s:
            s.send_message(e)
    except smtplib.SMTPRecipientsRefused:
        flow.mark(con, l["id"], "bounce", day, note="адрес не существует")
        return "no", "адрес не принял письмо, занесён в стоп-лист"
    flow.mark_sent(con, mid, day)
    return "sent", ""


def _smtp():
    host, port = os.environ["SMTP_HOST"], int(os.environ.get("SMTP_PORT", "465"))
    if port == 465:
        s = smtplib.SMTP_SSL(host, port, context=ssl.create_default_context(), timeout=60)
    else:
        s = smtplib.SMTP(host, port, timeout=60)
        s.starttls(context=ssl.create_default_context())
    s.login(os.environ["SMTP_USER"], os.environ["SMTP_PASS"])
    return s
