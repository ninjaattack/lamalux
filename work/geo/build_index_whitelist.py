#!/usr/bin/env python3
"""Белый список индексации городов /zonas/ -> work/geo/index_whitelist.json.

  python3 -I work/geo/build_index_whitelist.py

Правило (оценка доказательств спроса, баллы):
  A. nicho_x_ciudad.md, раздел 2: систематическая проверка 28 городов, подсказка «lavadoras industriales {ciudad}»
     есть у 15. Прямое попадание = 2 балла. Прямая проверка без подсказки = город исключается.
  B. work/research/keywords.csv, кластер «Geo B2B»: подсказки «lavadora(s) industrial(es) {ciudad}», найденные
     от других сидов. 1 балл за каждый список, где фраза встретилась (колонка source, «в N списках»), по всем фразам.
  В индекс: балл >= 2 (подсказка подтверждена дважды), плюс города с собственной местной фактурой
  (точки сети Flander: Valencia, Torrent). Остальные города: noindex,follow, вне sitemap.
Данные INE EOH/VTE без своей местной фактуры город в индекс не вводят (nicho_x_ciudad.md, раздел 6, п. 5).
"""
import csv
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
NOTES = "work/research/research_notes/LamaLux план лидерства в Испании/nicho_x_ciudad.md"
SUGGEST = "https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q="

# A: раздел 2 nicho_x_ciudad.md (собрано 14.11.2026). Имя в запросе -> slug страницы города.
A_HIT = {"madrid": "madrid", "barcelona": "barcelona", "valencia": "valencia", "sevilla": "sevilla", "zaragoza": "zaragoza",
         "malaga": "malaga", "murcia": "murcia", "las palmas": "las-palmas-de-gran-canaria", "bilbao": "bilbao",
         "alicante": "alicante", "cordoba": "cordoba", "valladolid": "valladolid", "vigo": "vigo",
         "tenerife": "santa-cruz-de-tenerife", "santiago": "santiago-de-compostela"}
A_EMPTY = {"gijon": "gijon", "hospitalet": "l-hospitalet-de-llobregat", "vitoria": "vitoria-gasteiz", "coruna": "a-coruna",
           "granada": "granada", "elche": "elche", "benidorm": "benidorm", "marbella": "marbella", "salamanca": "salamanca",
           "san sebastian": "donostia", "ibiza": "eivissa", "castellon": "castellon-de-la-plana", "palma": "palma"}
MAPPED = {"tenerife": "Подсказка называет остров; Santa Cruz de Tenerife его столица и единственная страница с «Tenerife» в названии.",
          "santiago": "«Santiago» в Испании = Santiago de Compostela.",
          "las palmas": "«Las Palmas» = Las Palmas de Gran Canaria."}
LOCAL = {"valencia": "Сеть Flander: 16 лавандерий в городе (work/content/points.json).",
         "torrente": "Сеть Flander: лавандерия Carrer Camí Reial, 90, Torrent (work/content/points.json)."}


def main():
    cities = {c["slug"]: c for c in json.loads((ROOT / "work/geo/city_facts.json").read_text(encoding="utf-8"))}
    score, ev = {}, {}

    def add(sl, pts, item):
        score[sl] = score.get(sl, 0) + pts
        ev.setdefault(sl, []).append(item)

    for q, sl in A_HIT.items():
        add(sl, 2, {"src": f"{NOTES}, раздел 2", "query": f"lavadoras industriales {q}", "url": SUGGEST + quote(f"lavadoras industriales {q}"),
                    "note": MAPPED.get(q, "")})
    for r in csv.DictReader(open(ROOT / "work/research/keywords.csv", encoding="utf-8")):
        if not r["cluster"].startswith("Geo B2B"):
            continue
        m = re.match(r"/zonas/[^/]+/([^/]+)/$", r["existing_page"] or "")
        if not m:
            continue  # фраза про регион (canarias) или город вне гида (andújar, antequera)
        sl = m.group(1)
        n = int((re.search(r"в (\d+) списк", r["source"]) or [0, 1])[1])
        add(sl, n, {"src": "work/research/keywords.csv (Geo B2B)", "query": r["keyword"], "url": r["evidence_url"], "lists": n})

    empty = set(A_EMPTY.values())
    assert all(v in cities for v in list(A_HIT.values()) + list(A_EMPTY.values()) + list(LOCAL)), "slug не найден в city_facts.json"
    rows = []
    for sl in sorted(set(score) | set(LOCAL), key=lambda s: -cities[s]["pop"]):
        why, s = [], score.get(sl, 0)
        if sl in LOCAL:
            why.append("local")
        if s >= 2 and sl not in empty:
            why.append("demanda")
        if not why:
            continue
        c = cities[sl]
        rows.append({"slug": sl, "name": c["name"], "ccaa": c["ccaa"], "score": s, "why": why,
                     "local": LOCAL.get(sl, ""), "evidence": ev.get(sl, [])})
    left = [{"slug": sl, "name": cities[sl]["name"], "score": score[sl],
             "reason": "в прямой проверке A подсказки нет" if sl in empty else "подсказка только в 1 списке B"}
            for sl in sorted(score, key=lambda s: -cities[s]["pop"]) if sl not in {r["slug"] for r in rows}]
    out = {"_about": "Какие города /zonas/ индексировать. Хаб и 19 регионов индексируются всегда. Остальные города: noindex,follow, вне sitemap.",
           "_rule": "В индекс: (1) подсказка Google «lavadora(s) industrial(es) {ciudad}» подтверждена дважды: прямая проверка 28 городов "
                    "(2 балла) или не меньше 2 списков в keywords.csv (по 1 баллу); города, у которых прямая проверка пустая, исключены; "
                    "(2) или своя местная фактура: точка сети Flander. Данные INE без своей местной фактуры город в индекс не вводят.",
           "_sources": [NOTES + " (разделы 2 и 6.5)", "work/research/keywords.csv", "work/content/points.json"],
           "_built": "2026-11-14, work/geo/build_index_whitelist.py",
           "cities": rows, "not_indexed_with_some_evidence": left}
    (ROOT / "work/geo/index_whitelist.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(rows), [r["name"] for r in rows])
    print("с признаками, но вне индекса:", [(x["name"], x["reason"]) for x in left])


if __name__ == "__main__":
    main()
