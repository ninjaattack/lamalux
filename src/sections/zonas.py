"""Раздел «zonas»: хаб /zonas/, 19 автономий, 155 городов. Контракт: src/sections/README.md.

Данные: work/geo/city_facts.json и geo.json (INE через Wikidata), карта work/geo/map (IGN/CNIG через geoBoundaries,
CC BY 4.0, и Natural Earth), источники в work/geo/map/SOURCES.md. Общий SVG-спрайт /assets/img/zonas/espana.svg
кэшируется браузером: страницы ссылаются на контуры через <use>, а не вставляют их.
Приём раздела: ночная карта Испании с маршрутом от нашей sede в Валенсии до города и «табличка» города,
как табличка характеристик на машине. Только реальные данные, с подписью источника.
"""
import hashlib
import math

DIRS = ["zonas"]

# ------------------------------------------------------------------ данные
ALL_CITIES = GEO["cities"]
N_CITIES = len(ALL_CITIES)
DENS_RANK = {c["slug"]: k + 1 for k, c in enumerate(sorted(ALL_CITIES, key=lambda c: -c["dens"]))}
BY_NAME = {c["name"]: c for c in ALL_CITIES}
BY_WD = {c["wd"]: c for c in ALL_CITIES}  # в city_facts.json сосед Elche записан как Q10509
TOWNHALL = {"Cataluña": "Ajuntament", "Islas Baleares": "Ajuntament", "Galicia": "Concello"}
REG_WD = {}
for _b in json.loads((ROOT / "work" / "geo" / "ccaa_area.json").read_text(encoding="utf-8"))["results"]["bindings"]:
    _n = _b["cLabel"]["value"]
    REG_WD[REGION_ALIAS.get(_n, _n)] = _b["c"]["value"].rsplit("/", 1)[1]
DMIN, DMAX = min(c["dens"] for c in ALL_CITIES), max(c["dens"] for c in ALL_CITIES)
DMED = sorted(c["dens"] for c in ALL_CITIES)[N_CITIES // 2]
PMAX = max(c["pop"] for c in ALL_CITIES)

MAP = json.loads((ROOT / "work" / "geo" / "map" / "espana_map.json").read_text(encoding="utf-8"))
MW, MH = MAP["w"], MAP["h"]
SPRITE = "/assets/img/zonas/espana.svg?v=" + hashlib.md5((OUT / "assets" / "img" / "zonas" / "espana.svg").read_bytes()).hexdigest()[:8]
# Какие города в индексе: work/geo/index_whitelist.json (правило и источники там же; пересборка
# work/geo/build_index_whitelist.py). Остальные города: noindex,follow, вне sitemap. Хаб и регионы в индексе всегда.
WHITELIST = json.loads((ROOT / "work" / "geo" / "index_whitelist.json").read_text(encoding="utf-8"))
INDEX_SLUGS = {c["slug"] for c in WHITELIST["cities"]}
assert {"valencia", "torrente"} <= INDEX_SLUGS, "Valencia и Torrent (сеть Flander) должны быть в индексе"
# Страницы «ниша × город» раздела sectores: ссылка появляется, только если файл уже собран
SECTOR_CITY = [("hoteles", "Para hoteles en {}", "Lavandería propia en el hotel"),
               ("apartamentos-turisticos", "Para apartamentos turísticos en {}", "Lavandería para tus apartamentos")]
PACK_IMG = {"Lavandería pequeña": "pack_pequena", "Lavandería mediana": "pack_mediana", "Hostel o residencia": "pack_alojamiento", "Hotel o restaurante": "pack_hotel"}
SRC_MAP = ('Mapa: <a href="https://www.geoboundaries.org/" target="_blank" rel="nofollow noopener">IGN/CNIG vía geoBoundaries</a> (CC BY 4.0) '
           'y <a href="https://www.naturalearthdata.com/" target="_blank" rel="nofollow noopener">Natural Earth</a>.')


def ordinal(n):
    return f"{n}.ª"


def dens_txt(d):
    return fmtn(round(d))


OVR = {k: v for k, v in json.loads((ROOT / "work" / "geo" / "overrides.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}


def elev(ct):
    """Высота из Wikidata, кроме сомнительных (work/geo/overrides.json)."""
    o = OVR.get(ct["wd"], {})
    return o["elev"] if "elev" in o else ct["elev"]


def cold(ct, m):
    """Вывод «зимы холодные, ропа сохнет плохо» только по материку: на Канарах высота центра муниципалитета
    не описывает, где живут люди (муниципалитеты от берега до вершин)."""
    return elev(ct) is not None and elev(ct) >= m and ct["ccaa"] != "Canarias"


def junto(sea):
    """«junto al Mediterráneo»: в данных море записано как «el Mediterráneo»."""
    return "junto al " + sea[3:] if sea.startswith("el ") else "junto a " + sea


def near_city(n):
    return BY_NAME.get(n) or BY_WD.get(n)


def local_name(ct):
    return ct["alias"] if ct.get("alias") and ct["alias"].lower() != ct["name"].lower() else None


def wd_link(q, label="Wikidata"):
    return f'<a href="https://www.wikidata.org/wiki/{q}" target="_blank" rel="nofollow noopener">{label}</a>'


INE = '<a href="https://www.ine.es/" target="_blank" rel="nofollow noopener">INE</a>'


# ------------------------------------------------------------------ карта (общий спрайт + наложение подписей в HTML)
def fit(x0, y0, x1, y1, minw=300, pad=0.16, clamp=True):
    """viewBox с пропорциями карты, который вмещает рамку с полями; прижат к краям карты (clamp)."""
    ar = MH / MW
    w = min(MW, max((x1 - x0) * (1 + 2 * pad), (y1 - y0) * (1 + 2 * pad) / ar, minw))
    h = w * ar
    x, y = (x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - h / 2
    if clamp:
        x, y = min(max(x, 0), MW - w), min(max(y, 0), MH - h)
    return (round(x, 1), round(y, 1), round(w, 1), round(h, 1))


def pct(p, vb):
    return f"left:{(p[0] - vb[0]) / vb[2] * 100:.2f}%;top:{(p[1] - vb[1]) / vb[3] * 100:.2f}%"


def inside(p, vb, m=0.02):
    return vb[0] + vb[2] * m < p[0] < vb[0] + vb[2] * (1 - m) and vb[1] + vb[3] * m < p[1] < vb[1] + vb[3] * (1 - m)


def dot_r(pop, vb):
    return round((1.6 + 7.4 * math.sqrt(pop / PMAX)) * vb[2] / MW, 2)


def base_layers(vb, active=None, links=False):
    """Соседи, врезка Канар, 19 автономий (активная последней, чтобы её контур был сверху).
    Зум на врезку Канар: только острова, без материка и Африки (во врезке они стоят не на своих местах)."""
    if active == "Canarias" and vb[2] < MW / 2:
        return f'<use href="{SPRITE}#{MAP["regions"]["Canarias"]["id"]}" class="on"/>'
    out = [f'<use href="{SPRITE}#nb" class="zn-nb"/>']
    ix, iy, iw, ih = MAP["inset"]
    if ix < vb[0] + vb[2] and iy < vb[1] + vb[3]:
        out.append(f'<rect class="zn-inset" x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="8"/>')
    for name, r in sorted(MAP["regions"].items(), key=lambda kv: kv[0] == active):
        u = f'<use href="{SPRITE}#{r["id"]}"{" class=\"on\"" if name == active else ""}/>'
        if links and name in REGIONS and name != active:
            reg = REGIONS[name]
            tip = f'{name}|{fmtn(reg["pop"])} habitantes, {len(reg["cities"])} {"ciudad" if len(reg["cities"]) == 1 else "ciudades"}'
            u = f'<a href="{reg["url"]}" class="zn-rg" data-tip="{esc(tip)}" aria-label="{esc(name)}">{u}</a>'
        out.append(u)
    return "".join(out)


def labels_fit(cands, vb, px=640, limit=12):
    """Подписи без наложений: жадно по населению, ширина в единицах карты при ширине карты ~px."""
    ppu = px / vb[2]
    boxes, keep = [], []
    for (x, y), text, left in cands:
        w, h = (len(text) * 7.4 + 16) / ppu, 18 / ppu
        b = (x - w - 6 / ppu, y - h / 2, x, y + h / 2) if left else (x, y - h / 2, x + w + 6 / ppu, y + h / 2)
        if any(not (b[2] < o[0] or b[0] > o[2] or b[3] < o[1] or b[1] > o[3]) for o in boxes):
            continue
        if not (vb[0] < b[0] and b[2] < vb[0] + vb[2] and vb[1] < b[1] and b[3] < vb[1] + vb[3]):
            continue
        boxes.append(b); keep.append(((x, y), text, left))
        if len(keep) >= limit:
            break
    return keep


def sede_mark(vb, label=True):
    s = MAP["sede"]
    if not inside(s, vb):
        return "", ""
    r = round(vb[2] / MW * 6.5, 2)
    svg = (f'<g class="zn-sede"><circle cx="{s[0]}" cy="{s[1]}" r="{r * 2.2}" class="halo"/>'
           f'<rect x="{s[0] - r}" y="{s[1] - r}" width="{r * 2}" height="{r * 2}" rx="{r * .35}" transform="rotate(45 {s[0]} {s[1]})"/></g>')
    right = (s[0] - vb[0]) / vb[2] > 0.72
    html_ = f'<span class="zn-lbl sede{" l" if right else ""}" style="{pct(s, vb)}">Sede LamaLux</span>' if label else ""
    return svg, html_


def map_box(svg_inner, vb, overlay="", aria="", interactive=False, cls=""):
    role = "" if interactive else f' role="img" aria-label="{esc(aria)}"'
    title = f"<title>{esc(aria)}</title>" if interactive else ""
    return (f'<div class="zn-map{" " + cls if cls else ""}" style="aspect-ratio:{MW}/{MH}">'
            f'<svg class="zn-svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" preserveAspectRatio="xMidYMid meet"{role}>{title}{svg_inner}</svg>'
            f'{overlay}{"<div class=\"zn-tip\" hidden></div>" if interactive else ""}</div>')


def hub_order():
    """Порядок городов на хабе: регионы по населению, внутри по населению. Точки карты идут в том же порядке,
    что ссылки индекса: JS берёт подсказку и переход из ссылки, поэтому точки без дублей данных."""
    return [c for n, r in sorted(REGIONS.items(), key=lambda kv: -kv[1]["pop"]) for c in r["cities"]]


def hub_map():
    vb = (0, 0, MW, MH)
    dots = "".join(f'<circle cx="{MAP["cities"][c["slug"]][0]}" cy="{MAP["cities"][c["slug"]][1]}" r="{dot_r(c["pop"], vb):.1f}"/>' for c in hub_order())
    big = sorted(ALL_CITIES, key=lambda c: -c["pop"])[:9]
    s = MAP["sede"]
    cands = [(MAP["cities"][c["slug"]], c["name"], MAP["cities"][c["slug"]][0] > 760) for c in big if c["slug"] != "valencia"]
    lbl = "".join(f'<span class="zn-lbl{" l" if left else ""}" style="{pct(p, vb)}">{esc(t)}</span>'
                  for p, t, left in labels_fit([((s[0] + 4, s[1]), "Sede LamaLux", False)] + cands, vb, px=700)[1:])
    sm, sl = sede_mark(vb)
    return map_box(base_layers(vb, links=True) + f'<g class="zn-dots hubdots">{dots}</g>' + sm, vb, sl + lbl,
                   "Mapa de España: comunidades autónomas y ciudades de esta guía", interactive=True, cls="hub")


def region_map(name, r):
    pts = [MAP["cities"][c["slug"]] for c in r["cities"]]
    b = MAP["regions"][name]["bbox"]
    if name in ("Ceuta", "Melilla"):
        b = [pts[0][0] - 3, pts[0][1] - 3, pts[0][0] + 3, pts[0][1] + 3]
    x0, y0 = min([b[0]] + [p[0] for p in pts]), min([b[1]] + [p[1] for p in pts])
    x1, y1 = max([b[2]] + [p[0] for p in pts]), max([b[3]] + [p[1] for p in pts])
    vb = fit(x0, y0, x1, y1, minw=300, pad=0.1, clamp=name != "Canarias")
    cx = (x0 + x1) / 2
    dots, cands = "", []
    for c in r["cities"]:
        p = MAP["cities"][c["slug"]]
        dots += (f'<a href="{c["url"]}" tabindex="-1" data-tip="{esc(c["name"])}|{fmtn(c["pop"])} habitantes">'
                 f'<circle cx="{p[0]}" cy="{p[1]}" r="{dot_r(c["pop"], vb) * 1.15:.2f}"/></a>')
        cands.append((p, c["name"], p[0] > cx + vb[2] * 0.12))
    sm, sl = sede_mark(vb)
    s = MAP["sede"]
    pre = [((s[0] + 3, s[1]), "Sede LamaLux", False)] if sl else []
    fitted = labels_fit(pre + cands, vb, px=640, limit=10 + len(pre))[len(pre):]
    mob = {t for _, t, _ in labels_fit(pre + cands, vb, px=330, limit=4 + len(pre))[len(pre):]}  # что влезает на телефоне
    lbl = "".join(f'<span class="zn-lbl{" l" if left else ""}{"" if t in mob else " minor"}" style="{pct(p, vb)}">{esc(t)}</span>'
                  for p, t, left in fitted)
    return map_box(base_layers(vb, active=name, links=True) + f'<g class="zn-dots on">{dots}</g>' + sm, vb, sl + lbl,
                   f"Mapa de {name} con sus ciudades", interactive=True, cls="region")


def city_map(ct, r, rname):
    nm = ct["name"]
    s, c = MAP["sede"], MAP["cities"][ct["slug"]]
    dist = math.hypot(c[0] - s[0], c[1] - s[1])
    vb = fit(min(s[0], c[0]), min(s[1], c[1]), max(s[0], c[0]), max(s[1], c[1]), minw=min(MW, max(380, dist * 2.3)), pad=0.22)
    k = vb[2] / MW
    same = "".join(f'<circle cx="{MAP["cities"][o["slug"]][0]}" cy="{MAP["cities"][o["slug"]][1]}" r="{dot_r(o["pop"], vb):.2f}"/>'
                   for o in r["cities"] if o is not ct)
    route, over = "", ""
    if dist > 4:
        dx, dy = c[0] - s[0], c[1] - s[1]
        nx, ny = (-dy, dx) if dx > 0 else (dy, -dx)
        if ny > 0:
            nx, ny = -nx, -ny
        bend = 0.22 if dist > 30 else 0.4
        q = (s[0] + dx / 2 + nx * bend, s[1] + dy / 2 + ny * bend)
        d = f'M{s[0]} {s[1]}Q{q[0]:.1f} {q[1]:.1f} {c[0]} {c[1]}'
        route = (f'<path class="zn-route-glow" d="{d}" stroke-width="{6 * k:.2f}"/>'
                 f'<path class="zn-route" d="{d}" pathLength="1" stroke-width="{2.2 * k:.2f}"/>')
        if dist > 40:
            mid = (0.25 * s[0] + 0.5 * q[0] + 0.25 * c[0], 0.25 * s[1] + 0.5 * q[1] + 0.25 * c[1])
            over += f'<span class="zn-km" style="{pct(mid, vb)}">{fmtn(ct["d_sede"])} km</span>'
    rr = round(7.5 * k, 2)
    here = (f'<g class="zn-here"><circle class="ring" cx="{c[0]}" cy="{c[1]}" r="{rr * 2.4}"/>'
            f'<circle class="core" cx="{c[0]}" cy="{c[1]}" r="{rr}"/></g>')
    sm, _ = sede_mark(vb, label=False)
    room = (len(nm) * 9 + 40) / 600 * vb[2]  # ширина подписи в единицах карты (карта ~600 px)
    left = c[0] < s[0]
    if left and c[0] - vb[0] < room:
        left = False
    elif not left and vb[0] + vb[2] - c[0] < room and c[0] - vb[0] > room:
        left = True
    if dist > 4:
        over += f'<span class="zn-lbl here{" l" if left else ""}" style="{pct(c, vb)}">{esc(nm)}</span>'
        over += f'<span class="zn-lbl sede{"" if left else " l"}" style="{pct(s, vb)}">Sede LamaLux</span>'
    else:
        over += f'<span class="zn-lbl here" style="{pct(c, vb)}">{esc(nm)}: aquí está nuestra sede</span>'
    q_ = quote(f"{nm}, {ct['prov']}, España")
    gm = (f'<a class="zn-gmap" href="https://www.google.com/maps/search/?api=1&amp;query={q_}" target="_blank" rel="noopener" '
          f'data-embed="https://www.google.com/maps?q={q_}&amp;z=13&amp;output=embed" data-ev="map_city" aria-label="Ver {esc(nm)} en Google Maps">Ver en Google Maps</a>')
    aria = (f"Mapa: ruta en línea recta de {fmtn(ct['d_sede'])} km desde nuestra sede en Valencia hasta {nm}" if dist > 4
            else f"Mapa: nuestra sede está en {nm}")
    return map_box(base_layers(vb, active=rname) + f'<g class="zn-dots mute">{same}</g>' + route + sm + here, vb, over, aria, cls="city"), gm


# ------------------------------------------------------------------ профиль города (что ставить и почему)
def rank_in(ct, group):
    """Позиция по населению среди городов группы; только если город ≥ 50 тыс. (тогда все крупнее точно в данных)."""
    if ct["pop"] < 50000:
        return None
    return sorted(group, key=lambda c: -c["pop"]).index(ct) + 1


def profile(ct):
    """Какой пак первым и почему: только из данных города. Возвращает {pack_name: [score, reason]}."""
    nm, d = ct["name"], ct["dens"]
    sc = {"Lavandería pequeña": [0, ""], "Lavandería mediana": [0, ""], "Hostel o residencia": [0, ""], "Hotel o restaurante": [0, ""]}
    if d >= 8000:
        sc["Lavandería pequeña"] = [5, f"Con {dens_txt(d)} habitantes por km², {nm} es la {ordinal(DENS_RANK[ct['slug']])} ciudad más densa de las {N_CITIES} de esta guía: un local pequeño con secadoras dobles aprovecha cada metro."]
        sc["Lavandería mediana"][0] = 2
    elif d >= 3000:
        sc["Lavandería pequeña"] = [3, f"{dens_txt(d)} habitantes por km² es mucha gente cerca de cada local: un autoservicio pequeño se llena con el barrio."]
        sc["Lavandería mediana"] = [3, f"Con {dens_txt(d)} habitantes por km², un local de 40 a 80 m² con lavadora de 22 kg para edredones cubre a todo el barrio."]
    elif d >= 1000:
        sc["Lavandería mediana"] = [4, f"Con {dens_txt(d)} habitantes por km², {nm} pide un local mediano al que se llega en coche: lavadoras de 13 y 22 kg y secadoras dobles."]
    else:
        sc["Lavandería mediana"] = [4, f"{nm} es extensa ({fmtn(round(ct['area']))} km² y {dens_txt(d)} habitantes por km²): mejor un local mediano con aparcamiento y lavadoras grandes para edredones y ropa de trabajo."]
        sc["Hotel o restaurante"][0] += 1
    if ct["unis"]:
        n = len(ct["unis"])
        names = ", ".join(ct["unis"][:3]) + (" y otras" if n > 3 else "")
        sc["Hostel o residencia"] = [4 + min(n, 4), f"En {nm} {'está' if n == 1 else 'están'} {names}: residencias y pisos de estudiantes lavan cada semana. Columnas lavadora-secadora y reservas por app."]
    if ct["sea"]:
        sc["Hotel o restaurante"][0] += 3
        sc["Hotel o restaurante"][1] = f"{nm} está {junto(ct['sea'])}: si llevas un hotel, apartamentos turísticos o un restaurante, la ropa de cama y la mantelería se lavan mejor en casa."
        if not ct["unis"]:
            sc["Hostel o residencia"] = [3, f"Junto{junto(ct['sea'])[5:]}, para apartamentos turísticos y hostels: columnas lavadora-secadora que ocupan el suelo de una máquina."]
    if ct["pop"] > 500000:
        sc["Hotel o restaurante"][0] += 2
        if not sc["Hotel o restaurante"][1]:
            sc["Hotel o restaurante"][1] = f"Con {fmtn(ct['pop'])} habitantes, {nm} tiene hoteles y restaurantes de todos los tamaños: lavadoras de 22 a 45 kg para lavar en casa."
    if ct["capital"]:
        sc["Hotel o restaurante"][0] += 1
    return sc


def facts_list(ct, r, rname):
    nm, out = ct["name"], []
    rk_r = rank_in(ct, r["cities"])
    prov_group = [c for c in r["cities"] if c["prov"] == ct["prov"]]
    rk_p = rank_in(ct, prov_group)
    if rk_r == 1 and len(r["cities"]) > 1:
        out.append(f"Es la ciudad más poblada de {rname}.")
    elif rk_r and rk_r > 1:
        out.append(f"Es la {ordinal(rk_r)} ciudad más poblada de {rname}" + (f" y la {ordinal(rk_p)} de la provincia de {ct['prov']}." if rk_p and rk_p > 1 and len(prov_group) > 1 else "."))
    if cold(ct, 500):
        out.append(f"Está a {fmtn(round(elev(ct)))} m de altitud: inviernos fríos y ropa que seca mal al aire, así que las secadoras trabajan más.")
    elif ct["sea"]:
        out.append(f"Ciudad costera, {junto(ct['sea'])}: humedad alta, la ropa tarda en secar al aire.")
    if ct["unis"]:
        out.append(f"Universidades: {', '.join(ct['unis'][:4])}{' y otras' if len(ct['unis']) > 4 else ''}.")
    if ct["d_madrid"] > 5:
        out.append(f"A {fmtn(ct['d_madrid'])} km de Madrid en línea recta.")
    return out


# ------------------------------------------------------------------ блоки страницы города
def plate(ct, rname):
    """Табличка города, как табличка характеристик на машине."""
    nm = ct["name"]
    th = TOWNHALL.get(ct["ccaa"], "Ayuntamiento")
    rows = [("Habitantes", f'{fmtn(ct["pop"])}', f'INE, {ct["year"]}'),
            ("Superficie", f'{fmtn(round(ct["area"]))} km²', ""),
            ("Densidad", f'{dens_txt(ct["dens"])} hab./km²', f'{ordinal(DENS_RANK[ct["slug"]])} de {N_CITIES}'),
            ] + ([("Altitud", f'{fmtn(round(elev(ct)))} m', "")] if elev(ct) is not None else [])
    rows.append(("Costa", ct["sea"].replace("el ", "", 1).capitalize() if ct["sea"] else "Interior", ""))
    rows.append(("Universidades", str(len(ct["unis"])) if ct["unis"] else "Ninguna en la ciudad", ""))
    if local_name(ct):
        rows.append(("Nombre local", esc(local_name(ct)), ""))
    rows.append(("Sede LamaLux", "En la propia ciudad" if ct["d_sede"] < 4 else f'{fmtn(ct["d_sede"])} km', "" if ct["d_sede"] < 4 else "en línea recta"))
    web = ct.get("web")
    if web:
        host = re.sub(r"^https?://(www\.)?", "", web).rstrip("/")
        rows.append((th, f'<a href="{esc(web)}" target="_blank" rel="nofollow noopener">{esc(host)}</a>', ""))
    dl = "".join(f'<div><dt>{a}</dt><dd>{b}{f"<small>{c}</small>" if c else ""}</dd></div>' for a, b, c in rows)
    return (f'<div class="zn-plate"><div class="zn-plate-hd"><b>{esc(nm)}</b><span>Provincia de {esc(ct["prov"])}, {esc(rname)}</span></div>'
            f'<dl>{dl}</dl></div>')


def dens_strip(ct):
    """Плотность города на фоне всех 155 (логарифмическая шкала)."""
    W, lo, hi = 600, math.log(DMIN), math.log(DMAX)

    def X(d):
        return round(8 + (math.log(d) - lo) / (hi - lo) * (W - 16), 1)
    ticks = "".join(f"M{X(c['dens'])} 22v22" for c in ALL_CITIES if c is not ct)
    x, xm = X(ct["dens"]), X(DMED)
    lo_c = min(ALL_CITIES, key=lambda c: c["dens"]); hi_c = max(ALL_CITIES, key=lambda c: c["dens"])
    pos = x / W * 100
    return (f'<figure class="zn-card zn-dens"><figcaption><b>Densidad frente a las {N_CITIES} ciudades de la guía</b>'
            f'<span>{esc(ct["name"])} es la {ordinal(DENS_RANK[ct["slug"]])} más densa. Cada raya es una ciudad.</span></figcaption>'
            f'<div class="zn-dens-plot"><span class="zn-dens-me{" r" if pos > 82 else " l" if pos < 18 else ""}" style="left:{pos:.1f}%"><b>{dens_txt(ct["dens"])}</b> hab./km²</span>'
            f'<svg viewBox="0 0 {W} 56" preserveAspectRatio="none" aria-hidden="true"><path class="t" d="{ticks}"/>'
            f'<path class="m" d="M{xm} 16v34"/><path class="me" d="M{x} 6v48"/></svg>'
            f'<span class="zn-dens-med" style="left:{xm / W * 100:.1f}%">mediana {dens_txt(DMED)}</span></div>'
            f'<div class="zn-dens-ax"><span>{esc(lo_c["name"])}, {dens_txt(lo_c["dens"])}</span><span>{esc(hi_c["name"])}, {dens_txt(hi_c["dens"])}</span></div>'
            f'<p class="zn-note">Habitantes por km², escala logarítmica.</p></figure>')


def near_bars(ct):
    rows = [(ct, 0)] + [(o, dkm) for dkm, n in ct["near"] for o in [near_city(n)] if o]
    mx = max(o["pop"] for o, _ in rows)
    lis = ""
    for o, dkm in sorted(rows, key=lambda t: -t[0]["pop"]):
        me = o is ct
        name = f'<span>{esc(o["name"])}</span>' if me else f'<a href="{o["url"]}">{esc(o["name"])}</a>'
        lis += (f'<li{" class=\"me\"" if me else ""}>{name}<small>{"esta ciudad" if me else f"{dkm} km"}</small>'
                f'<span class="zn-bar"><i style="width:{max(1.5, o["pop"] / mx * 100):.1f}%"></i></span><b>{fmtn(o["pop"])}</b></li>')
    return (f'<figure class="zn-card zn-near"><figcaption><b>Habitantes de {esc(ct["name"])} y sus ciudades más cercanas</b>'
            f'<span>Distancia en línea recta.</span></figcaption><ul>{lis}</ul></figure>')


def packs_block(ct, sc):
    nm = ct["name"]
    order = sorted(PACKS, key=lambda p: -sc[p[0]][0])
    name, size, items, img, biz = order[0]
    msg = f"Hola, quiero el precio del pack «{name}» para un local en {nm}: {plan_text(items)}."
    top = (f'<article class="zn-pk-top"><figure><img src="/assets/img/{img}-960.webp" srcset="/assets/img/{img}-960.webp 960w, /assets/img/{img}-1600.webp 1600w" '
           f'sizes="(max-width:900px) 100vw, 620px" width="960" height="540" alt="Máquinas LamaLux del pack {esc(name.lower())}" loading="lazy"></figure>'
           f'<div class="zn-pk-body"><span class="zn-pk-badge">Recomendado para {esc(nm)}</span><h3>{name}</h3><p class="zn-pk-size">{size}</p>'
           + (f'<p class="zn-pk-why">{esc(sc[name][1])}</p>' if sc[name][1] else "")
           + f'<ul class="zn-eq">{plan_list(items).replace("<img ", "<img loading=\"lazy\" ")}</ul>{quiz_btn("Pedir precio de este pack", biz, msg, items, ev="quiz_city_pack")}</div></article>')
    rest = ""
    for name, size, items, img, biz in order[1:]:
        msg = f"Hola, quiero el precio del pack «{name}» para un local en {nm}: {plan_text(items)}."
        why = sc[name][1]
        rest += (f'<article class="zn-pk"><h3>{name}</h3><p class="zn-pk-size">{size}</p>'
                 + (f'<p class="zn-pk-why">{esc(why)}</p>' if why else "")
                 + f'<ul class="zn-eq sm">{plan_list(items).replace("<img ", "<img loading=\"lazy\" ")}</ul>{quiz_btn("Pedir precio", biz, msg, items, ev="quiz_city_pack", cls="btn-line")}</article>')
    return f'<div class="zn-pks">{top}<div class="zn-pk-rest">{rest}</div></div>'


def flander_block(ct=None, region=None):
    """Сеть Flander: в Валенсии и Торренте настоящие точки и отзывы, в остальных плашка и ссылка."""
    if ct is not None:
        here = [p for p in POINTS if p["city"] in (ct["name"], local_name(ct))]
    else:
        here = list(POINTS) if region == "Comunidad Valenciana" else []
    if here and (ct is None or len(here) > 1):
        return f'<section class="zn-sec zn-net">{points_map_html()}{flander_gallery()}{reviews_html(limit=6)}</section>'
    if here:
        p = here[0]
        card = (f'<article class="zn-point"><div><b>Lavandería Flander</b><span>{esc(p["address"])}, {esc(p["city"])}</span></div>'
                f'<div class="zn-point-r"><b>{str(p["rating"]).replace(".", ",")}</b>{stars_svg(p["rating"])}<span>{p["reviews"]} reseñas en Google</span></div>'
                f'<span class="zn-point-o">Abre a las {esc(p["opens"].lstrip("0"))}, según Google Maps</span>'
                f'<a class="link" href="{esc(p["maps_url"])}" target="_blank" rel="noopener">Ver en Google Maps</a></article>')
        return (f'<section class="zn-sec zn-net"><div class="zn-head"><h2 class="h h2">Una de nuestras lavanderías está en {esc(local_name(ct) or ct["name"])}.</h2>'
                f'<p class="lead">Es una de las {NET_TXT["points"]} lavanderías Flander, la empresa que está detrás de LamaLux.</p></div>'
                f'{card}{flander_gallery()}{reviews_html(limit=3)}</section>')
    # фасад настоящей точки (фото владельца в Google Maps); интерьеры не берём: там машины другой марки
    return (f'<section class="zn-band"><figure>{flander_img("fachada-amado-granell", "(max-width:640px) 100vw, (max-width:980px) 90vw, 560px")}'
            f'<figcaption>Lavandería Flander en Valencia, Av. d\'Amado Granell Mesado, 7</figcaption></figure>'
            f'<div class="zn-band-txt"><h2 class="h h3">Detrás de LamaLux hay {NET_TXT["points"]} lavanderías abiertas.</h2>'
            f'<p>Lavanderías Industriales Flander S.L. lleva {NET_TXT["points"]} lavanderías autoservicio en Valencia. '
            f'Te ayudamos a elegir el equipo como lo haríamos para una de las nuestras.</p>{net_badge()}'
            f'<a class="link" href="/#red-flander">Ver las {NET_TXT["points"]} lavanderías</a></div></section>')


def region_icon(name):
    """Силуэт автономии из общего спрайта (для списка городов на хабе)."""
    r = MAP["regions"][name]
    x0, y0, x1, y1 = r["bbox"]
    p = max(x1 - x0, y1 - y0) * 0.06
    return (f'<svg class="zn-ic" viewBox="{x0 - p:.1f} {y0 - p:.1f} {x1 - x0 + 2 * p:.1f} {y1 - y0 + 2 * p:.1f}" aria-hidden="true">'
            f'<use href="{SPRITE}#{r["id"]}"/></svg>')


def pack_thumbs(items):
    """Настоящие фото машин пака, маленькие: «столько-то × модель»."""
    out = ""
    for n, mid in items:
        c, m = MODEL[mid]
        out += f'<span><img src="{xs(c)}" alt="{SHORT[c["id"]]} {m["load"]}" loading="lazy" width="40" height="64"><b>{n} ×</b> {mid}</span>'
    return f'<span class="zn-thumbs">{out}</span>'


def sector_links(ct):
    """Блок-ссылки на /sectores/{nicho}/{ciudad}/, только на существующие страницы."""
    cards = "".join(f'<a class="zn-sx" href="/sectores/{n}/{ct["slug"]}/"><b>{t.format(esc(ct["name"]))}</b><span>{s}</span></a>'
                    for n, t, s in SECTOR_CITY if (OUT / "sectores" / n / ct["slug"] / "index.html").exists())
    return f'<div class="zn-sxs">{cards}</div>' if cards else ""


def steps_block(ct, items=None):
    nm = ct["name"]
    th = TOWNHALL.get(ct["ccaa"], "Ayuntamiento")
    web = ct.get("web")
    web_a = (f' <a class="link" href="{esc(web)}" target="_blank" rel="nofollow noopener">Web del {th}</a>' if web else "")
    steps = [("Local", "Busca el local y mira tomas de agua, luz y gas, y por dónde sacar el aire de las secadoras."),
             ("Trámite", f"Consulta en el {th} de {esc(nm)} qué trámite pide tu actividad: licencia o declaración responsable.{web_a}"),
             ("Equipo y precio", "Nos mandas metros y fotos del local y te proponemos máquinas y precio." + (pack_thumbs(items) if items else "")),
             ("Entrega y apertura", "Si está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses. Te acompañamos en la instalación y la puesta en marcha.")]
    ol = "".join(f"<li><b>{a}</b><p>{b}</p></li>" for a, b in steps)
    svc = ["Garantía de 3 años", "Soporte técnico 24/7", "Repuestos esenciales en stock", "48 horas de prueba de carga por máquina"]
    return (f'<section class="zn-sec"><div class="zn-head"><h2 class="h h2">Abrir una lavandería en {esc(nm)}, paso a paso.</h2></div>'
            f'<ol class="zn-steps">{ol}</ol><ul class="zn-svc">{"".join(f"<li>{x}</li>" for x in svc)}</ul></section>')


def city_faq(ct, rname, best):
    nm = ct["name"]
    th = TOWNHALL.get(ct["ccaa"], "Ayuntamiento")
    faq = [(f"¿Qué equipo me recomendáis para una lavandería en {nm}?", f"Por los datos de {nm} empezaríamos por el pack «{best}». Te lo ajustamos a los metros y las tomas de tu local y te enviamos el precio por WhatsApp."),
           (f"¿Qué licencia necesito para abrir una lavandería en {nm}?", f"La actividad se tramita en el {th} de {nm}, con licencia o declaración responsable según el caso. La instalación de gas la hace un instalador autorizado.")]
    if ct["unis"]:
        faq.append((f"¿Tiene sentido una lavandería para estudiantes en {nm}?", f"Las residencias y pisos de estudiantes son clientes habituales del autoservicio. En {nm} está {ct['unis'][0]}: busca local cerca del campus o de las residencias."))
    if ct["sea"]:
        faq.append((f"¿Qué máquinas convienen para apartamentos turísticos en {nm}?", "Columnas lavadora-secadora LX13-WD o LX16-WD: dos máquinas en el suelo de una, con pago por QR o tarjeta para tus huéspedes."))
    if ct["dens"] >= 8000:
        faq.append((f"¿Cabe una lavandería en un local pequeño de {nm}?", "Sí. Nuestro pack para locales de hasta 40 m² lleva 3 lavadoras de 13 kg y 2 secadoras dobles de 2 × 13 kg."))
    if cold(ct, 600):
        faq.append((f"¿Cuántas secadoras necesito en {nm}?", f"A {fmtn(round(elev(ct)))} m de altitud la ropa seca peor al aire en invierno: cuenta con una secadora doble por cada dos lavadoras, o algo más."))
    faq.append((f"¿Cuánto tarda la maquinaria en llegar a {nm}?", "Si está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses. El plazo hasta tu local te lo confirmamos con el presupuesto."))
    return faq


def faq_block(faq, src):
    return (f'<section class="zn-sec zn-faq"><div class="zn-head"><h2 class="h h2">Preguntas</h2></div>'
            f'<div class="faq">{faq_html(faq)}</div><p class="zn-src">{src}</p></section>')


def end_cta(where, msg_quiz, msg_wa, ev):
    return (f'<section class="zn-end"><h2 class="h h2">¿Tienes local en {esc(where)}?</h2>'
            f'<p>Cuéntanos metros y tipo de negocio. Te respondemos con el equipo y el precio.</p>'
            f'<div class="zn-acts">{quiz_btn("Pedir precio", "", msg_quiz, lg=True, ev=ev)}{line_wa(msg_wa, "Escribir por WhatsApp", ev="wa_" + ev, lg=True)}</div></section>')


# ------------------------------------------------------------------ страницы
def build_city(ct, r, rname):
    nm = ct["name"]
    cr = [("Inicio", "/"), ("Zonas", "/zonas/"), (rname, r["url"]), (nm, ct["url"])]
    sc = profile(ct)
    best = max(PACKS, key=lambda p: sc[p[0]][0])[0]
    facts = facts_list(ct, r, rname)
    faq = city_faq(ct, rname, best)
    lead = (f"Lavadoras industriales de 13 a 45 kg, secadoras y columnas para tu lavandería en {nm}. "
            f"Por los datos de la ciudad, empezaríamos por el pack «{best}».")
    legend = ("Nuestra sede está en la propia Valencia, en la Avenida Burjassot." if ct["d_sede"] < 4
              else f"De nuestra sede en Valencia a {nm}: {fmtn(ct['d_sede'])} km en línea recta.")
    cmap, gm = city_map(ct, r, rname)
    hero = (f'<section class="zn-hero city"><div class="zn-hero-txt"><h1 class="h h1{" long" if len(nm) > 13 else ""}">Maquinaria de lavandería en {esc(nm)}</h1>'
            f'<p class="zn-lead">{esc(lead)}</p><div class="zn-acts">'
            f'{quiz_btn("Pedir precio para " + nm, "", f"Local en {nm}.", lg=True, ev="quiz_city", cls="btn-white")}'
            f'{line_wa(f"Hola, quiero precio de maquinaria para un local en {nm}.", "WhatsApp", ev="wa_city", lg=True)}</div>'
            f'{net_badge(dark=True)}</div>'
            f'<div class="zn-hero-map">{cmap}<div class="zn-mapfoot"><p class="zn-legend">{esc(legend)}</p><div class="zn-gm">{gm}<span class="zn-cookie">Al abrir el mapa, Google puede instalar cookies.</span></div></div></div></section>')
    data = (f'<section class="zn-sec"><div class="zn-head"><h2 class="h h2">Cómo es {esc(nm)} para una lavandería.</h2>'
            f'<p class="lead">Datos públicos de la ciudad y lo que significan para tu local.</p></div>'
            f'<div class="zn-data">{plate(ct, rname)}<div class="zn-viz">{dens_strip(ct)}{near_bars(ct)}</div></div>'
            + (f'<ul class="zn-facts">{"".join(f"<li>{esc(x)}</li>" for x in facts)}</ul>' if facts else "")
            + f'<p class="zn-src">Fuentes: población {INE} ({ct["year"]}) vía {wd_link(ct["wd"])}; superficie, altitud, costa y universidades: {wd_link(ct["wd"])}. '
            f'Distancias en línea recta. {SRC_MAP}</p></section>')
    packs = (f'<section class="zn-sec"><div class="zn-head"><h2 class="h h2">Por dónde empezar en {esc(nm)}.</h2>'
             f'<p class="lead">Los cuatro packs, en orden según los datos de {esc(nm)}. Fotos reales de las máquinas.</p></div>{packs_block(ct, sc)}{sector_links(ct)}</section>')
    near_links = "".join(f'<a href="{o["url"]}">{esc(o["name"])}</a>' for dkm, n in ct["near"] for o in [near_city(n)] if o)
    guides = [s for s in (["lavanderia-para-residencias-de-estudiantes"] if ct["unis"] else []) + (["lavanderia-para-hostels-y-apartamentos-turisticos"] if ct["sea"] else [])
              + ["como-montar-una-lavanderia-autoservicio", "licencias-para-abrir-una-lavanderia-autoservicio", "cuantas-lavadoras-y-secadoras-necesita-una-lavanderia"] if s in GUIDES][:4]
    more = (f'<section class="zn-sec zn-more"><div><h2 class="h h3">Cerca de {esc(nm)}</h2><div class="chips-list">{near_links}'
            f'<a href="{r["url"]}">Todo {esc(rname)}</a></div></div>'
            f'<div><h2 class="h h3">Guías útiles</h2><div class="cards">{"".join(guide_card(GUIDES[s]) for s in guides)}</div></div></section>')
    body = main_wrap(crumbs_html(cr) + hero + data + packs + flander_block(ct) + steps_block(ct, dict((p[0], p[2]) for p in PACKS)[best]) + faq_block(faq, f"Datos: {INE} ({ct['year']}) y Wikidata. Distancias en línea recta.")
                     + more + end_cta(nm, f"Local en {nm}.", f"Hola, quiero precio de maquinaria para un local en {nm}.", "quiz_city_end"))
    alias = f" ({local_name(ct)})" if local_name(ct) else ""
    write_page(ct["url"], f"Lavadoras industriales en {nm} | LamaLux",
               f"Maquinaria de lavandería en {nm}{alias}: recomendamos el pack «{best}». {fmtn(ct['pop'])} habitantes, {dens_txt(ct['dens'])} por km². Precio por WhatsApp."[:158],
               body, [crumbs_ld(cr), faq_ld(faq)], index=bool(CONFIG.get("INDEX_ALL")) or ct["slug"] in CONFIG.get("ZONAS_INDEX_CITIES", INDEX_SLUGS), data_extra={"city": nm}, priority="0.5",
               og=f"/assets/img/{PACK_IMG[best]}-1600.webp")


def city_table(cs):
    mx = max(c["pop"] for c in cs)
    rows = ""
    for c in cs:
        alt = f'{fmtn(round(elev(c)))} m' if elev(c) is not None else "Sin dato"
        rows += (f'<tr data-pop="{c["pop"]}" data-dens="{round(c["dens"])}" data-elev="{round(elev(c)) if elev(c) is not None else -1}" data-unis="{len(c["unis"])}" data-sea="{1 if c["sea"] else 0}" data-name="{esc(slug(c["name"]))}">'
                 f'<th scope="row"><a href="{c["url"]}">{esc(c["name"])}</a><small>{esc(c["prov"])}</small></th>'
                 f'<td class="pop"><span class="zn-bar"><i style="width:{max(2, c["pop"] / mx * 100):.1f}%"></i></span>{fmtn(c["pop"])}</td>'
                 f'<td>{dens_txt(c["dens"])}</td><td>{alt}</td><td>{"Sí" if c["sea"] else "No"}</td><td>{len(c["unis"]) or "No"}</td></tr>')
    th = "".join(f'<th scope="col"{" class=\"pop\"" if k == "pop" else ""}><button type="button" data-sort="{k}"{" aria-sort=\"descending\"" if k == "pop" else ""}>{t}</button></th>'
                 for k, t in (("pop", "Habitantes"), ("dens", "Hab./km²"), ("elev", "Altitud"), ("sea", "Costa"), ("unis", "Universidades")))
    return (f'<div class="zn-table-w"><table class="zn-table"><thead><tr><th scope="col"><button type="button" data-sort="name">Ciudad</button></th>{th}</tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def build_region(name, r):
    cs = r["cities"]
    provs = sorted({c["prov"] for c in cs})
    cr = [("Inicio", "/"), ("Zonas", "/zonas/"), (name, r["url"])]
    dens_r = r["pop"] / r["area"] if r.get("area") else None
    coast = [c for c in cs if c["sea"]]
    unis = sorted({u for c in cs for u in c["unis"]})
    densest = max(cs, key=lambda c: c["dens"])
    high = max(cs, key=lambda c: elev(c) or 0)
    lines = [f"Las ciudades más pobladas son {', '.join(c['name'] for c in cs[:3])}." if len(cs) >= 3 else f"La ciudad principal es {cs[0]['name']}.",
             f"La más densa es {densest['name']}, con {dens_txt(densest['dens'])} habitantes por km²." if len(cs) > 1 else ""]
    if coast:
        lines.append(f"{len(coast)} de sus {len(cs)} ciudades están en la costa: pisos turísticos, hoteles y humedad que hace necesarias las secadoras." if len(cs) > 1
                     else f"{cs[0]['name']} está en la costa: pisos turísticos, hoteles y humedad que hace necesarias las secadoras.")
    if cold(high, 500):
        lines.append(f"{high['name']} está a {fmtn(round(elev(high)))} m de altitud, con inviernos en los que la ropa seca mal al aire.")
    if unis:
        lines.append(f"Tiene {len(unis)} {'universidad presencial' if len(unis) == 1 else 'universidades presenciales'} en estas ciudades, con residencias y pisos de estudiantes.")
    isl = name in ISLANDS
    faq = [(f"¿Enviáis máquinas a {name}?", f"Escríbenos con la dirección del local y te confirmamos plazo y coste de envío{' a ' + name if isl else ''} junto con el presupuesto."),
           (f"¿Qué licencia necesito para una lavandería en {name}?", "La actividad se tramita en el ayuntamiento del municipio, con licencia o declaración responsable según el caso. Las instalaciones de gas las hace un instalador autorizado."),
           ("¿Cuánto tarda la maquinaria?", "Si está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses. El plazo hasta tu local te lo confirmamos con el presupuesto.")]
    near = min(cs, key=lambda c: c["d_sede"])
    legend = ("Nuestra sede está en Valencia, Avenida Burjassot." if name == "Comunidad Valenciana"
              else f"Nuestra sede está en Valencia, a {fmtn(near['d_sede'])} km de {near['name']} en línea recta." if len(cs) == 1
              else f"Nuestra sede está en Valencia. La ciudad más cercana de {name} en esta guía, {near['name']}, está a {fmtn(near['d_sede'])} km en línea recta.")
    lead = (f"Lavadoras industriales de 13 a 45 kg, secadoras y columnas para lavanderías autoservicio, hostels, residencias y hoteles de {name}. "
            f"Elige tu ciudad en el mapa o pide precio para tu local.")
    hero = (f'<section class="zn-hero region"><div class="zn-hero-txt"><h1 class="h h1{" long" if len(name) > 13 else ""}">Maquinaria para lavanderías en {esc(name)}</h1>'
            f'<p class="zn-lead">{esc(lead)}</p><div class="zn-acts">{quiz_btn("Pedir precio", "", f"Local en {name}.", lg=True, ev="quiz_region", cls="btn-white")}'
            f'{line_wa(f"Hola, quiero precio de maquinaria para un local en {name}.", "WhatsApp", ev="wa_region", lg=True)}</div>{net_badge(dark=True)}</div>'
            f'<div class="zn-hero-map">{region_map(name, r)}<p class="zn-legend">{esc(legend)}</p></div></section>')
    rows = [("Habitantes", fmtn(r["pop"]), f"INE, {r['year']}")]
    if r.get("area"):
        rows.append(("Superficie", f"{fmtn(round(r['area']))} km²", ""))
    if dens_r:
        rows.append(("Densidad", f"{fmtn(round(dens_r))} hab./km²", ""))
    rows += [("Provincias" if len(provs) > 1 else "Provincia", esc(", ".join(provs)), ""),
             ("Ciudades en esta guía", str(len(cs)), "de 50.000 habitantes o más" if min(c["pop"] for c in cs) >= 50000 else ""),
             ("En la costa", f"{len(coast)} de {len(cs)}" if len(cs) > 1 else ("Sí" if coast else "No"), ""),
             ("Universidades", str(len(unis)) if unis else "Ninguna en estas ciudades", "")]
    dl = "".join(f'<div><dt>{a}</dt><dd>{b}{f"<small>{c}</small>" if c else ""}</dd></div>' for a, b, c in rows)
    plate_ = f'<div class="zn-plate"><div class="zn-plate-hd"><b>{esc(name)}</b><span>Comunidad autónoma</span></div><dl>{dl}</dl></div>'
    wdq = REG_WD.get(name)
    data = (f'<section class="zn-sec"><div class="zn-head"><h2 class="h h2">{esc(name)} en datos.</h2></div>'
            f'<div class="zn-data reg">{plate_}<ul class="zn-facts">' + "".join(f"<li>{esc(x)}</li>" for x in lines if x) + "</ul></div>"
            f'<p class="zn-src">Fuentes: población {INE} ({r["year"]}) vía Wikidata; superficie: {wd_link(wdq) if wdq else "Wikidata"}. {SRC_MAP}</p></section>')
    table = (f'<section class="zn-sec"><div class="zn-head"><h2 class="h h2">{"La ciudad" if len(cs) == 1 else f"Las {len(cs)} ciudades"} de {esc(name)} en esta guía.</h2>'
             f'<p class="lead">{"Toca una columna para ordenar. " if len(cs) > 2 else ""}Cada ciudad tiene su página con datos y el pack que recomendamos.</p></div>{city_table(cs)}'
             f'<p class="zn-src">Datos: {INE} y Wikidata, último dato disponible.</p></section>')
    others = "".join(f'<a href="{o["url"]}">{esc(n)}</a>' for n, o in sorted(REGIONS.items(), key=lambda kv: -kv[1]["pop"]) if n != name)
    more = f'<section class="zn-sec zn-more one"><div><h2 class="h h3">Otras comunidades</h2><div class="chips-list">{others}</div></div></section>'
    body = main_wrap(crumbs_html(cr) + hero + data + table + flander_block(region=name) + faq_block(faq, f"Datos: {INE} y Wikidata. Distancias en línea recta.")
                     + more + end_cta(name, f"Local en {name}.", f"Hola, quiero precio de maquinaria para un local en {name}.", "quiz_region_end"))
    write_page(r["url"], f"Maquinaria de lavandería en {name} | LamaLux",
               f"Lavadoras y secadoras industriales para lavanderías en {name}: {', '.join(c['name'] for c in cs[:3])} y más. Precio y plazo hasta tu local.",
               body, [crumbs_ld(cr), faq_ld(faq)], priority="0.6",
               index=bool(CONFIG.get("INDEX_ALL")) or r["url"].strip("/").split("/")[-1] in CONFIG.get("ZONAS_INDEX_REGIONS", {r["url"].strip("/").split("/")[-1]}))


def build_hub():
    regs = sorted(REGIONS.items(), key=lambda kv: -kv[1]["pop"])
    mx = regs[0][1]["pop"]
    rank = "".join(f'<li><a href="{r["url"]}"><b>{esc(n)}</b><span class="zn-bar"><i style="width:{r["pop"] / mx * 100:.1f}%"></i></span>'
                   f'<span class="n">{fmtn(r["pop"])}</span><small>{len(r["cities"])} {"ciudad" if len(r["cities"]) == 1 else "ciudades"}</small></a></li>' for n, r in regs)
    idx = ""
    for n, r in regs:
        links = "".join(f'<a href="{c["url"]}" data-p="{c["pop"]}"{f' data-a="{esc(local_name(c))}"' if local_name(c) else ""}>{esc(c["name"])}</a>' for c in r["cities"])
        idx += (f'<details class="zn-idx-g" open><summary><h3>{region_icon(n)}{esc(n)}</h3><span>{len(r["cities"])}</span></summary>'
                f'<div class="zn-idx-l">{links}<a class="zn-idx-r" href="{r["url"]}">Todo {esc(n)}</a></div></details>')
    cr = [("Inicio", "/"), ("Zonas", "/zonas/")]
    hero = (f'<section class="zn-hero hub"><div class="zn-hero-txt"><h1 class="h h1">Zonas de España</h1>'
            f'<p class="zn-lead">Elige tu comunidad en el mapa o busca tu ciudad. Para cualquier local te proponemos el equipo y te confirmamos el plazo de entrega hasta allí.</p>'
            f'<form class="zn-find" role="search" action="#ciudades"><label for="znq">Busca tu ciudad</label>'
            f'<div class="zn-find-in"><input id="znq" type="search" autocomplete="off" placeholder="Por ejemplo, Málaga" aria-controls="znres" aria-autocomplete="list">'
            f'<ul id="znres" class="zn-res" role="listbox" hidden></ul></div></form>{net_badge(dark=True)}</div>'
            f'<div class="zn-hero-map">{hub_map()}<p class="zn-legend">Cada punto es una ciudad de la guía; el tamaño, su población.</p></div></section>')
    rank_s = (f'<section class="zn-sec"><div class="zn-head"><h2 class="h h2">Las {len(regs)} comunidades, por habitantes.</h2></div>'
              f'<ol class="zn-rank">{rank}</ol><p class="zn-src">Población: {INE} vía Wikidata, último dato disponible. {SRC_MAP}</p></section>')
    idx_s = (f'<section class="zn-sec" id="ciudades"><div class="zn-head"><h2 class="h h2">Las {N_CITIES} ciudades de la guía.</h2>'
             f'<p class="lead">Capitales de provincia y ciudades grandes de cada comunidad. Cada una con sus datos y el pack que recomendamos.</p></div>'
             f'<div class="zn-idx">{idx}</div><p class="zn-idx-none" hidden>Esa ciudad aún no está en la guía. Pide precio igualmente: te confirmamos el plazo de entrega hasta tu local.</p></section>')
    body = main_wrap(crumbs_html(cr) + hero + rank_s + idx_s + flander_block()
                     + end_cta("España", "Local en España.", "Hola, quiero precio de maquinaria para mi lavandería.", "quiz_hub_end").replace("¿Tienes local en España?", "¿Tienes local?"))
    write_page("/zonas/", "Maquinaria de lavandería en toda España | LamaLux",
               "Lavadoras y secadoras industriales LamaLux para lavanderías en todas las comunidades autónomas y ciudades principales de España.",
               body, [crumbs_ld(cr)], priority="0.7")


def build():
    for name, r in sorted(REGIONS.items(), key=lambda kv: -kv[1]["pop"]):
        build_region(name, r)
        for ct in r["cities"]:
            build_city(ct, r, name)
    build_hub()


def llms():
    out = ["## Zonas", f"- [Zonas de España]({CONFIG['SITE_URL']}/zonas/): mapa, {len(REGIONS)} comunidades y {N_CITIES} ciudades con datos INE y el pack recomendado"]
    out += [f"- [{n}]({CONFIG['SITE_URL']}{r['url']}): {len(r['cities'])} {'ciudad' if len(r['cities']) == 1 else 'ciudades'}, {fmtn(r['pop'])} habitantes"
            for n, r in sorted(REGIONS.items(), key=lambda kv: -kv[1]["pop"])]
    return out + [""]
