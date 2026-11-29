"""Таблица для менеджера LamaLux (Карлос — испанец, «аналоговый», CRM у них нет): звонки + WhatsApp в один клик.
Это и есть «простая CRM» с созвона: Карлос ставит estado/nota в таблице (Excel или Google Таблицы),
`outreach.py import` возвращает их в data/crm.json.

Кто в таблице: свои номера (не общий номер сети), не отписавшиеся/не отказавшие/не в сделке.
Порядок: независимые → La Colada → франчайзи; внутри — мобильные первыми, затем провинция.
WhatsApp — ссылка wa.me с готовым текстом: открывается чат, Карлос сам смотрит и нажимает «отправить».
Массовой автоотправки нет сознательно: WhatsApp банит номер за рассылку незнакомым.
"""
from __future__ import annotations

import csv
import urllib.parse
from pathlib import Path

from .crm import CRM, EVENTS, STOP
from .segments import SEG_CHAIN, SEG_COLADA, SEG_INDEP

SKIP = STOP | {"ответил", "интерес", "сделка"}        # после «звонок» остаётся в таблице — перезвонить
ORDER = {SEG_INDEP: 0, SEG_COLADA: 1, SEG_CHAIN: 2}
SEG_ES = {SEG_INDEP: "independiente", SEG_COLADA: "La Colada (Primus)", SEG_CHAIN: "franquicia"}
WA_TPL = {SEG_INDEP: "wa_independent", SEG_COLADA: "wa_colada", SEG_CHAIN: "wa_chain"}
QUESTION = {
    SEG_INDEP: "¿Le falta sitio para más máquinas? / ¿Qué edad tienen sus máquinas?",
    SEG_COLADA: "¿Sigue con las Primus?",
    SEG_CHAIN: "¿Compra la maquinaria usted o la central?",
}
# estado в таблице (испанский) ↔ событие CRM
ESTADO = {"llamado": "call", "interesado": "interested", "venta": "deal", "no interesa": "no", "baja": "baja",
          "respondió": "replied"}
STAGE_ES = {EVENTS[v]: k for k, v in ESTADO.items()} | {"письмо 1": "email 1", "письмо 2": "email 2",
                                                         "не доставлено": "email no entregado"}
COLUMNS = ["prioridad", "nombre", "segmento", "pregunta", "provincia", "ciudad", "dirección", "teléfono", "móvil",
           "whatsapp", "email", "web", "mapa", "estado", "fecha", "nota", "id"]
ESTADO_HELP = "estado: " + " / ".join(ESTADO)


def maps_link(r: dict) -> str:
    if r.get("maps_url"):
        return r["maps_url"]
    if r.get("lat") not in ("", None):
        return f"https://www.google.com/maps/search/?api=1&query={r['lat']},{r['lon']}"
    return ""


def wa_link(phone: str, text: str) -> str:
    return f"https://wa.me/{phone.lstrip('+')}?text={urllib.parse.quote(text)}"


def queue(rows: list[dict], crm: CRM, wa_text=None) -> list[dict]:
    """wa_text(row) -> str | None — готовый текст WhatsApp; None — колонку не заполняем (нет настроек)."""
    out = []
    for r in rows:
        if r["kind"] != "self" or not r["phone"] or r.get("note", "").startswith("общий номер"):
            continue
        if r["segment"] not in ORDER or crm.stage(r) in SKIP:
            continue
        out.append(r)
    out.sort(key=lambda r: (ORDER[r["segment"]], r["mobile"] != "да", r["province"] or "~", r["city"], r["name"]))
    res = []
    for i, r in enumerate(out, 1):
        c = crm.find(r) or {}
        text = wa_text(r) if (wa_text and r["mobile"] == "да") else None
        res.append({"prioridad": i, "nombre": r["name"], "segmento": SEG_ES[r["segment"]],
                    "pregunta": QUESTION[r["segment"]], "provincia": r["province"], "ciudad": r["city"],
                    "dirección": r["address"], "teléfono": r["phone"], "móvil": "sí" if r["mobile"] == "да" else "",
                    "whatsapp": wa_link(r["phone"], text) if text else "", "email": r["email"], "web": r["website"],
                    "mapa": maps_link(r), "estado": STAGE_ES.get(c.get("stage", ""), c.get("stage", "")),
                    "fecha": c.get("last", ""), "nota": c.get("note", ""), "id": r["key"]})
    return res


def write(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, delimiter=";")
        w.writeheader()
        w.writerows(rows)


def import_sheet(path: Path, rows_by_key: dict[str, dict], crm: CRM, log=print) -> dict:
    """Читает таблицу, которую заполнил менеджер (CSV из Excel/Google Таблиц, «;» или «,»), и переносит
    новые estado/nota в CRM. Строки без изменений пропускаем; незнакомый estado — в лог, не угадываем."""
    raw = path.read_text(encoding="utf-8-sig")
    dialect = ";" if raw.split("\n", 1)[0].count(";") >= raw.split("\n", 1)[0].count(",") else ","
    stats = {"обновлено": 0, "без изменений": 0, "не понял estado": 0, "нет в базе": 0}
    for rec in csv.DictReader(raw.splitlines(), delimiter=dialect):
        estado = (rec.get("estado") or "").strip().lower()
        nota = (rec.get("nota") or "").strip()
        if not estado:
            continue
        ev = ESTADO.get(estado)
        if not ev:
            stats["не понял estado"] += 1
            log(f"? {rec.get('nombre', '')}: estado «{estado}» — нужно одно из: {', '.join(ESTADO)}")
            continue
        row = rows_by_key.get((rec.get("id") or "").strip())
        if not row:
            stats["нет в базе"] += 1
            continue
        cur = crm.find(row) or {}
        if cur.get("stage") == EVENTS[ev] and (cur.get("note") or "") == nota:
            stats["без изменений"] += 1
            continue
        crm.event(row, ev, nota)
        stats["обновлено"] += 1
    crm.save()
    return stats
