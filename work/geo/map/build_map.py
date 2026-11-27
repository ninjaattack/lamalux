#!/usr/bin/env python3
"""Карта Испании для раздела /zonas/: общий SVG-спрайт + координаты городов.

  python3 -I work/geo/map/build_map.py

Вход (work/geo/map/src, источники и лицензии в SOURCES.md):
  geoBoundaries-ESP-ADM1_simplified.geojson  контуры 19 автономий (IGN/CNIG через geoBoundaries, CC BY 4.0)
  ne_50m_neighbors.geojson                   соседние страны для фона (Natural Earth 50m, public domain)
  ../city_facts.json                         координаты 155 городов (Wikidata)
Выход:
  site/assets/img/zonas/espana.svg   спрайт: <path id="r-<slug>"> на каждую автономию и id="nb" (соседи)
  work/geo/map/espana_map.json       размеры, bbox автономий и координаты городов в той же проекции

Проекция: коническая Ламберта (параллели 37° и 43°), как на картах IGN. Канары во врезке слева снизу.
"""
import json
import math
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = Path(__file__).resolve().parent / "src"
OUT_SVG = ROOT / "site" / "assets" / "img" / "zonas" / "espana.svg"
OUT_JSON = Path(__file__).resolve().parent / "espana_map.json"

NAMES = {  # geoBoundaries -> имена REGIONS в ядре
    "Ciudad Autónoma de Melilla": "Melilla", "Ciudad Autónoma de Ceuta": "Ceuta", "País Vasco/Euskadi": "País Vasco",
    "Comunidad Foral de Navarra": "Navarra", "Comunitat Valenciana": "Comunidad Valenciana", "Cataluña/Catalunya": "Cataluña",
    "Illes Balears": "Islas Baleares", "Principado de Asturias": "Asturias",
}
SEDE = (39.4887, -0.3893)  # LEGAL["coord"] в ядре: Avenida Burjassot 114, Valencia
W = 1000          # ширина viewBox
TOL = 0.42        # допуск упрощения в единицах viewBox (≈ 0,5 км)
MIN_AREA = 1.2    # острова меньше этого (ед.²) выбрасываем, кроме Сеуты и Мелильи


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def lcc(lat1, lat2, lat0, lon0):
    p1, p2, p0 = (math.radians(v) for v in (lat1, lat2, lat0))
    n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi / 4 + p2 / 2) / math.tan(math.pi / 4 + p1 / 2))
    F = math.cos(p1) * math.tan(math.pi / 4 + p1 / 2) ** n / n
    r0 = F / math.tan(math.pi / 4 + p0 / 2) ** n

    def f(lon, lat):
        r = F / math.tan(math.pi / 4 + math.radians(lat) / 2) ** n
        t = n * math.radians(lon - lon0)
        return r * math.sin(t), -(r0 - r * math.cos(t))  # y вниз, как в SVG
    return f


P_MAIN = lcc(37, 43, 40, -3.5)
P_CAN = lcc(28, 29, 28.5, -15.7)


def rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        for k, ring in enumerate(poly):
            yield k, ring


def area(r):
    return abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2


def dp(pts, tol):
    """Дуглас-Пекер, итеративно."""
    if len(pts) < 4:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = pts[a]; bx, by = pts[b]
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy) or 1e-9
        best, bi = -1, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            d = abs(dy * (px - ax) - dx * (py - ay)) / L if (dx or dy) else math.hypot(px - ax, py - ay)
            if d > best:
                best, bi = d, i
        if best > tol:
            keep[bi] = True
            stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]


def clip(ring, x0, y0, x1, y1):
    """Сазерленд-Ходжман по прямоугольнику."""
    def cut(pts, inside, inter):
        out = []
        for i in range(len(pts)):
            cur, prev = pts[i], pts[i - 1]
            if inside(cur):
                if not inside(prev):
                    out.append(inter(prev, cur))
                out.append(cur)
            elif inside(prev):
                out.append(inter(prev, cur))
        return out

    def ix(x):
        return lambda p, q: (x, p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]))

    def iy(y):
        return lambda p, q: (p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]), y)
    pts = ring
    for inside, inter in ((lambda p: p[0] >= x0, ix(x0)), (lambda p: p[0] <= x1, ix(x1)),
                          (lambda p: p[1] >= y0, iy(y0)), (lambda p: p[1] <= y1, iy(y1))):
        if not pts:
            break
        pts = cut(pts, inside, inter)
    return pts


def path_d(rs):
    """Относительные команды с шагом 0,1: короче в 1,5 раза, без накопления ошибки."""
    out = []
    for r in rs:
        q = [(round(x * 10), round(y * 10)) for x, y in r]
        q = [p for i, p in enumerate(q) if i == 0 or p != q[i - 1]]
        if len(q) < 3:
            continue
        s = f"M{q[0][0] / 10:g} {q[0][1] / 10:g}"
        for (ax, ay), (bx, by) in zip(q, q[1:]):
            s += f"l{(bx - ax) / 10:g} {(by - ay) / 10:g}".replace(" -", "-")
        out.append(s + "z")
    return "".join(out)


def main():
    es = json.loads((SRC / "geoBoundaries-ESP-ADM1_simplified.geojson").read_text(encoding="utf-8"))
    nb = json.loads((SRC / "ne_50m_neighbors.geojson").read_text(encoding="utf-8"))
    cities = json.loads((ROOT / "work" / "geo" / "city_facts.json").read_text(encoding="utf-8"))

    # 1. Масштаб по Испании без Канар
    raw = {}
    for f in es["features"]:
        nm = NAMES.get(f["properties"]["shapeName"], f["properties"]["shapeName"])
        raw[nm] = [(k, [P_MAIN(lon, lat) if nm != "Canarias" else P_CAN(lon, lat) for lon, lat in ring]) for k, ring in rings(f["geometry"])]
    xs = [x for nm, rs in raw.items() if nm != "Canarias" for _, r in rs for x, _ in r]
    ys = [y for nm, rs in raw.items() if nm != "Canarias" for _, r in rs for _, y in r]
    pad = 0.035 * (max(xs) - min(xs))
    bx0, by0, bx1, by1 = min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad
    k = W / (bx1 - bx0)
    H = round((by1 - by0) * k)

    def tm(p):
        return ((p[0] - bx0) * k, (p[1] - by0) * k)

    # 2. Врезка Канар: тот же масштаб × 0,6, левый нижний угол (Атлантика)
    cx = [x for _, r in raw["Canarias"] for x, _ in r]
    cy = [y for _, r in raw["Canarias"] for _, y in r]
    kc = k * 0.6
    ipad = 10
    iw, ih = (max(cx) - min(cx)) * kc + 2 * ipad, (max(cy) - min(cy)) * kc + 2 * ipad
    ix0, iy0 = 10, H - ih - 10

    def tc(p):
        return (ix0 + ipad + (p[0] - min(cx)) * kc, iy0 + ipad + (p[1] - min(cy)) * kc)

    # 3. Автономии
    regions, paths = {}, []
    for nm, rs in sorted(raw.items()):
        t = tc if nm == "Canarias" else tm
        keep_small = nm in ("Ceuta", "Melilla")
        out = []
        for hole, r in rs:
            r = [t(p) for p in r]
            a = area(r)
            if a < MIN_AREA and not (keep_small and a > 0.05):
                continue
            s = dp(r + [r[0]], TOL if not keep_small else 0.15)
            if len(s) >= 4:
                out.append(s[:-1])
        allx = [x for r in out for x, _ in r]; ally = [y for r in out for _, y in r]
        rid = "r-" + slug(nm)
        regions[nm] = {"id": rid, "bbox": [round(min(allx), 1), round(min(ally), 1), round(max(allx), 1), round(max(ally), 1)]}
        paths.append(f'<path id="{rid}" fill-rule="evenodd" vector-effect="non-scaling-stroke" d="{path_d(out)}"/>')

    # 4. Соседи: обрезка по кадру, упрощение грубее
    nb_rings = []
    for f in nb["features"]:
        for hole, ring in rings(f["geometry"]):
            r = [tm(P_MAIN(lon, lat)) for lon, lat in ring]
            r = clip(r, -6, -6, W + 6, H + 6)
            if len(r) < 3 or area(r) < 4:
                continue
            s = dp(r + [r[0]], 0.7)
            if len(s) >= 4:
                nb_rings.append(s[:-1])
    paths.insert(0, f'<path id="nb" vector-effect="non-scaling-stroke" d="{path_d(nb_rings)}"/>')

    # 5. Города и сede
    pos = {}
    for c in cities:
        p = tc(P_CAN(c["lon"], c["lat"])) if c["ccaa"] == "Canarias" else tm(P_MAIN(c["lon"], c["lat"]))
        pos[c["slug"]] = [round(p[0], 1), round(p[1], 1)]
    sede = tm(P_MAIN(SEDE[1], SEDE[0]))

    svg = ('<svg xmlns="http://www.w3.org/2000/svg"><!-- Contornos: IGN/CNIG vía geoBoundaries (CC BY 4.0). '
           'Países vecinos: Natural Earth (dominio público). Generado por work/geo/map/build_map.py --><defs>'
           + "".join(paths) + "</defs></svg>")
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(svg, encoding="utf-8")
    meta = {"w": W, "h": H, "inset": [round(ix0, 1), round(iy0, 1), round(iw, 1), round(ih, 1)],
            "sede": [round(sede[0], 1), round(sede[1], 1)], "regions": regions, "cities": pos,
            "_src": "work/geo/map/SOURCES.md"}
    OUT_JSON.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"svg {len(svg) / 1024:.1f} KB, viewBox 0 0 {W} {H}, regiones {len(regions)}, ciudades {len(pos)}, vecinos {len(nb_rings)} anillos")


if __name__ == "__main__":
    main()
