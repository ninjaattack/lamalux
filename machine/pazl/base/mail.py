"""Письма LamaLux: кому что сегодня (plan), сборка письма из шаблона (render), отправка (send), разбор
ответов (inbox). По умолчанию ничего не отправляет: preview кладёт письма файлами для просмотра.

Правила (LSSI/здравый смысл): только своя почта точки (не общая почта сети), не отписавшимся и не
недоставленным, один адрес — одно письмо, дневной лимит, пауза между письмами, отписка в каждом письме
и заголовок List-Unsubscribe. Цепочка: независимым письмо 1 → через STEP2_DAYS дней письмо 2, если не ответили;
La Colada и франчайзи — одно письмо.
"""
from __future__ import annotations

import email
import email.errors
import email.header
import email.message
import email.utils
import imaplib
import random
import re
import smtplib
import ssl
import time
from datetime import datetime, timedelta
from email.message import EmailMessage
from pathlib import Path

from .common import ref_code
from .crm import CRM, DONE
from .segments import SEG_CHAIN, SEG_COLADA, SEG_INDEP

TEMPLATES = {SEG_INDEP: ["independent_1", "independent_2"], SEG_COLADA: ["colada_1"], SEG_CHAIN: ["chain_1"]}
REQUIRED = ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASSWORD", "FROM_EMAIL", "FIRMANTE", "TELEFONO", "WEB")
DEFAULTS = {"FROM_NAME": "LamaLux", "DAILY_LIMIT": "20", "STEP2_DAYS": "6", "PAUSE_MIN": "40", "PAUSE_MAX": "120",
            "IMAP_HOST": "", "IMAP_PORT": "993"}
EMAIL_OK = re.compile(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}")


def load_config(project_dir: Path) -> dict:
    """Настройки рассылки из .env проекта (пароль ящика — только там, в git не идёт; в логи не пишем)."""
    cfg = dict(DEFAULTS)
    env = project_dir / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip().strip('"')
    return cfg


def missing(cfg: dict) -> list[str]:
    return [k for k in REQUIRED if not cfg.get(k)]


def load_template(tpl_dir: Path, name: str) -> tuple[str, str]:
    text = (tpl_dir / f"{name}.txt").read_text(encoding="utf-8")
    first, _, body = text.partition("\n")
    if not first.startswith("Subject:"):
        raise ValueError(f"шаблон {name}: первая строка должна быть «Subject: …»")
    return first[len("Subject:"):].strip(), body.strip() + "\n"


def _fill(name: str, subj: str, body: str, cfg: dict, row: dict | None, channel: str) -> tuple[str, str]:
    web = cfg.get("WEB", "")
    vals = {"firmante": cfg.get("FIRMANTE", ""), "telefono": cfg.get("TELEFONO", ""), "web": web,
            "enlace": tracked_link(web, row, channel) if web else ""}
    for k, v in vals.items():
        subj, body = subj.replace("{" + k + "}", v), body.replace("{" + k + "}", v)
    left = re.findall(r"\{[a-z_]+\}", subj + body)
    if left or not all(vals.values()):
        raise ValueError(f"шаблон {name}: не заполнено {sorted(set(left)) or [k for k, v in vals.items() if not v]}")
    return subj, body


def render(tpl_dir: Path, name: str, cfg: dict, row: dict | None = None) -> tuple[str, str]:
    subj, body = load_template(tpl_dir, name)
    return _fill(name, subj, body, cfg, row, "e")


def render_wa(tpl_dir: Path, name: str, cfg: dict, row: dict | None = None) -> str:
    """Текст для WhatsApp (без темы). Те же подстановки и та же защита от незаполненного."""
    text = (tpl_dir / f"{name}.txt").read_text(encoding="utf-8").strip()
    return _fill(name, "", text, cfg, row, "w")[1]


def tracked_link(web: str, row: dict | None, channel: str) -> str:
    """Ссылка на сайт с кодом лида: lamalux.online/?r=k3f9qa&c=e — по ней видно, что человек пришёл из нашего
    канала (вопрос Давида на созвоне: «как зафиксировать, что клиент из этого канала»). c=e письмо, c=w WhatsApp."""
    host = re.sub(r"^https?://", "", web).strip("/")
    if host.startswith("["):                 # preview без настроек: [WEB]
        return f"{host}/?r=…"
    return f"https://{host}/?r={ref_code(row)}&c={channel}" if row else f"https://{host}/"


def plan(rows: list[dict], crm: CRM, now: datetime, limit: int, step2_days: int = 6) -> list[tuple[dict, str, str]]:
    """[(строка, шаблон, событие crm)] на сегодня: сначала вторые письма (им уже пора), потом первые."""
    seconds, firsts, seen = [], [], set()
    for r in rows:
        e = (r.get("email") or "").lower()
        if (r["kind"] != "self" or not EMAIL_OK.fullmatch(e) or "общая почта" in r.get("note", "")
                or e in seen or r["segment"] not in TEMPLATES):
            continue
        st = crm.stage(r)
        if st in DONE:
            continue
        seq = TEMPLATES[r["segment"]]
        if st == "":
            firsts.append((r, seq[0], "email1"))
            seen.add(e)
        elif st == "письмо 1" and len(seq) > 1:
            sent = crm.last_event_at(r, "email1")
            if sent and now - sent >= timedelta(days=step2_days):
                seconds.append((r, seq[1], "email2"))
                seen.add(e)
    order = {SEG_INDEP: 0, SEG_COLADA: 1, SEG_CHAIN: 2}      # франчайзи — последними: шанс ниже
    firsts.sort(key=lambda it: order[it[0]["segment"]])     # sort стабилен: внутри сегмента порядок базы
    left = max(0, limit - crm.sent_on(now))                 # лимит на день: перезапуск после сбоя не удвоит
    return (seconds + firsts)[:left]


def build_message(cfg: dict, to: str, subject: str, body: str) -> EmailMessage:
    m = EmailMessage()
    m["From"] = email.utils.formataddr((cfg.get("FROM_NAME", "LamaLux"), cfg["FROM_EMAIL"]))
    m["To"] = to
    m["Subject"] = subject
    m["Reply-To"] = cfg.get("REPLY_TO") or cfg["FROM_EMAIL"]
    m["Date"] = email.utils.formatdate(localtime=True)
    m["Message-ID"] = email.utils.make_msgid(domain=cfg["FROM_EMAIL"].split("@")[-1])
    m["List-Unsubscribe"] = f"<mailto:{cfg['FROM_EMAIL']}?subject=baja>"
    m.set_content(body)
    return m


def preview(items, tpl_dir: Path, cfg: dict, out_dir: Path) -> list[Path]:
    """Письма файлами — посмотреть глазами до отправки. Незаполненные поля видны как [FIRMANTE] и т.п."""
    view_cfg = {k: cfg.get(k) or f"[{k}]" for k in ("FIRMANTE", "TELEFONO", "WEB")}
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, (r, tpl, ev) in enumerate(items, 1):
        subj, body = render(tpl_dir, tpl, view_cfg, r)
        p = out_dir / f"{i:03}_{tpl}_{re.sub(r'[^a-z0-9@._-]', '_', r['email'])}.txt"
        p.write_text(f"To: {r['email']}  ({r['name']}, {r['city'] or r['province']})\nSubject: {subj}\n\n{body}",
                     encoding="utf-8")
        paths.append(p)
    return paths


def send(items, tpl_dir: Path, cfg: dict, crm: CRM, log, smtp_factory=None, sleep=time.sleep) -> int:
    """Отправляет по очереди, после КАЖДОГО письма сохраняет CRM (обрыв не приведёт к повтору)."""
    if missing(cfg):
        raise ValueError(f"не хватает настроек в .env: {', '.join(missing(cfg))}")
    port = int(cfg["SMTP_PORT"])
    factory = smtp_factory or (lambda: smtplib.SMTP_SSL(cfg["SMTP_HOST"], port, context=ssl.create_default_context())
                               if port == 465 else smtplib.SMTP(cfg["SMTP_HOST"], port, timeout=60))
    sent = 0
    with factory() as s:
        if port != 465 and hasattr(s, "starttls"):
            s.starttls(context=ssl.create_default_context())
        s.login(cfg["SMTP_USER"], cfg["SMTP_PASSWORD"])
        for i, (r, tpl, ev) in enumerate(items):
            subj, body = render(tpl_dir, tpl, cfg, r)
            m = build_message(cfg, r["email"], subj, body)
            try:
                s.send_message(m)
            except smtplib.SMTPRecipientsRefused as ex:
                codes = [c for c, _ in ex.recipients.values()]
                if codes and all(500 <= c < 600 for c in codes):       # 5xx — адреса нет: навсегда
                    crm.event(r, "bounce", str(ex)[:200], auto=True)
                    crm.save()
                    log(f"✖ {r['email']}: адрес отклонён {codes}")
                else:                                                  # 4xx (грейлистинг) — попробуем завтра
                    log(f"… {r['email']}: временный отказ {codes}, повтор в следующий раз")
                continue
            except (smtplib.SMTPDataError, smtplib.SMTPSenderRefused) as ex:
                # отказ по одному письму не должен ронять партию (иначе завтра снова упрёмся в тот же адрес)
                log(f"… {r['email']}: сервер не принял письмо ({ex.smtp_code}), пропуск")
                if 500 <= ex.smtp_code < 600 and isinstance(ex, smtplib.SMTPDataError):
                    crm.event(r, "bounce", str(ex)[:200], auto=True)
                    crm.save()
                continue
            crm.event(r, ev, tpl, msgid=m["Message-ID"], auto=True)
            crm.save()
            sent += 1
            log(f"✓ {r['email']} ({tpl})")
            if i < len(items) - 1:
                sleep(random.uniform(float(cfg["PAUSE_MIN"]), float(cfg["PAUSE_MAX"])))
    return sent


# Отписка: только явная команда. Слово «baja» само по себе — нет: «local en planta baja», «temporada baja»
# — это ответы с интересом (ревью 27.11). Короткое «BAJA» / «baja, gracias» / тема «baja» — отписка.
BAJA_STRONG = re.compile(r"(?i)(dar(me|nos)? de baja|de baja de (su|vuestra|la) lista|unsubscribe|"
                         r"no (me|nos) (escrib|envi|mand|contact)|no (quiero|queremos|deseo|deseamos) recibir|"
                         r"no me interesa recibir|qu[ií]t(e|en)me de|elimin(e|en) mi (correo|email|direcci))")
BAJA_WORD = re.compile(r"(?i)\b(baja|stop)\b")
AUTO_SUBJ = re.compile(r"(?i)^\s*(respuesta autom|auto(matic)?[ -]?reply|autorespuesta|fuera de la oficina|"
                       r"out of (the )?office|ausencia|vacaciones|auto:)")
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def imap_date(d: datetime) -> str:
    """IMAP требует английские месяцы; strftime('%b') на русской Windows дал бы «ноя»."""
    return f"{d.day:02}-{MONTHS[d.month - 1]}-{d.year}"


def is_auto(msg: email.message.Message) -> bool:
    a = (msg.get("Auto-Submitted") or "no").strip().lower()
    prec = (msg.get("Precedence") or "").strip().lower()
    return (a != "no" or bool(msg.get("X-Autoreply") or msg.get("X-Autorespond"))
            or prec in ("auto_reply", "bulk", "junk", "list") or bool(AUTO_SUBJ.search(subject(msg))))


def subject(msg: email.message.Message) -> str:
    """Тема раскодированная: «Respuesta automática» приходит как =?utf-8?q?…?= и без этого не ловится."""
    try:
        return str(email.header.make_header(email.header.decode_header(msg.get("Subject", "") or "")))
    except (ValueError, LookupError, email.errors.HeaderParseError):
        return msg.get("Subject", "") or ""


def is_baja(subject: str, own: str) -> bool:
    subj = re.sub(r"(?i)^\s*((re|fw|fwd|rv)\s*:\s*)+", "", subject or "").strip(" .!¡")
    if subj.lower() in ("baja", "darse de baja", "unsubscribe") or BAJA_STRONG.search(subj):
        return True
    words = own.strip()
    return bool(BAJA_STRONG.search(words)) or (len(words) <= 40 and bool(BAJA_WORD.search(words)))


def dsn_recipient(msg: email.message.Message, text: str) -> str:
    """Недоставленный адрес: заголовки Final-/Original-Recipient в частях delivery-status (там они —
    отдельные блоки-«сообщения», а не текст; ревью 27.11), запасной путь — по тексту отчёта."""
    for part in msg.walk():
        for h in ("Final-Recipient", "Original-Recipient"):
            v = part.get(h)
            if v:
                return v.split(";")[-1].strip().strip("<>").lower()
    m = re.search(r"(?im)^(?:final|original)-recipient:\s*rfc822;\s*<?([^\s>]+)", text)
    return m.group(1).lower() if m else ""


def our_msgids(msg: email.message.Message, text: str) -> list[str]:
    """Message-ID наших писем, на которые это ответ/отчёт: In-Reply-To, References, вложенный оригинал."""
    ids = re.findall(r"<[^<>\s]+@[^<>\s]+>", " ".join(msg.get_all("In-Reply-To", []) + msg.get_all("References", [])))
    ids += re.findall(r"(?im)^message-id:\s*(<[^<>\s]+@[^<>\s]+>)", text)
    for part in msg.walk():
        if part.get("Message-ID") and part is not msg:
            ids.append(part["Message-ID"].strip())
    return list(dict.fromkeys(ids))


def classify_reply(msg: email.message.Message) -> tuple[str, str]:
    """(событие, адрес): replied / baja / bounce / auto. Для bounce адрес — недоставленный получатель."""
    frm = email.utils.parseaddr(msg.get("From", ""))[1].lower()
    text = _text(msg)
    if frm.startswith(("mailer-daemon", "postmaster")) or msg.get_content_type() == "multipart/report":
        return "bounce", dsn_recipient(msg, text)
    if is_auto(msg):
        return "auto", frm                       # «estoy de vacaciones» — не ответ человека
    if is_baja(subject(msg), own_words(text)):
        return "baja", frm
    return "replied", frm


QUOTE_START = re.compile(r"(?im)^\s*(?:>|el .{0,120}escribi[oó]:|on .{0,120}wrote:|-{2,}\s*original|"
                         r"-{2,}\s*mensaje original|de:\s|from:\s|enviado el)")
OUR_OPTOUT = re.compile(r"(?i)[^\n]*responda\s*[«\"']?baja[»\"']?[^\n]*")


def own_words(text: str) -> str:
    """Только то, что написал сам человек: до начала цитаты, без нашей строки про отписку.
    Иначе цитата нашего письма («responda «baja»») превращала бы любой ответ в отписку."""
    m = QUOTE_START.search(text)
    return OUR_OPTOUT.sub(" ", text[:m.start()] if m else text)[:3000]


def _text(msg: email.message.Message) -> str:
    parts = msg.walk() if msg.is_multipart() else [msg]
    out = []
    for p in parts:
        if p.get_content_type() == "text/plain" or (p.get_content_type() == "text/html" and not out):
            payload = p.get_payload(decode=True)
            if isinstance(payload, bytes) and payload:
                t = payload.decode(p.get_content_charset() or "utf-8", errors="replace")
                if p.get_content_type() == "text/html":
                    t = re.sub(r"(?i)<br\s*/?>|</p>|</div>|<blockquote", "\n", t)
                    t = re.sub(r"<[^>]+>", " ", t)
                out.append(t)
    return "\n".join(out)


def _crm_row(rec: dict) -> dict:
    """Строка-заглушка из записи CRM — когда ответ нашли по Message-ID, а не по адресу отправителя."""
    return {"key": rec["key"], "email": rec.get("email", ""), "phone": rec.get("phone", ""), "name": rec.get("name", ""),
            "note": "общий номер" if rec.get("phone_shared") else ""}


def inbox(cfg: dict, crm: CRM, rows_by_email: dict[str, dict], since: datetime, log, imap_factory=None) -> dict:
    """Читает входящие с даты since только на чтение (readonly + BODY.PEEK — у LamaLux письма остаются
    непрочитанными). Сопоставление: сначала по Message-ID нашего письма (ответ с другого адреса тоже
    найдётся), потом по адресу. Разобранные письма запоминаем — повторный запуск этап не откатывает."""
    host = cfg.get("IMAP_HOST")
    if not host:
        raise ValueError("нет IMAP_HOST в .env")
    factory = imap_factory or (lambda: imaplib.IMAP4_SSL(host, int(cfg.get("IMAP_PORT", 993))))
    stats = {"replied": 0, "baja": 0, "bounce": 0, "auto": 0, "чужие": 0, "уже были": 0}
    seen = set(crm.seen_msgids)
    m = factory()
    try:
        m.login(cfg["SMTP_USER"], cfg["SMTP_PASSWORD"])
        m.select("INBOX", readonly=True)
        _, data = m.search(None, "SINCE", imap_date(since))
        for num in (data[0] or b"").split():
            _, parts = m.fetch(num, "(BODY.PEEK[])")
            msg = email.message_from_bytes(parts[0][1])
            mid = (msg.get("Message-ID") or "").strip() or f"num:{num!r}:{msg.get('Date', '')}"
            if mid in seen:
                stats["уже были"] += 1
                continue
            ev, addr = classify_reply(msg)
            rec = next((crm.find_by_msgid(i) for i in our_msgids(msg, _text(msg)) if crm.find_by_msgid(i)), None)
            row = _crm_row(rec) if rec else rows_by_email.get(addr)
            seen.add(mid)
            crm.seen_msgids.append(mid)
            if not row:
                stats["чужие"] += 1
                continue
            if ev == "auto":
                stats["auto"] += 1
                continue
            crm.event(row, ev, subject(msg)[:120], auto=True)
            stats[ev] += 1
            log(f"{ev}: {addr or row.get('email', '')}")
        crm.save()
    finally:
        try:
            m.logout()
        except Exception:      # noqa: BLE001
            pass
    return stats
