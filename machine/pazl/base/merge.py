"""Склейка источников (Google → Overture → OSM): одна точка — одна строка. Старший источник главный,
из следующих добираем пустые поля. Совпадение: тот же телефон или ≤80 м и общее слово в названии."""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from . import province
from .common import FIELDS, dist_m, is_mobile, name_tokens
from .segments import SEG_CHAIN, SEG_INDEP, segment_for

NEAR_M = 80


PHONE_NEAR_M = 1000         # один и тот же номер, но дальше 1 км — разные точки одной сети (ревью 27.11)


def _dist(a: dict, b: dict) -> float | None:
    try:
        return dist_m(float(a["lat"]), float(a["lon"]), float(b["lat"]), float(b["lon"]))
    except (TypeError, ValueError):
        return None


def _same(a: dict, b: dict, shared: set[str] | frozenset[str] = frozenset()) -> bool:
    d = _dist(a, b)
    if a["phone"] and a["phone"] == b["phone"] and a["phone"] not in shared:
        return d is None or d <= PHONE_NEAR_M
    if d is None or d > NEAR_M:
        return False
    ta, tb = name_tokens(a["name"]), name_tokens(b["name"])
    return bool(ta & tb) or (not ta and not tb) or d <= 15


FILL = ("phone", "email", "website", "instagram", "postcode", "city", "address", "chain",
        "osm_id", "google_id", "ov_id")


def _cell(r: dict) -> tuple:
    return round(float(r["lat"]), 2), round(float(r["lon"]), 2)     # сетка ~1 км для поиска соседей


def _fold(out: list[dict], extra: list[dict]) -> list[dict]:
    """Добавляет строки extra в out: совпавшие дополняют существующую (пустые поля), остальные — новыми."""
    idx: dict[tuple, list[int]] = {}
    for i, r in enumerate(out):
        if r["lat"] not in ("", None):
            idx.setdefault(_cell(r), []).append(i)
    # общий номер сети (3+ точек) не склеивает: иначе 5 точек La Wash сливались в одну строку (ревью 27.11)
    pc = Counter(r["phone"] for r in out + extra if r["phone"])
    shared = {p for p, n in pc.items() if n >= SHARED_MIN}
    phones = {r["phone"]: i for i, r in enumerate(out) if r["phone"] and r["phone"] not in shared}
    base_len = len(out)
    for o in extra:
        hit = phones.get(o["phone"]) if o["phone"] else None
        if hit is not None and not _same(out[hit], o, shared):
            hit = None                                   # тот же номер, но далеко — другая точка
        if hit is None and o["lat"] not in ("", None):
            la, lo = _cell(o)
            near = [i for dy in (-0.01, 0, 0.01) for dx in (-0.01, 0, 0.01)
                    for i in idx.get((round(la + dy, 2), round(lo + dx, 2)), [])]
            hit = next((i for i in near if i < base_len and _same(out[i], o, shared)), None)
        if hit is None:
            out.append(dict(o))
            continue
        g = out[hit]
        if o["sources"] not in g["sources"].split("+"):
            g["sources"] += "+" + o["sources"]
        if g["kind"] in ("unknown", "") and o["kind"] in ("self", "dry", "own"):
            g["kind"] = o["kind"]
        for f in FILL:
            if not g[f] and o[f]:
                g[f] = o[f]
        if g["chain"] and g["segment"] in ("", SEG_INDEP):
            g["segment"] = segment_for(g["chain"])      # сеть пришла из другого источника — и сегмент её
    return out


def merge(*sources: list[dict]) -> list[dict]:
    """merge(google, overture, osm): старший источник первым, следующие только дополняют."""
    out: list[dict] = []
    for rows in sources:
        out = _fold(out, rows)
    for r in out:
        r["mobile"] = "да" if is_mobile(r["phone"]) else ""
        r["email"] = (r["email"] or "").strip().lower()     # Info@Lav.es и info@lav.es — один адрес (ревью 27.11)
        if not r["segment"] and r["kind"] == "self":
            r["segment"] = segment_for(r["chain"])
    mark_shared_phones(out)
    province.fill(out)
    return out


SHARED_MIN = 3


def mark_shared_phones(rows: list[dict]) -> None:
    """Один номер у 3+ точек — это центральный номер сети/франшизы, а не владелец (La Wash — 110 точек,
    27.11). Помечаем в note; точку без известной сети с таким номером считаем сетью."""
    cnt = Counter(r["phone"] for r in rows if r["phone"])
    ecnt = Counter(r["email"].lower() for r in rows if r["email"])
    for r in rows:
        r["note"] = ""                      # колонка только наша — пересчитываем целиком (можно звать повторно)
        n = cnt.get(r["phone"], 0) if r["phone"] else 0
        if n >= SHARED_MIN:
            r["note"] = f"общий номер сети ({n} точек)"
            if not r["chain"] and r["kind"] == "self":
                r["chain"] = f"сеть по общему номеру {r['phone']}"
                r["segment"] = SEG_CHAIN
        m = ecnt.get(r["email"].lower(), 0) if r["email"] else 0
        if m >= SHARED_MIN:       # почта сети или подрядчика (madese@madese.com ×13), а не владелец
            r["note"] = "; ".join(x for x in (r["note"], f"общая почта ({m} точек)") if x)


def targets(rows: list[dict]) -> list[dict]:
    """Кому предлагать: явное самообслуживание, не закрытые навсегда. «unknown» (обычные лавандерии без
    метки) и химчистки — только в полном файле."""
    return [r for r in rows if r["kind"] == "self" and r["status"] != "CLOSED_PERMANENTLY"]


def write_csv(rows: list[dict], path: Path) -> None:
    """CSV с «;» и BOM — Excel с русской/испанской локалью открывает без мастера импорта."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def summary(rows: list[dict]) -> str:
    t = targets(rows)
    c = Counter(r["segment"] for r in t)
    cities = Counter(r["province"] or "—" for r in t).most_common(12)
    lines = [
        f"Всего точек: {len(rows)}, целевых (самообслуживание): {len(t)}",
        f"с телефоном: {sum(1 for r in t if r['phone'])} (мобильный: {sum(1 for r in t if r['mobile'])}; "
        f"свой, не общий номер сети: {sum(1 for r in t if r['phone'] and not r['note'].startswith('общий номер'))}), "
        f"с почтой: {sum(1 for r in t if r['email'])} (своя, не общая: "
        f"{sum(1 for r in t if r['email'] and 'общая почта' not in r['note'])}), с сайтом: {sum(1 for r in t if r['website'])}",
        "по сегментам: " + "; ".join(f"{k or '—'} — {v}" for k, v in c.most_common()),
        "сети: " + "; ".join(f"{k} — {v}" for k, v in Counter(r["chain"] for r in t if r["chain"]).most_common(10)),
        "провинции: " + ", ".join(f"{k} {v}" for k, v in cities),
        "источники: " + ", ".join(f"{k} {v}" for k, v in Counter(r["sources"] for r in rows).most_common()),
    ]
    return "\n".join(lines)
