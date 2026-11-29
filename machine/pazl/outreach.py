"""Работа с базой после сборки: письма, ответы, звонки, CRM.

  python outreach.py plan                    # кому какое письмо сегодня (ничего не шлёт)
  python outreach.py preview                 # то же — письмами в data/outbox/<дата>/ для просмотра глазами
  python outreach.py send --yes              # отправить сегодняшнюю партию (нужны SMTP_* и др. в .env)
  python outreach.py inbox --days 14         # разобрать входящие: ответ / «baja» / недоставлено → CRM
  python outreach.py calls                   # data/llamadas.csv — таблица менеджера: звонки + WhatsApp в 1 клик
  python outreach.py import data/llamadas.csv   # что менеджер отметил в таблице (estado/nota) → CRM
  python outreach.py mark <key|email|телефон> <событие> [заметка]   # руками: call/interested/deal/no/replied/baja
  python outreach.py ref k3f9qa              # чей это код из ссылки на сайт (?r=…) — «клиент из нашего канала»
  python outreach.py tickets                 # data/заявки.csv — заявки WhatsApp-бота ремонтов

Настройки — .env проекта (в git не идёт): SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, FROM_EMAIL,
FIRMANTE, TELEFONO, WEB; по желанию FROM_NAME, REPLY_TO, DAILY_LIMIT (20), STEP2_DAYS (6), PAUSE_MIN/MAX (40/120 с),
IMAP_HOST, IMAP_PORT.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timedelta
from pathlib import Path

from base import calls, mail, merge
from base.common import norm_phone, ref_code, source_ids
from base.crm import CRM, EVENTS
from collect import DATA, ROOT, all_rows

TPL = ROOT / "офферы" / "шаблоны"


def _targets() -> list[dict]:
    return merge.targets(all_rows())


def _today_plan(cfg, crm):
    return mail.plan(_targets(), crm, datetime.now(), int(cfg["DAILY_LIMIT"]), int(cfg["STEP2_DAYS"]))


def cmd_plan(a) -> None:
    cfg, crm = mail.load_config(ROOT), CRM(DATA / "crm.json")
    items = _today_plan(cfg, crm)
    by = {}
    for _, tpl, _ in items:
        by[tpl] = by.get(tpl, 0) + 1
    print(f"сегодня к отправке: {len(items)} (лимит {cfg['DAILY_LIMIT']}): " + ", ".join(f"{k} — {v}" for k, v in by.items()))
    all_first = mail.plan(_targets(), crm, datetime.now(), 10**9, int(cfg["STEP2_DAYS"]))
    print(f"всего в очереди писем: {len(all_first)}")
    if mail.missing(cfg):
        print("для отправки не хватает в .env:", ", ".join(mail.missing(cfg)))


def cmd_preview(a) -> None:
    cfg, crm = mail.load_config(ROOT), CRM(DATA / "crm.json")
    items = _today_plan(cfg, crm)
    out = DATA / "outbox" / datetime.now().strftime("%Y-%m-%d")
    paths = mail.preview(items, TPL, cfg, out)
    print(f"{len(paths)} писем → {out}")


def cmd_send(a) -> None:
    cfg, crm = mail.load_config(ROOT), CRM(DATA / "crm.json")
    if mail.missing(cfg):
        sys.exit("не хватает в .env: " + ", ".join(mail.missing(cfg)))
    items = _today_plan(cfg, crm)
    if not a.yes:
        sys.exit(f"к отправке {len(items)} писем с {cfg['FROM_EMAIL']}. Запусти с --yes, если точно.")
    log_path = DATA / "send.log"

    def log(s):
        line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {s}"
        print(line, flush=True)
        with log_path.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
    n = mail.send(items, TPL, cfg, crm, log)
    log(f"итого отправлено {n} из {len(items)}")


def cmd_inbox(a) -> None:
    cfg, crm = mail.load_config(ROOT), CRM(DATA / "crm.json")
    by_email = {r["email"].lower(): r for r in _targets() if r["email"]}
    stats = mail.inbox(cfg, crm, by_email, datetime.now() - timedelta(days=a.days), print)
    print(stats)


def cmd_calls(a) -> None:
    cfg, crm = mail.load_config(ROOT), CRM(DATA / "crm.json")
    ready = all(cfg.get(k) for k in ("FIRMANTE", "WEB"))
    wa_text = (lambda r: mail.render_wa(TPL, calls.WA_TPL[r["segment"]], cfg, r)) if ready else None
    q = calls.queue(_targets(), crm, wa_text)
    calls.write(q, DATA / "llamadas.csv")
    wa = sum(1 for r in q if r["whatsapp"])
    print(f"{len(q)} номеров → data/llamadas.csv (WhatsApp-ссылок: {wa})")
    if not ready:
        print("WhatsApp-ссылки не собраны: нет FIRMANTE/WEB в .env (с пустым шаблоном не выдаём — уйдёт «[FIRMANTE]»)")
    print(calls.ESTADO_HELP)


def _by_ids(rows: list[dict]) -> dict[str, dict]:
    """Все id каждой точки → строка: таблица, выгруженная до пересборки, всё равно найдётся."""
    return {i: r for r in rows for i in source_ids(r)}


def cmd_import(a) -> None:
    crm = CRM(DATA / "crm.json")
    st = calls.import_sheet(Path(a.path), _by_ids(all_rows()), crm)
    print(st)


def cmd_ref(a) -> None:
    code = a.code.strip().lower()
    hits = [r for r in all_rows() if ref_code(r) == code]
    for r in hits:
        print(f"{r['name']} · {r['city'] or r['province']} · {r['phone']} · {r['email']} · {r['key']}")
    if not hits:
        print("не нашёл такой код в базе")


def cmd_tickets(a) -> None:
    import csv
    import json
    src = DATA / "tickets.jsonl"
    rows = [json.loads(x) for x in src.read_text(encoding="utf-8").splitlines() if x.strip()] if src.exists() else []
    cols = ["id", "created", "wa_id", "kind", "place", "machine", "model", "problem", "insurance", "stopped", "photos"]
    with (DATA / "заявки.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter=";", extrasaction="ignore")
        w.writeheader()
        for t in rows:
            w.writerow(dict(t, photos=len(t.get("photos", []))))
    print(f"{len(rows)} заявок → data/заявки.csv")


def cmd_mark(a) -> None:
    crm = CRM(DATA / "crm.json")
    who = a.who.strip()
    rows = all_rows()
    phone = norm_phone(who)
    row = next((r for r in rows if who in (r["key"], r["email"]) or (phone and r["phone"] == phone)), None)
    if not row:
        sys.exit(f"не нашёл в базе: {who}")
    r = crm.event(row, a.event, " ".join(a.note))
    crm.save()
    print(f"{row['name']}: {r['stage']} ({r['last']})")


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description="письма, звонки, CRM LamaLux")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("plan").set_defaults(fn=cmd_plan)
    sub.add_parser("preview").set_defaults(fn=cmd_preview)
    s = sub.add_parser("send")
    s.add_argument("--yes", action="store_true")
    s.set_defaults(fn=cmd_send)
    i = sub.add_parser("inbox")
    i.add_argument("--days", type=int, default=14)
    i.set_defaults(fn=cmd_inbox)
    sub.add_parser("calls").set_defaults(fn=cmd_calls)
    im = sub.add_parser("import")
    im.add_argument("path")
    im.set_defaults(fn=cmd_import)
    rf = sub.add_parser("ref")
    rf.add_argument("code")
    rf.set_defaults(fn=cmd_ref)
    sub.add_parser("tickets").set_defaults(fn=cmd_tickets)
    m = sub.add_parser("mark")
    m.add_argument("who")
    m.add_argument("event", choices=list(EVENTS))
    m.add_argument("note", nargs="*")
    m.set_defaults(fn=cmd_mark)
    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
