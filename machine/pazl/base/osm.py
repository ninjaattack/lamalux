"""OpenStreetMap (Overpass API): бесплатно, данные ODbL. Полнота низкая (≈1400 точек, телефон у ~10%),
поэтому это проверка и добавка к Google, а не основа."""
from __future__ import annotations

import json
import urllib.parse
import urllib.request

from .common import norm_phone, row
from .segments import classify

URL = "https://overpass-api.de/api/interpreter"
QUERY = """
[out:json][timeout:180];
area["ISO3166-1"="ES"][admin_level=2]->.es;
( nwr["shop"="laundry"](area.es); nwr["shop"="dry_cleaning"]["self_service"="yes"](area.es); );
out center tags;
"""


def fetch(timeout: int = 240) -> list[dict]:
    req = urllib.request.Request(URL, data=urllib.parse.urlencode({"data": QUERY}).encode(),
                                 headers={"User-Agent": "laundry-research/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)["elements"]


def to_row(el: dict) -> dict:
    t = el.get("tags", {})
    lat = el.get("lat", el.get("center", {}).get("lat"))
    lon = el.get("lon", el.get("center", {}).get("lon"))
    name = t.get("name") or t.get("brand") or ""
    chain, seg, kind = classify(name, t.get("brand", ""), t.get("self_service", ""))
    street = " ".join(x for x in (t.get("addr:street", ""), t.get("addr:housenumber", "")) if x)
    city = t.get("addr:city", "")
    phone = norm_phone(t.get("phone") or t.get("contact:phone") or t.get("contact:mobile") or "")
    return row(
        key=f"osm:{el['type']}/{el['id']}", sources="osm", name=name, chain=chain, segment=seg, kind=kind,
        city=city, postcode=t.get("addr:postcode", ""), address=", ".join(x for x in (street, city) if x),
        phone=phone, email=t.get("email") or t.get("contact:email") or "",
        website=t.get("website") or t.get("contact:website") or "",
        instagram=t.get("contact:instagram", ""), lat=lat, lon=lon, osm_id=f"{el['type']}/{el['id']}",
    )
