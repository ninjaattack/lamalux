"""Простая CRM: что было с каждой прачечной (письма, ответы, звонки, отписки). Хранится отдельно от базы
(data/crm.json), поэтому пересборка базы её не стирает.

Как узнаём точку после пересборки (ключ строки меняется, когда её находит новый источник):
по любому id источника (ov:/osm:/g:), затем по почте (без учёта регистра), затем по телефону — но не по
общему номеру сети (иначе все 110 точек La Wash стали бы одной записью; ревью 27.11).
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from .common import source_ids

# событие → этап. «отписался» и «не доставлено» — стоп: больше не пишем (LSSI — отписка обязательна)
EVENTS = {
    "email1": "письмо 1", "email2": "письмо 2", "replied": "ответил", "baja": "отписался",
    "bounce": "не доставлено", "call": "звонок", "interested": "интерес", "deal": "сделка", "no": "отказ",
}
STOP = {"отписался", "не доставлено", "отказ"}
DONE = STOP | {"ответил", "интерес", "сделка", "звонок"}     # дальше ведёт человек, автоматика не пишет
# авто-события (письма, разбор входящих) не откатывают этап, поставленный человеком или дальше по воронке
MANUAL_OR_LATER = {"звонок", "интерес", "сделка", "отказ"}
SENT_EVENTS = ("email1", "email2")


def _email(s: str) -> str:
    return (s or "").strip().lower()


def _shared_phone(row: dict) -> bool:
    return (row.get("note") or "").startswith("общий номер")


class CRM:
    def __init__(self, path: Path):
        self.path = path
        self.leads: dict[str, dict] = {}
        self.seen_msgids: list[str] = []          # входящие, уже разобранные inbox (повтор не откатывает этап)
        if path.exists():
            d = json.loads(path.read_text(encoding="utf-8"))
            self.leads = d.get("leads", {})
            self.seen_msgids = d.get("seen_msgids", [])
        self._reindex()

    def _reindex(self) -> None:
        self.by_id, self.by_email, self.by_phone, self.by_msgid = {}, {}, {}, {}
        for k, r in self.leads.items():
            for i in r.get("ids", []) + [k]:
                self.by_id[i] = k
            if r.get("email"):
                self.by_email[_email(r["email"])] = k
            if r.get("phone") and not r.get("phone_shared"):
                self.by_phone[r["phone"]] = k
            for m in r.get("msgids", []):
                self.by_msgid[m] = k

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps({"leads": self.leads, "seen_msgids": self.seen_msgids[-5000:]},
                                  ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(self.path)          # атомарно: обрыв посреди записи не портит CRM

    def find(self, row: dict) -> dict | None:
        for i in source_ids(row):
            if i in self.by_id:
                return self.leads[self.by_id[i]]
        e = _email(row.get("email", ""))
        if e and e in self.by_email:
            return self.leads[self.by_email[e]]
        if row.get("phone") and not _shared_phone(row) and row["phone"] in self.by_phone:
            return self.leads[self.by_phone[row["phone"]]]
        return None

    def find_by_msgid(self, msgid: str) -> dict | None:
        k = self.by_msgid.get(msgid)
        return self.leads[k] if k else None

    def stage(self, row: dict) -> str:
        r = self.find(row)
        return r["stage"] if r else ""

    def event(self, row: dict, event: str, detail: str = "", now: datetime | None = None,
              msgid: str = "", auto: bool = False) -> dict:
        """auto=True — событие от автоматики (письмо, разбор почты): не откатывает этап, поставленный
        человеком (звонок/интерес/сделка/отказ), и не перетирает отписку."""
        if event not in EVENTS:
            raise ValueError(f"неизвестное событие {event}; есть: {', '.join(EVENTS)}")
        now = now or datetime.now()
        r = self.find(row)
        if r is None:
            r = {"key": row["key"], "name": row.get("name", ""), "email": _email(row.get("email", "")),
                 "phone": row.get("phone", ""), "stage": "", "last": "", "note": "", "history": [],
                 "ids": [], "msgids": []}
            self.leads[row["key"]] = r
        r.setdefault("ids", [])
        r.setdefault("msgids", [])
        new = EVENTS[event]
        cur = r["stage"]
        keep = (cur in STOP and event not in ("deal", "interested")) or (auto and cur in MANUAL_OR_LATER)
        if not keep:
            r["stage"] = new
        r["last"] = now.strftime("%Y-%m-%d %H:%M")
        if detail:
            r["note"] = detail
        r["history"].append({"at": r["last"], "event": event, "detail": detail})
        for i in sorted(source_ids(row)):
            if i not in r["ids"]:
                r["ids"].append(i)
        if msgid and msgid not in r["msgids"]:
            r["msgids"].append(msgid)
        if row.get("email") and not r.get("email"):
            r["email"] = _email(row["email"])
        if row.get("phone") and not r.get("phone"):
            r["phone"] = row["phone"]
        r["phone_shared"] = _shared_phone(row) or r.get("phone_shared", False)
        self._reindex()
        return r

    def last_event_at(self, row: dict, event: str) -> datetime | None:
        r = self.find(row)
        for h in reversed(r["history"] if r else []):
            if h["event"] == event:
                return datetime.strptime(h["at"], "%Y-%m-%d %H:%M")
        return None

    def sent_on(self, day: datetime) -> int:
        """Сколько писем уже ушло в этот день — дневной лимит считается на день, а не на запуск."""
        d = day.strftime("%Y-%m-%d")
        return sum(1 for r in self.leads.values() for h in r["history"]
                   if h["event"] in SENT_EVENTS and h["at"].startswith(d))

    def stopped(self, row: dict) -> bool:
        return self.stage(row) in STOP

    def fill_columns(self, rows: list[dict]) -> None:
        """crm_stage / crm_last / crm_note в выгрузке базы."""
        for row in rows:
            r = self.find(row)
            if r:
                row["crm_stage"], row["crm_last"], row["crm_note"] = r["stage"], r["last"], r["note"]
