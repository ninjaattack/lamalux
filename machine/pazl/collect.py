"""Сборщик базы прачечных самообслуживания Испании для LamaLux.

  python collect.py osm                       # OpenStreetMap → data/osm.json (бесплатно)
  python collect.py overture                  # Overture Maps → data/overture.json (бесплатно, нужен duckdb в .venv)
  python collect.py google --max-requests 50  # Google Places → data/google.json (платно, нужен ключ)
  python collect.py sites                     # почты/Instagram с сайтов из базы → data/sites.json
  python collect.py build                     # склейка → data/база.csv, data/база_все.csv + сводка

Данные (телефоны владельцев — это персональные данные) лежат только в data/, в git не идут.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from base import crm, google, merge, osm, overture, sites

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def _load(name: str, default):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def _save(name: str, obj) -> None:
    DATA.mkdir(exist_ok=True)
    (DATA / name).write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")


def cmd_osm(_a) -> None:
    els = osm.fetch()
    _save("osm.json", els)
    print(f"OSM: {len(els)} объектов → data/osm.json")


def cmd_overture(_a) -> None:
    done = _load("overture_tiles.json", {})          # продолжение после обрыва
    els = overture.fetch(done=done, save=lambda d: _save("overture_tiles.json", d),
                         log=lambda s: print(s, flush=True))
    _save("overture.json", els)
    print(f"Overture: {len(els)} мест → data/overture.json")


def cmd_google(a) -> None:
    key = google.load_key(ROOT)
    if not key:
        sys.exit("Нет ключа: положи GOOGLE_MAPS_KEY=... в .env проекта (файл в git не идёт).")
    s = google.Searcher(key, cache_dir=DATA / "google_cache", max_requests=a.max_requests)
    found = s.cover(google.start_rects(a.region))
    old = _load("google.json", {})
    old.update(found)
    _save("google.json", old)
    print(f"Google: {len(found)} мест за прогон, всего в файле {len(old)}; "
          f"платных запросов {s.paid}, страниц всего {s.calls}")


def all_rows() -> list[dict]:
    g = [google.to_row(p) for p in _load("google.json", {}).values() if google.in_spain(p)]
    ov = [overture.to_row(p) for p in _load("overture.json", [])]
    om = [osm.to_row(e) for e in _load("osm.json", [])]
    rows = merge.merge(g, ov, om)
    sites.clean_emails(rows)
    cache = _load("sites.json", {})
    if cache:
        sites.apply(rows, cache)
    merge.mark_shared_phones(rows)       # заново: почты с сайтов добавились после склейки
    crm.CRM(DATA / "crm.json").fill_columns(rows)
    return rows


def cmd_sites(_a) -> None:
    rows = [r for r in merge.targets(all_rows()) if not r["email"]]     # у кого почта уже есть — не ходим
    cache = sites.enrich(rows, DATA / "sites.json", log=lambda s: print(s, flush=True))
    found = sum(1 for c in cache.values() if c["emails"])
    print(f"сайтов в кэше: {len(cache)}, с почтой: {found}")


def cmd_build(_a) -> None:
    rows = all_rows()
    rows.sort(key=lambda r: (r["province"] or "~", r["city"] or "~", r["name"]))
    merge.write_csv(merge.targets(rows), DATA / "база.csv")
    merge.write_csv(rows, DATA / "база_все.csv")
    text = merge.summary(rows)
    (DATA / "сводка.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description="база прачечных Испании")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, fn in (("osm", cmd_osm), ("overture", cmd_overture), ("sites", cmd_sites), ("build", cmd_build)):
        sub.add_parser(name).set_defaults(fn=fn)
    g = sub.add_parser("google")
    g.add_argument("--max-requests", type=int, default=50, help="предел платных запросов за прогон")
    g.add_argument("--region", choices=["all", "mainland", "canarias"], default="all")
    g.set_defaults(fn=cmd_google)
    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
