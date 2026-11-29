"""Общее для сборщика базы прачечных: строка базы, нормализация телефонов и названий, расстояние."""
from __future__ import annotations

import math
import re
import unicodedata

# Поля строки базы (порядок = колонки CSV)
FIELDS = [
    "key", "sources", "name", "chain", "segment", "kind", "province", "city", "postcode", "address",
    "phone", "mobile", "note", "email", "website", "instagram", "rating", "reviews", "status",
    "lat", "lon", "maps_url", "osm_id", "google_id", "ov_id",
    "crm_stage", "crm_last", "crm_note",          # пустые колонки под простую CRM (таблица): этап, дата, заметка
]


def row(**kw) -> dict:
    r = {f: "" for f in FIELDS}
    r.update({k: v for k, v in kw.items() if v is not None})
    return r


def ref_code(r: dict) -> str:
    """Короткий код лида для ссылок (6 знаков). Считается от телефона/почты — они не меняются при пересборке
    базы, в отличие от key. Обратно: outreach.py ref <код>."""
    import hashlib
    basis = r.get("phone") or (r.get("email") or "").lower() or r.get("key", "")
    n = int(hashlib.sha1(basis.encode()).hexdigest()[:10], 16)
    alphabet = "abcdefghjkmnpqrstuvwxyz23456789"          # без 0/o, 1/l/i — диктуется по телефону
    out = ""
    for _ in range(6):
        n, k = divmod(n, len(alphabet))
        out += alphabet[k]
    return out


def source_ids(r: dict) -> set[str]:
    """Все id точки во всех источниках — стабильнее, чем key (key = id старшего источника и меняется,
    когда точку находит новый источник). По ним CRM узнаёт точку после пересборки базы."""
    ids = {r.get("key", "")}
    for f, p in (("osm_id", "osm:"), ("google_id", "g:"), ("ov_id", "ov:")):
        if r.get(f):
            ids.add(p + r[f])
    return {i for i in ids if i}


def norm_text(s: str) -> str:
    """нижний регистр, без диакритики (lavandería → lavanderia), только буквы/цифры через пробел."""
    s = unicodedata.normalize("NFKD", (s or "").lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^0-9a-z]+", " ", s).split())


def norm_phone(s: str) -> str:
    """Первый испанский номер в формате +34XXXXXXXXX или "" (иностранные — как есть с +)."""
    for part in re.split(r"[;,/]| y | o ", s or ""):
        d = re.sub(r"\D", "", part)
        if not d:
            continue
        if d.startswith("0034"):
            d = d[4:]
        elif d.startswith("34") and len(d) == 11:
            d = d[2:]
        elif part.strip().startswith("+") and not d.startswith("34"):
            return "+" + d          # чужая страна — не трогаем
        if len(d) == 9 and d[0] in "6789":
            return "+34" + d
    return ""


def is_mobile(phone: str) -> bool:
    """Испанские мобильные начинаются с 6 или 7 — по ним в принципе возможен WhatsApp."""
    return phone.startswith("+34") and phone[3:4] in ("6", "7")


def dist_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


GENERIC = {"lavanderia", "lavanderias", "autoservicio", "self", "service", "laundry", "la", "el", "de",
           "del", "y", "24h", "24", "h", "wash", "lavado"}


def name_tokens(name: str) -> set[str]:
    return {t for t in norm_text(name).split() if t not in GENERIC and len(t) > 1}
