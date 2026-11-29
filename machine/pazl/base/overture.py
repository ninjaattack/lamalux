"""Overture Maps Places — открытая база мест (Microsoft, Meta, Amazon и др.), бесплатно, без ключа.
Лицензии в sources[].license (CDLA-Permissive / ODbL / Apache). Читаем parquet с публичного S3 через DuckDB:
скачиваются только нужные куски по bbox, весь мир не тянем. Нужен пакет duckdb (.venv проекта).
"""
from __future__ import annotations

import json
import time

from .common import norm_phone, row
from .segments import classify

RELEASE = "2026-11-18.0"   # список выпусков: https://overturemaps-us-west-2.s3.amazonaws.com/?list-type=2&prefix=release/&delimiter=/
BOXES = [(-9.4, 35.2, 4.4, 43.9), (-18.2, 27.6, -13.3, 29.5)]   # (xmin, ymin, xmax, ymax): материк+Балеары+Сеута/Мелилья, Канары


def tiles(step: float = 2.0) -> list[tuple]:
    """BOXES, порезанные на квадраты step°: один запрос на всю Испанию не укладывался в 25 мин (27.11),
    квадрат 0,15° (Валенсия) — 20 с. Квадратами виден прогресс и можно продолжить после обрыва."""
    out = []
    for a, b, c, d in BOXES:
        x = a
        while x < c:
            y = b
            while y < d:
                out.append((round(x, 3), round(y, 3), round(min(x + step, c), 3), round(min(y + step, d), 3)))
                y += step
            x += step
    return out


def fetch(release: str = RELEASE, step: float = 2.0, done: dict | None = None, log=print, save=None) -> list[dict]:
    """done — {ключ квадрата: [места]} уже скачанного (продолжение); save(done) зовётся после каждого квадрата."""
    import duckdb
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs; SET s3_region='us-west-2'; "
                "SET enable_http_metadata_cache=true; SET parquet_metadata_cache=true;")
    src = f"s3://overturemaps-us-west-2/release/{release}/theme=places/type=place/*"
    done = done if done is not None else {}
    all_tiles = tiles(step)
    for n, t in enumerate(all_tiles, 1):
        k = ",".join(map(str, t))
        if k in done:
            continue
        t0 = time.time()
        done[k] = _query(con, src, [t])
        log(f"  квадрат {n}/{len(all_tiles)} {k}: {len(done[k])} мест, {time.time() - t0:.0f} с")
        if save:
            save(done)
    seen, out = set(), []
    for places in done.values():
        for p in places:
            if p["id"] not in seen:
                seen.add(p["id"])
                out.append(p)
    return out


def _query(con, src: str, boxes) -> list[dict]:
    box = " OR ".join(f"(bbox.xmin >= {a} AND bbox.xmin < {c} AND bbox.ymin >= {b} AND bbox.ymin < {d})"
                      for a, b, c, d in boxes)
    q = f"""
    SELECT id, names.primary AS name, brand.names.primary AS brand, taxonomy.primary AS cat,
           basic_category, confidence, operating_status, websites, emails, socials, phones,
           addresses, (bbox.ymin + bbox.ymax) / 2 AS lat, (bbox.xmin + bbox.xmax) / 2 AS lon,
           list_transform(sources, s -> s.dataset) AS datasets
    FROM read_parquet('{src}', hive_partitioning=1)
    WHERE ({box})
      AND (taxonomy.primary ILIKE '%laund%' OR basic_category ILIKE '%laund%'
           OR list_contains(taxonomy.alternates, 'laundromat'))
    """
    cols = [c for c in ("id", "name", "brand", "cat", "basic_category", "confidence", "operating_status",
                        "websites", "emails", "socials", "phones", "addresses", "lat", "lon", "datasets")]
    out = []
    for rec in con.execute(q).fetchall():
        d = dict(zip(cols, rec))
        addr = (d["addresses"] or [{}])[0] or {}
        if addr.get("country") not in (None, "", "ES"):
            continue
        out.append(d)
    return json.loads(json.dumps(out, default=str))


def to_row(p: dict) -> dict:
    name = p.get("name") or ""
    cat = (p.get("cat") or "") + " " + (p.get("basic_category") or "")
    chain, seg, kind = classify(name, p.get("brand") or "")
    if kind == "unknown" and "laundromat" in cat:
        kind = "self"
    if "dry_clean" in cat and not chain:
        kind = "dry"
    addr = (p.get("addresses") or [{}])[0] or {}
    socials = p.get("socials") or []
    insta = next((s for s in socials if "instagram.com" in s), "")
    phone = next((x for x in (norm_phone(ph) for ph in p.get("phones") or []) if x), "")
    status = {"permanently_closed": "CLOSED_PERMANENTLY", "temporarily_closed": "CLOSED_TEMPORARILY"}.get(
        p.get("operating_status") or "", "")
    return row(
        key=f"ov:{p['id']}", ov_id=p["id"], sources="overture", name=name, chain=chain, segment=seg, kind=kind,
        city=addr.get("locality") or "", postcode=addr.get("postcode") or "", address=addr.get("freeform") or "",
        phone=phone, email=((p.get("emails") or [""])[0] or "").lower(), website=(p.get("websites") or [""])[0] or "",
        instagram=insta, status=status, lat=p.get("lat"), lon=p.get("lon"),
    )
