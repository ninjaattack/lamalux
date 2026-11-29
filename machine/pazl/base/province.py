"""Провинция по почтовому индексу: в Испании первые 2 цифры индекса = код провинции (01–52).
Где индекса нет (в OSM — у большинства), берём провинцию ближайшей точки с индексом в пределах 25 км."""
from __future__ import annotations

import re

from .common import dist_m

PROVINCES = {
    "01": "Álava", "02": "Albacete", "03": "Alicante", "04": "Almería", "05": "Ávila", "06": "Badajoz",
    "07": "Baleares", "08": "Barcelona", "09": "Burgos", "10": "Cáceres", "11": "Cádiz", "12": "Castellón",
    "13": "Ciudad Real", "14": "Córdoba", "15": "A Coruña", "16": "Cuenca", "17": "Girona", "18": "Granada",
    "19": "Guadalajara", "20": "Gipuzkoa", "21": "Huelva", "22": "Huesca", "23": "Jaén", "24": "León",
    "25": "Lleida", "26": "La Rioja", "27": "Lugo", "28": "Madrid", "29": "Málaga", "30": "Murcia",
    "31": "Navarra", "32": "Ourense", "33": "Asturias", "34": "Palencia", "35": "Las Palmas",
    "36": "Pontevedra", "37": "Salamanca", "38": "Santa Cruz de Tenerife", "39": "Cantabria",
    "40": "Segovia", "41": "Sevilla", "42": "Soria", "43": "Tarragona", "44": "Teruel", "45": "Toledo",
    "46": "Valencia", "47": "Valladolid", "48": "Bizkaia", "49": "Zamora", "50": "Zaragoza", "51": "Ceuta",
    "52": "Melilla",
}
NEAR_M = 25_000


def by_postcode(pc: str) -> str:
    m = re.fullmatch(r"\s*(\d{5})\s*", pc or "")
    return PROVINCES.get(m.group(1)[:2], "") if m else ""


def fill(rows: list[dict]) -> None:
    """Проставляет province на месте. Город-цифры (ошибка в OSM: addr:city=25724) переносит в индекс."""
    for r in rows:
        if re.fullmatch(r"\d{5}", str(r.get("city", "")).strip()):
            r["postcode"] = r["postcode"] or r["city"].strip()
            r["city"] = ""
        r["province"] = by_postcode(r["postcode"])
    known = [r for r in rows if r["province"] and r["lat"] not in ("", None)]
    for r in rows:
        if r["province"] or r["lat"] in ("", None):
            continue
        la, lo = float(r["lat"]), float(r["lon"])
        best, bd = "", NEAR_M
        for k in known:
            if abs(float(k["lat"]) - la) > 0.3 or abs(float(k["lon"]) - lo) > 0.4:
                continue
            d = dist_m(la, lo, float(k["lat"]), float(k["lon"]))
            if d < bd:
                best, bd = k["province"], d
        r["province"] = best
