"""Раздел «maquinas»: хаб /maquinas/, 4 семейства и 21 модель. Премиальные продуктовые страницы.

Контракт: src/sections/README.md. Все имена ядра (write_page, esc, CATS, S, ...) доступны как глобальные.
Цифры только из specs.py (S.SRC, S.rows) и CATS. Тексты преимуществ из build_catalog (BC.L["es"]["benefits"]).
Фото: только настоящие рендеры производителя с LamaLux (tools/maquinas_media.py -> site/assets/img/maquinas/).
Подпись «a escala»: машина в настоящем масштабе рядом с человеком 1,75 м и дверью 2,03 м (допущение подписано на странице).
"""
DIRS = ["maquinas"]

import build_catalog as BC  # noqa: E402

IMG = "/assets/img/maquinas/"
IMG_DIR = OUT / "assets" / "img" / "maquinas"
BEN = BC.L["es"]["benefits"]
BENT = {cid: dict(v) for cid, v in BEN.items()}

KIND = {"w": "Lavadora industrial", "ds": "Secadora industrial", "dd": "Secadora doble", "wd": "Columna lavadora y secadora"}
PERSON_MM, DOOR_W, DOOR_H = 1750, 825, 2030

GAL = {  # галерея модели: (файл, подпись, alt)
    "w": [("w-front", "Frente", "Lavadora industrial LamaLux, vista frontal"), ("w-side", "Lateral", "Lavadora industrial LamaLux, vista lateral"),
          ("w-puerta", "Puerta", "Puerta y tambor de la lavadora LamaLux"), ("w-panel", "Panel", "Pantalla, monedero y pulsador de la lavadora LamaLux"),
          ("w-tirador", "Tirador", "Tirador de la puerta con la placa LamaLux")],
    "ds": [("ds-front", "Frente", "Secadora industrial LamaLux, vista frontal"), ("ds-side", "Lateral", "Secadora industrial LamaLux, vista lateral"),
           ("ds-tambor", "Tambor", "Tambor perforado de la secadora LamaLux"), ("ds-puerta", "Puerta", "Puerta y tambor de la secadora LamaLux"),
           ("ds-panel", "Panel", "Monedero y pulsador de la secadora LamaLux")],
    "dd": [("dd-front", "Frente", "Secadora doble LamaLux, vista frontal"), ("dd-side", "Lateral", "Secadora doble LamaLux, vista lateral"),
           ("dd-centro", "Pago doble", "Panel central de la secadora doble: un monedero por tambor"), ("dd-tambor", "Tambor", "Tambor superior de la secadora doble LamaLux")],
    "wd": [("wd-front", "Frente", "Columna lavadora y secadora LamaLux, vista frontal"), ("wd-side", "Lateral", "Columna lavadora y secadora LamaLux, vista lateral"),
           ("wd-centro", "Panel central", "Panel central de la columna: pago de la lavadora y de la secadora"), ("wd-lavadora", "Lavadora", "Puerta de la lavadora de la columna LamaLux")],
}
FEAT = {  # детали крупно + преимущества из каталога (заголовки как в BC)
    "w": [("w-puerta", "Puerta y tambor", ["Centrifugado hasta 1000 rpm", "Desinfección UV"]),
          ("w-panel", "Pantalla y pago", ["Pantalla táctil en 16 idiomas", "Monedero programable"]),
          ("w-tirador", "Acabado", ["Acero inoxidable", "Rodamientos protegidos"]),
          ("w-side", "Soft mount", ["Instalación sencilla", "Desagüe de 3 pulgadas"])],
    "ds": [("ds-tambor", "Tambor", ["Giro inverso automático", "Filtro de pelusa"]),
           ("ds-puerta", "Puerta", ["Carga cómoda", "Seguridad"]),
           ("ds-lado", "Calefacción", ["Gas, electricidad o vapor", "Componentes de gas de EE. UU."]),
           ("ds-panel", "Pago", ["Pago flexible"])],
    "dd": [("dd-centro", "Dos tambores, dos pagos", ["Dos secadoras en el suelo de una", "Pago flexible"]),
           ("dd-tambor", "Tambor", ["Giro inverso automático", "Carga cómoda"]),
           ("dd-lado", "Calefacción", ["Gas, electricidad o vapor", "Componentes de gas de EE. UU.", "Seguridad"])],
    "wd": [("wd-centro", "Dos máquinas, dos pagos", ["Dos máquinas en el suelo de una", "Pago flexible"]),
           ("wd-lavadora", "Lavadora", ["Centrifugado hasta 1000 rpm", "Desinfección UV", "Pantalla en 16 idiomas"]),
           ("wd-lado", "Secadora", ["Secadora con giro inverso", "Construcción moldeada"])],
}
ALT_EXTRA = {"ds-lado": "Lateral y parte trasera de la secadora LamaLux", "dd-lado": "Tambor superior de la secadora doble, en tres cuartos",
             "wd-lado": "Secadora de arriba y panel central de la columna, en tres cuartos"}
SCREENS = [("ui-programas", "Elige el programa", "Programas que creas, editas y guardas."),
           ("ui-control", "Cada paso del ciclo", "Agua, jabones, calefacción y centrifugado en la misma pantalla."),
           ("ui-pago", "Paga como quieras", "Monedas, fichas, QR, tarjeta o app.")]
PAY = {"w": ["Monedas o fichas, hasta 12 tipos", "QR", "Tarjeta", "App"], "wd": ["Monedas o fichas, hasta 12 tipos", "QR", "Tarjeta", "App"],
       "ds": ["Monedas", "Fichas", "QR", "Tarjeta", "Pago a distancia"], "dd": ["Monedas", "Fichas", "QR", "Tarjeta", "Pago a distancia"]}
TRUST = [("3 años", "de garantía", "Dos completos y el tercero en piezas. Servicio técnico también después."),
         ("48 horas", "de prueba de carga", "Cada máquina, después del montaje."),
         ("35.000", "ciclos de vida útil", "Es la vida útil de diseño de las máquinas."),
         ("24/7", "soporte técnico", "Y repuestos esenciales siempre en stock."),
         ("24 horas", "envío desde almacén", "Tras recibir el pago. Bajo pedido, de 3 a 4 meses.")]
STEPS = [("Nos cuentas tu local", "Metros, tomas de agua, luz y gas, y tipo de cliente."),
         ("Te proponemos el equipo", "Máquinas y presupuesto por WhatsApp o email."),
         ("Pago y envío", "Desde almacén sale en 24 horas. Bajo pedido, de 3 a 4 meses."),
         ("Instalación y apertura", "Te acompañamos en la instalación y la puesta en marcha.")]
PAY_TXT = {"w": "Monedas o fichas (el monedero admite hasta 12 tipos), QR, tarjeta y app.", "ds": "Monedas, fichas, QR, tarjeta o pago a distancia."}
PAY_TXT.update(wd=PAY_TXT["w"], dd=PAY_TXT["ds"])
FAM_KW = {"w": "lavadora", "ds": "secadora", "dd": "secadoras dobles", "wd": "columna"}
EXTRA_GUIDES = ["garantia-y-servicio-tecnico-lamalux", "plazos-de-entrega-de-maquinaria-de-lavanderia", "sistemas-de-pago-lavanderia-autoservicio"]

ICO = {  # мини-иконки подключений (stroke = currentColor)
    "agua": '<path d="M12 3.5c3.2 4 5.5 7.1 5.5 10a5.5 5.5 0 0 1-11 0c0-2.9 2.3-6 5.5-10z"/>',
    "desague": '<path d="M5 4v6a4 4 0 0 0 4 4h10M15 10l4 4-4 4"/>',
    "luz": '<path d="M13 3 5.5 13.5H12L11 21l7.5-10.5H12z"/>',
    "gas": '<path d="M12 21a6 6 0 0 0 6-6c0-3.5-2.5-5.5-3.5-9-1.6 1.8-2.2 3.4-2.2 5-1.4-.6-2.3-2-2.5-3.4C8 9.3 6 12 6 15a6 6 0 0 0 6 6z"/>',
    "aire": '<path d="M3 8h11a3 3 0 1 0-3-3M3 12h16a3 3 0 1 1-3 3M3 16h8"/>',
    "motor": '<circle cx="12" cy="12" r="7.5"/><circle cx="12" cy="12" r="2.5"/><path d="M12 4.5v5M12 14.5v5M4.5 12h5M14.5 12h5"/>',
    "base": '<path d="M3 19h18M6 19v-3h12v3M8 16V6h8v10"/>',
    "caja": '<path d="M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5zM3.5 7.5 12 12l8.5-4.5M12 12v9"/>',
    "altura": '<path d="M12 3v18M8 7l4-4 4 4M8 17l4 4 4-4"/>',
    "escudo": '<path d="M12 3 5 6v5.5c0 4.3 3 8 7 9.5 4-1.5 7-5.2 7-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    "reloj": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
}
PERSON_SVG = ('<svg class="mq-person-svg" viewBox="0 0 50 175" preserveAspectRatio="none" aria-hidden="true"><circle cx="25" cy="10.5" r="9.5"/>'
              '<path d="M21 22h8l1 3.5c5 1 9.5 2.5 12 6 2 2.8 2.6 5.2 3 9l2 47c.1 3-1.2 5.5-3 6.5l-2.3-.3-2.6-45.7h-.7L37 92l-.6 80.5 1.8 2.5H27.6l-1-73.5h-3.2l-1 73.5H11.8l1.8-2.5L13 92l-1.4-45h-.7L8.3 92.7 6 93c-1.8-1-3.1-3.5-3-6.5l2-47c.4-3.8 1-6.2 3-9 2.5-3.5 7-5 12-6z"/></svg>')


# ------------------------------------------------------------------ утилиты
_SZ = {}


def _size(stem):
    if stem not in _SZ:
        a = Image.open(IMG_DIR / f"{stem}.webp").size
        p2 = IMG_DIR / f"{stem}@2x.webp"
        _SZ[stem] = (a, Image.open(p2).size if p2.exists() else a)
    return _SZ[stem]


def pic(stem, alt="", sizes="100vw", eager=False, cls=""):
    (w, h), (w2, _) = _size(stem)
    ss = f"{IMG}{stem}.webp {w}w" + (f", {IMG}{stem}@2x.webp {w2}w" if w2 > w else "")
    return (f'<img{f" class=\"{cls}\"" if cls else ""} src="{IMG}{stem}.webp" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}"'
            + (' fetchpriority="high" decoding="async"' if eager else ' loading="lazy" decoding="async"') + ">")


def nw(t):
    """Код модели не переносится по дефису."""
    return f'<span class="mq-nw">{t}</span>'


def xs_src(cid):
    return f"{IMG}{cid}-front-xs.webp"


def n2(v, dec=1):
    return S.num(v, "es", dec)


def m2(w, d):
    return f"{w * d / 1e6:.2f}".replace(".", ",")


def ico(k):
    return f'<svg class="mq-ico" viewBox="0 0 24 24" aria-hidden="true">{ICO[k]}</svg>'


def info(c, i):
    """Всё о модели одним словарём: только specs.py/CATS."""
    cid = c["id"]
    d = S.SRC[cid.upper()]
    m = c["models"][i]
    w, dp, h = S.dims(cid, i)
    return {"c": c, "cid": cid, "i": i, "m": m, "d": d, "model": m["model"], "load": m["load"], "kg": d["kg"][i], "w": w, "dp": dp, "h": h,
            "net": d["net_kg"][i], "url": m["url"], "new": m["isNew"], "m2": m2(w, dp), "box": S.x(d["box"][i]), "gross": d["gross_kg"][i],
            "narrow": min(w, dp)}


def h1_kind(x):
    k = x["kg"]
    return {"w": f"Lavadora industrial soft mount de {k} kg", "ds": f"Secadora industrial de {k} kg", "dd": f"Secadora doble de 2 × {k} kg",
            "wd": f"Columna lavadora y secadora de {k} + {k} kg"}[x["cid"]]


def plate(x):
    """Ключевые цифры модели: (значение, единица, подпись)."""
    d, i, cid = x["d"], x["i"], x["cid"]
    if cid == "w":
        return [(str(x["kg"]), "kg", "Carga"), (str(d["vol_l"][i]), "L", "Tambor"), (str(d["spin_rpm"][i]), "rpm", "Centrifugado"),
                (str(d["g"][i]), "", "Factor G"), (n2(S.heat_total(d["heat_kw"][i])), "kW", "Calefacción eléctrica")]
    if cid == "ds":
        return [(str(x["kg"]), "kg", "Carga"), (str(d["vol_l"][i]), "L", "Tambor"), (n2(d["heat_kw"][i]), "kW", "Calefacción eléctrica"),
                (n2(d["gas_kgh"][i]), "kg/h", "Consumo de gas"), (fmtn(d["air_m3h"][i]), "m³/h", "Caudal de aire")]
    if cid == "dd":
        return [(f"2 × {x['kg']}", "kg", "Carga"), (f"2 × {d['vol_l'][i]}", "L", "Tambores"), (n2(d["heat_kw"][i]), "kW", "Calefacción por tambor"),
                (n2(d["gas_kgh"][i]), "kg/h", "Gas por tambor"), (x["m2"], "m²", "Suelo que ocupa")]
    vw, vd = (v.strip() for v in d["vol_l"][i].split("/"))
    return [(f"{x['kg']} + {x['kg']}", "kg", "Carga"), (vw, "L", "Tambor de la lavadora"), (vd, "L", "Tambor de la secadora"),
            (str(d["spin_rpm"][i]), "rpm", "Centrifugado"), (x["m2"], "m²", "Suelo que ocupa")]


ALT12 = {"w": "lavadora", "ds": "secadora"}  # «12 kg» ищут часто; у нас 13 kg: честно называем ближайшей альтернативой


# SEO 19.11.2026: частоты Google Ads по Испании: «lavadora industrial 20 kg» 390, «15 kg precio» 260, «30 kg precio» 90,
# «25 kg» 50, «secadora industrial 20 kg» 50, «15 kg» 20. Таких моделей нет: называем ближайшую честно
NEAR_KG = {"w": {13: "12", 16: "15", 22: "20", 27: "25 o 30"}, "ds": {13: "12", 16: "15", 19: "20", 27: "25", 33: "30"}}


def answer_model(x):
    a = _answer_model(x)
    near = NEAR_KG.get(x["cid"], {}).get(x["kg"])
    if near and x["cid"] in ALT12:
        a += f' Si buscas una {ALT12[x["cid"]]} industrial de {near} kg, esta de {x["kg"]} kg es la alternativa más cercana.'
    return a


def _answer_model(x):
    d, i, cid, w, dp, h = x["d"], x["i"], x["cid"], x["w"], x["dp"], x["h"]
    if cid == "w":
        return (f'Lavadora industrial soft mount de {x["kg"]} kg con centrifugado de {d["spin_rpm"][i]} rpm y factor G {d["g"][i]}. '
                f'Tambor de {d["vol_l"][i]} L, mide {w} × {dp} × {h} mm y pesa {x["net"]} kg. No necesita bancada ni anclajes.')
    if cid in ("ds", "dd"):
        two = "2 × " if cid == "dd" else ""
        return (f'{"Secadora doble" if cid == "dd" else "Secadora industrial"} de {two}{x["kg"]} kg con tambor de {two}{d["vol_l"][i]} L, a gas, eléctrica o de vapor. '
                f'Mide {w} × {dp} × {h} mm y pesa {x["net"]} kg. Giro inverso automático y puerta que abre 180°.')
    return (f'Columna de lavadora soft mount de {x["kg"]} kg y secadora de {x["kg"]} kg, una sobre otra. Centrifugado de {d["spin_rpm"][i]} rpm, '
            f'mide {w} × {dp} × {h} mm y pesa {x["net"]} kg. Cada máquina con su control y su pago.')


def install(x):
    """Требования к установке: (иконка, что, значение)."""
    d, i, cid = x["d"], x["i"], x["cid"]
    out = []
    if cid == "w":
        out += [("agua", "Entrada de agua", d["water_in"][i]), ("desague", "Desagüe", d["drain"][i]),
                ("luz", "Calefacción eléctrica", f'{n2(S.heat_total(d["heat_kw"][i]))} kW ({S.x(d["heat_kw"][i])}). También por agua caliente o vapor'),
                ("motor", "Motor y variador", f'{n2(d["motor_kw"][i])} kW con variador de {n2(d["inv_kw"][i])} kW'),
                ("base", "Montaje", "Soft mount: sin bancada de acero ni hormigón. Se coloca con transpalé")]
    elif cid in ("ds", "dd"):
        two = "2 × " if cid == "dd" else ""
        out += [("gas", "Gas", f'Entrada de {d["gas_in"]}, consumo de {two}{n2(d["gas_kgh"][i])} kg/h ({two}{fmtn(d["btu"][i])} BTU/h)'),
                ("aire", "Salida de aire", f'{d["exhaust_mm"]} mm{" por tambor" if two else ""}, caudal de {two}{fmtn(d["air_m3h"][i])} m³/h'),
                ("luz", "Versión eléctrica", f'{two}{n2(d["heat_kw"][i])} kW de calefacción'),
                ("motor", "Motor y ventilador", f'{two}{n2(d["motor_kw"][i], 2)} kW y {two}{n2(d["fan_kw"][i], 2)} kW'),
                ("gas", "Instalación de gas", "La hace un instalador autorizado")]
    else:
        out += [("agua", "Lavadora: agua y desagüe", f'Entrada de {d["water_in"]}, desagüe de {d["drain"]}'),
                ("luz", "Lavadora: calefacción eléctrica", f'{n2(S.heat_total(d["heat_kw"][i]))} kW ({S.x(d["heat_kw"][i])})'),
                ("gas", "Secadora: gas o electricidad", f'Gas {d["gas_in"]} ({n2(d["gas_kgh"][i])} kg/h) o eléctrica de {n2(d["d_heat_kw"][i])} kW'),
                ("aire", "Secadora: salida de aire", f'{d["exhaust_mm"]} mm, caudal de {fmtn(d["air_m3h"][i])} m³/h'),
                ("altura", "Altura total", f'{x["h"]} mm: comprueba el techo del local')]
    out += [("caja", "Con embalaje", f'{x["box"]} mm, {x["gross"]} kg')]
    return out


def install_svg(x):
    """Схема установки сбоку: машина в пропорциях fondo × alto, стена, пол, подключения со значениями из specs."""
    cid, d, i = x["cid"], x["d"], x["i"]
    W, H, floor, wall = 470, 300, 238, 300
    k = min(190 / x["dp"], 196 / x["h"])
    mw, mh = x["dp"] * k, x["h"] * k
    x1 = wall - 16
    x0, y0 = x1 - mw, floor - mh
    heat = n2(S.heat_total(d["heat_kw"][i])) if cid in ("w", "wd") else n2(d["heat_kw"][i])
    if cid == "w":
        con = [("Agua", d["water_in"][i], .14), ("Luz", f"{heat} kW", .36), ("Desagüe", d["drain"][i], .9)]
    elif cid == "ds":
        con = [("Aire", f"Ø {d['exhaust_mm']} mm", .08), ("Luz", f"{heat} kW", .32), ("Gas", d["gas_in"], .6)]
    elif cid == "dd":
        con = [("Aire", f"2 × Ø {d['exhaust_mm']} mm", .08), ("Luz", f"2 × {heat} kW", .32), ("Gas", d["gas_in"], .6)]
    else:
        con = [("Aire", f"Ø {d['exhaust_mm']} mm", .05), ("Gas", d["gas_in"], .24), ("Luz", f"{heat} kW", .5), ("Agua", d["water_in"], .68), ("Desagüe", d["drain"], .92)]
    doors = {"w": [(.3, .62)], "ds": [(.18, .62)], "dd": [(.06, .44), (.56, .94)], "wd": [(.05, .4), (.57, .9)]}[cid]
    g = [f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{mw:.1f}" height="{mh:.1f}" rx="4" class="m"/>']
    for a_, b_ in doors:
        g.append(f'<rect x="{x0 - 5:.1f}" y="{y0 + mh * a_:.1f}" width="6" height="{mh * (b_ - a_):.1f}" rx="3" class="m"/>')
    vx = max(0, int(x0 - 46))
    g.append(f'<line x1="{vx + 4}" y1="{floor}" x2="{wall}" y2="{floor}" class="fl"/>')
    g += [f'<line x1="{xx}" y1="{floor + 1}" x2="{xx - 8}" y2="{floor + 9}" class="h"/>' for xx in range(vx + 12, wall, 12)]
    g.append(f'<line x1="{wall}" y1="18" x2="{wall}" y2="{floor}" class="wl"/><text x="{wall - 6}" y="30" text-anchor="end" class="t2">Pared</text>')
    for lab, val, fr in con:
        y = y0 + mh * fr
        g.append(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{wall + 12}" y2="{y:.1f}" class="c"/><circle cx="{x1:.1f}" cy="{y:.1f}" r="3" class="cd"/>'
                 f'<text x="{wall + 18}" y="{y + 4.5:.1f}" class="t"><tspan class="tb">{esc(lab)}</tspan> {esc(val)}</text>')
    g.append(f'<line x1="{x0 - 18:.1f}" y1="{y0:.1f}" x2="{x0 - 18:.1f}" y2="{floor}" class="dm"/>'
             f'<text x="{x0 - 24:.1f}" y="{(y0 + floor) / 2:.1f}" class="t2" text-anchor="middle" transform="rotate(-90 {x0 - 24:.1f} {(y0 + floor) / 2:.1f})">{x["h"]} mm</text>')
    g.append(f'<line x1="{x0:.1f}" y1="{floor + 24}" x2="{x1:.1f}" y2="{floor + 24}" class="dm"/>'
             f'<text x="{(x0 + x1) / 2:.1f}" y="{floor + 42}" class="t2" text-anchor="middle">{x["dp"]} mm de fondo</text>'
             f'<text x="{x0 - 2:.1f}" y="{floor + 62}" class="t2">Frente</text>')
    return (f'<svg class="mq-isvg" viewBox="{vx} 6 {W - vx} {H - 6}" role="img" aria-label="Esquema de instalación del {x["model"]}: '
            f'{", ".join(f"{a} {b}" for a, b, _ in con)}">{"".join(g)}</svg>')


def install_text(x):
    """Две первые строки требований одним абзацем (для FAQ)."""
    return " ".join(f"{t}: {v}." for _, t, v in install(x)[:2])


def benefit_items(cid, titles, x=None):
    out = []
    for t in titles:
        txt = BENT[cid].get(t)
        if txt is None:
            continue
        if x is not None and t == "Centrifugado hasta 1000 rpm":
            d, i = x["d"], x["i"]
            t, txt = f'Centrifugado de {d["spin_rpm"][i]} rpm', f'Factor G {d["g"][i]}: la ropa sale más seca y el secado cuesta menos.'
        out.append((t, txt))
    return out


def plan_uses(model=None, cid=None):
    """Где модель (или семейство) входит в наши ориентировочные наборы (PLANS ядра): [(решение, [(локал, n, модель)])]."""
    out = []
    for s in SOLUTIONS:
        rows = []
        for local, items in PLANS[s["plan"]].items():
            for n, mid in items:
                if (model and mid == model) or (cid and MODEL[mid][0]["id"] == cid):
                    rows.append((local, n, mid))
        if rows:
            out.append((s, rows))
    return out


# ------------------------------------------------------------------ общие блоки
def section(inner, cls="", id_="", label=""):
    return (f'<section class="mq-sec{(" " + cls) if cls else ""}"{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""}'
            f'{f" aria-label={chr(34)}{esc(label)}{chr(34)}" if label else ""}><div class="wrap">{inner}</div></section>')


def head(title, sub="", tag="h2"):
    return f'<div class="mq-head"><{tag} class="mq-h2">{title}</{tag}>' + (f'<p class="mq-sub">{sub}</p>' if sub else "") + "</div>"


def card(c, m, extra=""):
    x = info(c, c["models"].index(m))
    key = plate(x)[:3]
    vals = "".join(f"<li><b>{esc(v)}</b> {u}<span>{esc(lbl)}</span></li>" for v, u, lbl in key[1:])
    return (f'<a class="mq-card" href="{m["url"]}"><span class="mq-card-ph"><img src="{xs_src(c["id"])}" alt="" width="{_size(c["id"] + "-front-xs")[0][0]}" '
            f'height="{_size(c["id"] + "-front-xs")[0][1]}" loading="lazy" decoding="async"></span>'
            f'<span class="mq-card-tx"><span class="mq-card-k">{esc(c["single"])}</span><b class="mq-card-code">{m["model"]}</b>'
            f'<span class="mq-card-load">{m["load"]}{" <em>Nueva</em>" if m["isNew"] else ""}</span>'
            f'<ul class="mq-card-sp">{vals}</ul>{extra}</span></a>')


def stage(items, person=True, maxh=420, cls="", link=True, eager=False):
    """Ряд машин в настоящем масштабе на полу (+ человек 1,75 м). items: [(info, подпись_html)]"""
    tot = sum(x["w"] for x, _ in items) + 180 * (len(items) + (1 if person else 0)) + (520 if person else 0)
    hmax = max([x["h"] for x, _ in items] + ([PERSON_MM] if person else []))
    figs = ""
    if person:
        figs += (f'<figure class="mq-fig mq-fig-p" style="--w:520;--h:{PERSON_MM}"><span class="mq-fig-b">{PERSON_SVG}</span>'
                 f'<figcaption><b>Persona</b><span>1,75 m</span></figcaption></figure>')
    for x, cap in items:
        img = f'<img src="{IMG}{x["cid"]}-front.webp" srcset="{IMG}{x["cid"]}-front.webp 1x, {IMG}{x["cid"]}-front@2x.webp 2x" alt="{esc(KIND[x["cid"]])} {x["model"]}"{"" if eager else " loading=" + chr(34) + "lazy" + chr(34)} decoding="async">'
        tag = "a" if link else "div"
        href = f' href="{x["url"]}"' if link else ""
        figs += (f'<{tag} class="mq-fig"{href} style="--w:{x["w"]};--h:{x["h"]}" data-model="{x["model"]}"><span class="mq-fig-b">{img}</span>'
                 f'<span class="mq-fig-c">{cap}</span></{tag}>')
    totm = sum(x["w"] for x, _ in items) + 180 * (len(items) + 1)
    return (f'<div class="mq-line{(" " + cls) if cls else ""}" style="--tot:{tot};--totm:{totm};--hmax:{hmax};--maxh:{maxh}px">'
            f'<div class="mq-line-in">{figs}</div></div>')



def trust_html(cid="w"):
    cells = "".join(f'<li><b>{a}</b><span class="mq-t1">{b}</span><span class="mq-t2">{c}</span></li>' for a, b, c in TRUST)
    steps = "".join(f'<li><span class="mq-step-n">{k + 1}</span><b>{a}</b><span>{b}</span></li>' for k, (a, b) in enumerate(STEPS))
    stem, alt = "w-placa", "Placa LamaLux en el frontal de una máquina LamaLux"
    return (f'<div class="mq-trust">'
            f'<div class="mq-trust-top"><div>{head("Garantía y servicio.", "Lo que cumple cada máquina LamaLux, sea cual sea el modelo.")}'
            f'<div class="mq-brand"><p><b>LamaLux es la marca de maquinaria de {esc(LEGAL["name"])}</b>, la empresa de las '
            f'{NET_TXT["points"]} lavanderías autoservicio Flander en Valencia.</p>{net_badge()}</div></div>'
            f'<figure class="mq-brand-ph">{pic(stem, alt, "(max-width: 980px) 100vw, 420px")}<figcaption>La placa LamaLux, en cada máquina.</figcaption></figure></div>'
            f'<ul class="mq-trust-grid">{cells}</ul>'
            f'<div class="mq-steps"><h3 class="mq-h3">Cómo se compra</h3><ol>{steps}</ol></div></div>')


def real_videos(title="LamaLux en una lavandería real.", sub="", note="", id_="video"):
    """Настоящие видео владельца (owner_video ядра): лавандерия Flander в Валенсии с лавадорами LamaLux.
    Только для стиральных машин: в кадре лавадоры. Модель не называем, она неизвестна."""
    sub = sub or "Vídeo real de una lavandería Flander de Valencia, la red de la misma empresa que LamaLux."
    return section(head(title, sub)
                   + f'<div class="mq-rv">{owner_video("flander_sala", "mq-rv-a")}{owner_video("flander_tour", "mq-rv-b")}</div>'
                   + f'<div class="mq-rv-tx">{f"<p>{note}</p>" if note else ""}{net_badge(dark=True)}</div>', "mq-dark mq-rv-sec", id_, "Vídeo real")


def final_cta(title, text, btn, wa_msg):
    return (f'<section class="mq-final" aria-label="Pedir precio"><div class="wrap"><div class="mq-final-in">'
            f'<div><h2 class="mq-h2">{title}</h2><p>{text}</p></div>'
            f'<div class="mq-final-acts">{btn}{line_wa(wa_msg, "Escribir por WhatsApp", ev="wa_final")}'
            f'<a class="mq-tel" href="tel:{CONFIG["PHONE_TEL"]}" data-ev="call_final"><svg class="ico"><use href="#i-phone"/></svg>{CONFIG["PHONE"]}</a></div></div></div></section>')


def faq_block(faq, title="Preguntas", cid="w", what=""):
    """FAQ рядом с карточкой: фото машины и прямой контакт (экран не выглядит пустым)."""
    what = what or KIND[cid].lower()
    aside = (f'<aside class="mq-ask"><span class="mq-ask-ph">{pic(cid + "-side", "", "240px")}</span>'
             f'<div><b>¿Otra pregunta sobre {re.sub(r"(LX\d+-[A-Z]+)", lambda mm: nw(mm.group(1)), esc(what))}?</b><p>Escríbenos o llama: te respondemos con los datos de la ficha y el plazo de entrega.</p>'
             f'{line_wa("Hola, tengo una pregunta sobre " + what + ":", "Preguntar por WhatsApp", ev="wa_faq")}'
             f'<a class="mq-tel mq-tel-d" href="tel:{CONFIG["PHONE_TEL"]}" data-ev="call_faq"><svg class="ico"><use href="#i-phone"/></svg>{CONFIG["PHONE"]}</a></div></aside>')
    return section(head(title) + f'<div class="mq-faq-g"><div class="faq mq-faq">{faq_html(faq)}</div>{aside}</div>', "mq-faqs", "preguntas")


def guides_block(cid, extra=()):
    slugs = [s for s in list(FAM_GUIDES[cid]) + list(extra) if s in GUIDES]
    seen, cards = set(), ""
    for s in slugs:
        if s in seen:
            continue
        seen.add(s)
        g = GUIDES[s]
        mids = [mm for mm in (g.get("models") or []) if mm in MODEL]
        th = ""
        if mids:
            gc = MODEL[mids[0]][0]["id"]
            th = f'<img class="mq-guide-ph" src="{xs_src(gc)}" alt="" width="{_size(gc + "-front-xs")[0][0]}" height="{_size(gc + "-front-xs")[0][1]}" loading="lazy" decoding="async">'
        cards += f'<a class="mq-guide{" has-ph" if th else ""}" href="/guias/{s}/"><span>{esc(g["category"])}</span><b>{esc(g["title"])}</b>{th}</a>'
    return section(head("Guías", "Respuestas cortas antes de elegir.") + f'<div class="mq-guides">{cards}</div>', "mq-gsec") if cards else ""


def features_html(cid, x=None, skip=()):
    rows = ""
    for k, (stem, title, titles) in enumerate(FEAT[cid]):
        if stem in skip:
            continue
        items = benefit_items(cid, titles, x)
        if not items:
            continue
        is_photo = stem.endswith(("-side", "-front"))
        lis = "".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in items)
        alt = next((a for s, _, a in GAL[cid] if s == stem), ALT_EXTRA.get(stem, ""))
        rows += (f'<article class="mq-feat"><div class="mq-feat-ph{" is-photo" if is_photo else ""}">'
                 f'{pic(stem, alt, "(max-width: 760px) 100vw, 580px")}</div>'
                 f'<div class="mq-feat-tx"><h3 class="mq-h3">{title}</h3><ul>{lis}</ul></div></article>')
    return f'<div class="mq-feats">{rows}</div>'


def screens_html(cid):
    if cid not in ("w", "wd"):
        return ""
    figs = "".join(f'<figure class="mq-scr"><span class="mq-scr-f">{pic(s, t, "(max-width: 700px) 86vw, 380px")}</span>'
                   f'<figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for s, t, d in SCREENS)
    return (f'<div class="mq-scrs">{figs}</div><p class="mq-note">Pantallas del sistema de control, del catálogo del fabricante, en inglés. '
            f'La pantalla trae 16 idiomas, español incluido.</p>')


def pay_remote_html(cid):
    pay = "".join(f"<li>{esc(p)}</li>" for p in PAY[cid])
    rem = "".join(f"<li>{esc(r)}</li>" for r in BC.L["es"]["remote"][:4])
    links = [(s, GUIDES[s]["title"]) for s in ("sistemas-de-pago-lavanderia-autoservicio", "control-remoto-de-lavanderias", "app-de-reservas-para-lavanderias") if s in GUIDES]
    lk = f'<a class="link" href="{URL_COIN}">Lavadoras y secadoras con monedero</a>' + "".join(f'<a class="link" href="/guias/{s}/">{esc(t)}</a>' for s, t in links)
    ph = ""
    if cid in ("ds", "dd"):  # без экранов: показываем настоящую панель оплаты
        stem = "ds-panel" if cid == "ds" else "dd-centro"
        ph = f'<figure class="mq-pr-ph">{pic(stem, next(a for st, _, a in GAL[cid] if st == stem), "(max-width: 980px) 100vw, 400px")}</figure>'
    return (f'<div class="mq-pr{" has-ph" if ph else ""}">{ph}<div class="mq-pr-c"><h3 class="mq-h3">Formas de pago</h3><ul class="mq-pay">{pay}</ul>'
            f'<p class="mq-small">Sirve para autoservicio con monedero o para lavandería propia (OPL).</p></div>'
            f'<div class="mq-pr-c"><h3 class="mq-h3">Control a distancia</h3><ul class="mq-ticks">{rem}</ul></div>'
            f'<div class="mq-pr-c mq-pr-l"><h3 class="mq-h3">Para saber más</h3>{lk}</div></div>')


def uses_html(uses, compact=False):
    if not uses:
        return ""
    out, groups = "", {}
    for s, rows in uses:  # одинаковый набор (один plan) = одна карточка
        groups.setdefault(s["plan"], [[], rows])[0].append(s)
    for plan, (sols, rows) in groups.items():
        lis = "".join(f'<li><span>{esc(local)}</span><b>{n} × {mid}</b></li>' for local, n, mid in rows)
        names = ", ".join(f'<a href="{s["url"]}">{esc(s["name"] if k == 0 else s["name"][0].lower() + s["name"][1:])}</a>' for k, s in enumerate(sols))
        out += (f'<div class="mq-use"><b class="mq-use-t">{names}</b>'
                + ("" if compact else f'<span class="mq-use-p">{esc(_use_point(sols[0]))}</span>') + f'<ul>{lis}</ul></div>')
    return out


def _use_point(s, cid=None):
    pts = s["points"]
    if cid:
        for p in pts:
            if FAM_KW[cid] in p.lower():
                return p
    return s["answer"].split(". ")[0] + "."


# ------------------------------------------------------------------ модель
def build_model(c, i):
    x = info(c, i)
    cid, model, famname = c["id"], x["model"], FAM[c["id"]][2]
    d = x["d"]
    label = f'{c["single"].lower()} {model} ({x["load"]})'
    answer = answer_model(x)
    cr = [("Inicio", "/"), ("Máquinas", "/maquinas/"), (famname, c["url"]), (model, x["url"])]
    equip = [[1, model]]
    btn = quiz_btn(f"Pedir precio del {model}", c["biz"], f"Quiero precio de la {label}.", equip=equip, lg=True, ev="quiz_model")

    # галерея: дорожка со scroll-snap, миниатюры
    slides, thumbs = "", ""
    for k, (stem, lab, alt) in enumerate(GAL[cid]):
        photo = stem.endswith(("-front", "-side"))
        slides += (f'<li class="mq-slide{" is-photo" if photo else ""}" id="g-{stem}">'
                   f'{pic(stem, alt if k else f"{KIND[cid]} {model} LamaLux, vista frontal", "(max-width: 980px) 92vw, 620px", eager=k == 0)}</li>')
        tsrc = f"{IMG}{stem}-xs.webp"
        thumbs += (f'<li><a href="#g-{stem}" class="mq-thumb{" is-photo" if photo else ""}"{" aria-current=" + chr(34) + "true" + chr(34) if k == 0 else ""}>'
                   f'<img src="{tsrc}" alt="" width="80" height="80" loading="lazy" decoding="async"><span>{lab}</span></a></li>')
    vid = f"/assets/video/maquinas/{cid}"
    if (OUT / vid.lstrip("/")).with_suffix(".mp4").exists():  # вставляем видео вторым слайдом
        vs = (f'<li class="mq-slide mq-slide-v" id="g-video"><video muted loop playsinline preload="none" poster="{vid}-poster.webp" '
              f'data-src="{vid}.mp4" data-src-sm="{vid}-sm.mp4" aria-label="Vídeo: la {SHORT[cid]} de cerca" width="720" height="720"></video></li>')
        vt = (f'<li><a href="#g-video" class="mq-thumb mq-thumb-v"><img src="{vid}-poster-xs.webp" alt="" width="80" height="80" loading="lazy" decoding="async">'
              f'<span>Vídeo</span></a></li>')
        cut = slides.index("</li>") + 5
        slides = slides[:cut] + vs + slides[cut:]
        cut = thumbs.index("</li>") + 5
        thumbs = thumbs[:cut] + vt + thumbs[cut:]
    gallery = (f'<div class="mq-gal"><ul class="mq-track" tabindex="0" aria-label="Fotos y vídeo del {model}">{slides}</ul>'
               f'<ol class="mq-thumbs" aria-label="Elegir foto">{thumbs}</ol>'
               f'<p class="mq-note">Imágenes de la gama de {famname.lower()}. Las medidas de cada capacidad, en la ficha.</p></div>')
    nums = "".join(f'<li><span class="mq-pl-l">{esc(lbl)}</span><b class="mq-pl-v{" mq-pl-s" if len(v) > 5 else ""}">{esc(v)}<small>{u}</small></b></li>' for v, u, lbl in plate(x))
    hero = (f'<section class="mq-mhero"><div class="wrap">{crumbs_html(cr)}<div class="mq-mhero-g">{gallery}'
            f'<div class="mq-mtitle"><h1 class="mq-h1"><span class="mq-kind">{esc(h1_kind(x))}</span> <span class="mq-code{" mq-code-7" if len(model) > 6 else ""}">{model}</span></h1>'
            + (f'<p class="mq-new">Nueva en la gama</p>' if x["new"] else "")
            + f'</div><div class="mq-minfo"><p class="mq-answer">{esc(answer)}</p><div class="mq-cta" id="mqCta">{btn}'
            f'{line_wa("Hola, ¿me mandáis un vídeo de la " + label + " funcionando?", "Pedir vídeo por WhatsApp", ev="wa_video", lg=True)}</div>'
            f'<ul class="mq-assure"><li>{ico("escudo")}3 años de garantía</li><li>{ico("reloj")}48 h de prueba de carga</li><li>{ico("caja")}Desde almacén, sale en 24 h tras el pago</li><li>{ico("escudo")}<a href="/financiacion/">Pago a plazos sin banco</a></li></ul>'
            f'{net_badge()}</div></div>'
            f'<ul class="mq-plate" aria-label="Cifras clave del {model}">{nums}</ul></div></section>')

    # навигация по странице (липкая)
    has_scr = cid in ("w", "wd")
    nav_items = [("escala", "A escala"), ("detalles", "Detalles")] + ([("video", "Vídeo real")] if cid == "w" else []) + [("pago", "Pantalla y pago" if has_scr else "Pago"), ("ficha", "Ficha técnica"),
                 ("garantia", "Garantía"), ("preguntas", "Preguntas")]
    nav = (f'<nav class="mq-nav" aria-label="Secciones del {model}"><div class="wrap"><b class="mq-nav-m">{model}<span>{x["load"]}</span></b>'
           f'<div class="mq-nav-l">{"".join(f"<a href={chr(34)}#{a}{chr(34)}>{b}</a>" for a, b in nav_items)}</div>'
           f'{quiz_btn("Pedir precio", c["biz"], f"Quiero precio de la {label}.", equip=equip, ev="quiz_model_nav")}</div></nav>')

    # интерактив: a escala real
    sibs = [info(c, k) for k in range(len(c["models"]))]
    chips = "".join(
        f'<a class="mq-chip" href="{s["url"]}" data-i="{k}" data-model="{s["model"]}" data-load="{esc(s["load"])}" data-w="{s["w"]}" data-d="{s["dp"]}" '
        f'data-h="{s["h"]}" data-kg="{s["net"]}" data-m2="{s["m2"]}" data-n="{s["narrow"]}"{" aria-current=" + chr(34) + "true" + chr(34) if k == i else ""}>'
        f'{s["model"]}<span>{s["load"]}</span></a>' for k, s in enumerate(sibs))
    ticks = "".join(f'<span class="mq-tick{" maj" if mm % 500 == 0 else ""}" style="--mm:{mm}">{(n2(mm / 1000) + " m") if mm % 500 == 0 and mm else ""}</span>'
                    for mm in range(0, 2601, 250))
    taller = x["h"] > DOOR_H
    scale = section(
        head("A escala real.", f'El {nw(model)} al lado de una persona de 1,75 m y una puerta de 2,03 m. Cambia de capacidad para ver cómo crece.')
        + f'<div class="mq-scale" data-cur="{i}"><div class="mq-scale-chips" role="group" aria-label="Capacidades de {famname.lower()}">{chips}</div>'
        f'<div class="mq-scale-st"><div class="mq-ruler" aria-hidden="true">{ticks}</div>'
        f'<div class="mq-scale-row">'
        f'<figure class="mq-sc-p" style="--w:520;--h:{PERSON_MM}" aria-label="Persona de 1,75 m">{PERSON_SVG}</figure>'
        f'<figure class="mq-sc-door" style="--w:{DOOR_W};--h:{DOOR_H}" aria-label="Puerta de 2,03 m"><span></span></figure>'
        f'<figure class="mq-sc-m" style="--w:{x["w"]};--h:{x["h"]}"><img src="{IMG}{cid}-front.webp" srcset="{IMG}{cid}-front.webp 1x, {IMG}{cid}-front@2x.webp 2x" '
        f'alt="{esc(KIND[cid])} {model} a escala" loading="lazy" decoding="async">'
        f'<span class="mq-dim-h"><span><span data-o="h">{x["h"]}</span> mm</span></span><span class="mq-dim-w"><span><span data-o="w">{x["w"]}</span> mm</span></span></figure>'
        f'</div></div>'
        f'<dl class="mq-read" aria-live="polite">'
        f'<div><dt>Modelo</dt><dd><a href="{x["url"]}" data-o="link"><span data-o="model">{model}</span></a></dd></div>'
        f'<div><dt>Alto</dt><dd><span data-o="h">{x["h"]}</span> mm</dd></div><div><dt>Ancho</dt><dd><span data-o="w">{x["w"]}</span> mm</dd></div>'
        f'<div><dt>Fondo</dt><dd><span data-o="d">{x["dp"]}</span> mm</dd></div><div><dt>Peso</dt><dd><span data-o="kg">{x["net"]}</span> kg</dd></div>'
        f'<div><dt>Suelo</dt><dd><span data-o="m2">{x["m2"]}</span> m²</dd></div></dl>'
        f'<p class="mq-scale-tip"><b>Para pasar por puertas y pasillos:</b> su lado más estrecho mide <span data-o="n">{x["narrow"]}</span> mm. '
        f'Mide los huecos del local antes de pedirla.'
        + f'<span data-o="tall"{"" if taller else " hidden"}> Con <span data-o="h">{x["h"]}</span> mm, es más alta que la puerta de referencia.</span></p>'
        f'<p class="mq-note">Referencias: persona de 1,75 m y puerta de 2,03 × 0,825 m. La máquina, con las medidas de la ficha técnica.</p></div>',
        "mq-dark", "escala", "Tamaño real")

    # детали
    remaining = [t for t, _ in BEN[cid] if t not in {tt for _, _, ts in FEAT[cid] for tt in ts}]
    rest = benefit_items(cid, remaining, x)
    more = (f'<ul class="mq-more">{"".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in rest)}</ul>' if rest else "")
    details = section(head("Detalles que se notan en el día a día.", "La máquina, de cerca.") + features_html(cid, x) + more,
                      "", "detalles")

    pay = section(head("Pantalla y pago." if has_scr else "Pago y control.",
                       "Para autoservicio sin personal o para tu lavandería propia.") + screens_html(cid) + pay_remote_html(cid), "mq-soft", "pago")

    # ficha + instalación
    trs, grp = "", None
    rows = S.rows(cid, "es")
    for g, lab, vals in rows:
        if g != grp:
            trs += f'<tr class="grp"><th colspan="2" scope="colgroup">{esc(g)}</th></tr>'
            grp = g
        trs += f'<tr><th scope="row">{esc(lab)}</th><td>{esc(vals[i])}</td></tr>'
    inst = "".join(f'<li>{ico(k)}<b>{esc(t)}</b><span>{esc(v)}</span></li>' for k, t, v in install(x))
    ficha = section(
        head(f"Ficha técnica del {nw(model)}.", "Datos técnicos del fabricante.")
        + f'<div class="mq-spec"><div class="mq-spec-t"><table class="kv mq-kv"><tbody>{trs}</tbody></table>'
        f'<p class="mq-small"><a class="link" href="/ficha-tecnica/">Ficha técnica de todas las máquinas</a></p></div>'
        f'<div class="mq-inst" id="instalacion"><h3 class="mq-h3">Qué necesita tu local</h3>{install_svg(x)}'
        f'<p class="mq-note">Esquema orientativo, visto de lado. La posición real de cada toma puede variar.</p><ul>{inst}</ul>'
        + (f'<a class="link mq-inst-l" href="{URL_GAS}">Secadoras a gas: consumo de todos los modelos</a>' if cid != "w" else
           f'<a class="link mq-inst-l" href="{cap_anchor("lavadora", 20)}">¿Buscas otra capacidad? Lavadoras por kg</a>')
        + '</div></div>', "", "ficha")

    # где используется + похожие
    uses = plan_uses(model=model)
    uses_sec = ""
    garant = section(trust_html(cid), "", "garantia")
    faq = [(f"¿Cuánto mide la {model}?", f'{x["w"]} mm de ancho, {x["dp"]} mm de fondo y {x["h"]} mm de alto. Pesa {x["net"]} kg. Su lado más estrecho mide {x["narrow"]} mm.'),
           (f"¿Qué necesito para instalar la {model}?", install_text(x)),
           (f"¿Cuánto cuesta la {model}?", "Depende de la cantidad y la configuración. Te enviamos el precio por WhatsApp con el presupuesto."),
           ("¿Cuánto tarda en llegar?", "Si está en almacén, sale en 24 horas tras recibir el pago. Bajo pedido, de 3 a 4 meses."),
           ("¿Qué garantía tiene?", "3 años. Los dos primeros, garantía completa con reparación por nuestro técnico. El tercero cubre las piezas. Cada máquina pasa 48 horas de prueba de carga tras el montaje."),
           ("¿Qué formas de pago acepta?", PAY_TXT[cid])]
    if cid == "wd":
        faq.append(("¿Cabe en mi local?", f'Mide {x["h"]} mm de alto: comprueba el techo. Ocupa {x["m2"]} m² de suelo, el de una sola máquina.'))
    sib_cards = "".join(card(c, mm) for mm in c["models"] if mm["model"] != model)
    combo = []
    for oc in CATS:
        if oc["id"] == cid:
            continue
        for mm in oc["models"]:
            if mm["kg"] == x["kg"]:
                combo.append(card(oc, mm))
    related = section(head("Otras capacidades.", f"La misma gama, de {c['range'].replace('–', ' a ')}.") + f'<div class="mq-cards">{sib_cards}</div>'
                      + (f'<h3 class="mq-h3 mq-mt">Con la misma carga, {x["kg"]} kg</h3><div class="mq-cards">{"".join(combo)}</div>' if combo else "")
                      + (f'<h3 class="mq-h3 mq-mt">Dónde la proponemos</h3><p class="mq-small mq-small-t">En nuestros equipos orientativos de partida. '
                         f'El equipo final depende de tu local.</p><div class="mq-uses">{uses_html(uses, compact=True)}</div>' if uses else ""), "mq-soft")
    final = final_cta(f"¿Precio del {nw(model)} para tu local?", "Dinos cuántas necesitas y dónde. Te respondemos con el precio y el plazo.",
                      quiz_btn(f"Pedir precio del {model}", c["biz"], f"Quiero precio de la {label}.", equip=equip, lg=True, ev="quiz_model_final", cls="btn-white"),
                      f"Hola, quiero el precio de la {label}.")
    vid = (real_videos("Vídeo real.", "Lavadoras LamaLux trabajando en una lavandería Flander de Valencia. En el vídeo no se indica el modelo: son lavadoras de la gama.")
           if cid == "w" else "")
    body = (f'<main class="page mq mq-model" data-model="{model}">' + hero + nav + scale + details + vid + pay + ficha + uses_sec + garant
            + faq_block(faq, cid=cid, what=f"la {model}") + related + guides_block(cid, EXTRA_GUIDES[:1]) + final + "</main>")

    imgs = [CONFIG["SITE_URL"] + f"{IMG}{s}@2x.webp" for s, _, _ in GAL[cid]]
    props = [{"@type": "PropertyValue", "name": lab, "value": vals[i]} for g, lab, vals in rows]
    qv = lambda v, u: {"@type": "QuantitativeValue", "value": v, "unitCode": u}
    product = {"@context": "https://schema.org", "@type": "Product", "@id": CONFIG["SITE_URL"] + x["url"] + "#product",
               "name": f"LamaLux {model}", "model": model, "sku": model, "brand": {"@type": "Brand", "name": "LamaLux"},
               "category": KIND[cid], "description": answer, "image": imgs, "url": CONFIG["SITE_URL"] + x["url"],
               "width": qv(x["w"], "MMT"), "depth": qv(x["dp"], "MMT"), "height": qv(x["h"], "MMT"), "weight": qv(x["net"], "KGM"),
               "additionalProperty": props, "isRelatedTo": [{"@type": "Product", "name": f"LamaLux {mm['model']}", "url": CONFIG["SITE_URL"] + mm["url"]}
                                                            for mm in c["models"] if mm["model"] != model][:4]}
    kindt = {"w": "Lavadora industrial", "ds": "Secadora industrial", "dd": "Secadora doble industrial", "wd": "Columna lavadora secadora"}[cid]
    title = (f"{kindt} {x['load']} {model}: alternativa a 12 kg | LamaLux" if x["kg"] == 13 and cid in ALT12
             else f"{kindt} {x['load']} {model}: medidas y ficha | LamaLux")
    dims_t = f'Mide {x["w"]} × {x["dp"]} × {x["h"]} mm'
    if cid == "w" and x["kg"] == 13:
        desc = f'{model}: lavadora industrial automática de 13 kg, la alternativa a las de 12 kg. Soft mount, {d["spin_rpm"][i]} rpm, factor G {d["g"][i]}. {dims_t}.'
    elif cid == "ds" and x["kg"] == 13:
        desc = f'{model}: secadora industrial de 13 kg, la alternativa a las de 12 kg. A gas, eléctrica o de vapor, tambor de {d["vol_l"][i]} L. {dims_t}.'
    elif cid == "w":
        desc = f'{model}: lavadora industrial automática soft mount de {x["kg"]} kg, {d["spin_rpm"][i]} rpm, factor G {d["g"][i]}, tambor de {d["vol_l"][i]} L. {dims_t}.'
    elif cid == "ds":
        desc = f'{model}: secadora industrial de {x["kg"]} kg a gas, eléctrica o de vapor, tambor de {d["vol_l"][i]} L. {dims_t}.'
    elif cid == "dd":
        desc = f'{model}: secadora doble de 2 × {x["kg"]} kg a gas, eléctrica o de vapor, dos tambores de {d["vol_l"][i]} L. {dims_t}.'
    else:
        desc = f'{model}: columna con lavadora soft mount de {x["kg"]} kg y secadora de {x["kg"]} kg, {d["spin_rpm"][i]} rpm. {dims_t}.'
    desc += " Precio por WhatsApp." if len(desc) <= 138 else ""
    pre = (f'<link rel="preload" as="image" href="{IMG}{GAL[cid][0][0]}.webp" imagesrcset="{IMG}{GAL[cid][0][0]}.webp {_size(GAL[cid][0][0])[0][0]}w, '
           f'{IMG}{GAL[cid][0][0]}@2x.webp {_size(GAL[cid][0][0])[1][0]}w" imagesizes="(max-width: 980px) 92vw, 620px" fetchpriority="high">')
    write_page(x["url"], title, desc, body, [crumbs_ld(cr), product, faq_ld(faq)], og=f"{IMG}{cid}-side@2x.webp", priority="0.8", head_extra=pre)


# ------------------------------------------------------------------ семейство
FAM_ANSWER = {"w": "Lavadoras industriales automáticas para empresas y negocios: soft mount de 13, 16, 22, 27, 35 y 45 kg. Centrifugan hasta 1000 rpm con factor G hasta 363 y no necesitan bancada ni anclajes.",
              "ds": "Secadoras industriales para empresas y negocios de 13, 16, 19, 22, 27 y 33 kg, a gas, eléctricas o de vapor. Giro inverso automático y puerta que abre 180°.",
              "dd": "Secadoras dobles para empresas y negocios, de 2 × 13 a 2 × 27 kg: dos secadoras independientes, una sobre otra, en el suelo de una. Gas, electricidad o vapor.",
              "wd": "Columnas lavadora y secadora para empresas y negocios, de 13 + 13 a 27 + 27 kg: lavadora soft mount abajo y secadora arriba, cada una con su control y su pago."}
FAM_DESC = {"w": "Lavadoras industriales para empresas: 6 modelos soft mount automáticos de 13 a 45 kg, hasta 1000 rpm y factor G 363, sin bancada. Precio por WhatsApp.",
            "ds": "Secadoras industriales para empresas: 6 modelos de 13 a 33 kg, a gas, eléctricas o de vapor, con giro inverso automático. Precio por WhatsApp.",
            "dd": "Secadoras dobles industriales para empresas, de 2 × 13 a 2 × 27 kg: dos secadoras en el suelo de una. Gas, electricidad o vapor. Precio por WhatsApp.",
            "wd": "Columnas lavadora y secadora para empresas, de 13 + 13 a 27 + 27 kg: lavadora soft mount abajo y secadora arriba. Precio por WhatsApp."}


def build_family(c):
    cid = c["id"]
    famname = FAM[cid][2]
    n = len(c["models"])
    xs_ = [info(c, k) for k in range(n)]
    cr = [("Inicio", "/"), ("Máquinas", "/maquinas/"), (famname, c["url"])]
    rng = c["range"].replace("–", " a ")
    btn = quiz_btn("Pedir precio", c["biz"], f"Quiero precio de {famname.lower()}.", lg=True, ev="quiz_family")
    caps = [(x, f'<b>{x["model"]}</b><span>{x["load"]}</span><span class="mq-fig-h">{x["h"]} mm</span>') for x in xs_]
    hero = (f'<section class="mq-fhero"><div class="wrap">{crumbs_html(cr)}'
            f'<div class="mq-fhead"><h1 class="mq-h1"><span class="mq-code mq-code-f">{esc(famname)}</span><span class="sr">: </span><span class="mq-kind">{n} modelos, de {rng}</span></h1>'
            f'<div><p class="mq-answer">{esc(FAM_ANSWER[cid])}</p><div class="mq-cta">{btn}<a class="btn btn-line btn-lg" href="#comparar">Comparar modelos</a></div></div></div>'
            f'<div class="mq-stage-dark">{stage(caps, maxh=380, cls="mq-line-fam", eager=True)}'
            f'<p class="mq-note mq-note-d">Toda la gama a escala, con las medidas de la ficha técnica. Toca un modelo para ver su página.</p></div></div></section>')

    # сравнитель
    rows = S.rows(cid, "es")
    hd = "".join(f'<th scope="col" data-col="{k}"><a href="{x["url"]}"><img src="{xs_src(cid)}" alt="" width="40" height="63" loading="lazy">'
                 f'<b>{x["model"]}</b><span>{x["load"]}</span></a></th>' for k, x in enumerate(xs_))
    trs, grp = "", None
    for g, lab, vals in rows:
        if g != grp:
            trs += f'<tr class="mq-g"><th colspan="{n + 1}" scope="colgroup">{esc(g)}</th></tr>'
            grp = g
        same = len(set(vals)) == 1
        trs += f'<tr{" class=" + chr(34) + "same" + chr(34) if same else ""}><th scope="row">{esc(lab)}</th>' + "".join(
            f'<td data-col="{k}">{esc(v)}</td>' for k, v in enumerate(vals)) + "</tr>"
    picks = "".join(f'<button type="button" class="mq-chip" data-col="{k}" aria-pressed="true">{x["model"]}<span>{x["load"]}</span></button>' for k, x in enumerate(xs_))
    cmp_ = section(
        head("Compara capacidades.", "Elige los modelos. Las filas que cambian se marcan; activa «solo diferencias» para ver nada más que eso.")
        + f'<div class="mq-cmp" data-n="{n}"><div class="mq-cmp-ctl"><div class="mq-chips" role="group" aria-label="Modelos a comparar">{picks}</div>'
        f'<label class="mq-switch"><input type="checkbox" id="mqDiff"><span></span>Solo diferencias</label></div>'
        f'<div class="mq-cmp-w"><table class="mq-cmp-t"><thead><tr><th scope="col">Modelo</th>{hd}</tr></thead><tbody>{trs}</tbody></table></div>'
        f'<p class="mq-small">Datos del fabricante. <a class="link" href="/ficha-tecnica/">Ficha técnica de todas las máquinas</a></p></div>',
        "", "comparar")

    # кому подходит
    uses = plan_uses(cid=cid)
    who = ""
    if uses:
        cards = ""
        groups = {}
        for s_, rws in uses:  # hostels и residencias используют один набор PLANS: одна карточка, два раздела
            groups.setdefault(s_["plan"], [[], rws])[0].append(s_)
        for plan, (sols, rws) in groups.items():
            mids = sorted({mid for _, _, mid in rws}, key=lambda mm: c["models"].index(MODEL[mm][1]))
            chips = "".join(f'<span class="mq-tag"><img src="{xs_src(cid)}" alt="" width="14" height="22" loading="lazy">{mid}</span>' for mid in mids)
            locs = [loc for loc in PLANS[plan] if any(l == loc for l, _, _ in rws)]
            lw = [l.lower() if l.startswith("De ") else "de " + l.lower() for l in locs]
            where = ("Para locales de cualquier tamaño." if len(locs) == len(PLANS[plan])
                     else "Para locales " + ", ".join(lw[:-1]) + (" y " if len(lw) > 1 else "") + lw[-1] + ".")
            # мини-сцена: ориентировочный набор этого бизнеса, где есть модель гаммы (предпочтительно 40 a 80 m²), в масштабе
            size = "De 40 a 80 m²" if "De 40 a 80 m²" in locs else locs[0]
            items = PLANS[plan][size]
            figs = []
            for nn, mid in items:
                oc, om = MODEL[mid]
                figs += [(info(oc, oc["models"].index(om)), "")] * nn
            mini = stage(figs, person=False, maxh=150, cls="mq-line-plan mq-line-mini", link=False)
            names = ", ".join(f'<a href="{x_["url"]}">{esc(x_["name"] if k == 0 else x_["name"][0].lower() + x_["name"][1:])}</a>' for k, x_ in enumerate(sols))
            cards += (f'<div class="mq-use mq-use-v"><span class="mq-use-st">{mini}</span>'
                      f'<b class="mq-use-t">{names}</b><span class="mq-use-p">{esc(where)}</span>'
                      f'<span class="mq-use-eq">Ejemplo, local {esc(size.lower() if size.startswith("De ") else "de " + size.lower())}: {esc(plan_text(items))}</span>'
                      f'<span class="mq-tags"><span class="mq-use-k">De esta gama:</span>{chips}</span></div>')
        who = section(head("Para quién.", "Los modelos de esta gama que proponemos para cada negocio, en nuestros equipos orientativos.")
                      + f'<div class="mq-uses">{cards}</div>', "mq-soft")
    feats = section(head("Detalles de la gama.", "La máquina, de cerca.") + features_html(cid), "", "detalles")
    pay = section(head("Pantalla y pago." if cid in ("w", "wd") else "Pago y control.", "Para autoservicio sin personal o para tu lavandería propia.")
                  + screens_html(cid) + pay_remote_html(cid), "mq-soft", "pago")
    grid = section(head("Todos los modelos.", famname + ".") + f'<div class="mq-cards">{"".join(card(c, m) for m in c["models"])}</div>', "", "modelos")
    faq = [(f"¿Qué capacidades hay en {famname.lower()}?", f"{', '.join(m['load'] for m in c['models'])}. Modelos {', '.join(m['model'] for m in c['models'])}."),
           ("¿Cuánto cuestan?", "Depende del modelo y de la cantidad. Te enviamos el precio por WhatsApp con el presupuesto."),
           ("¿Cuánto tardan en llegar?", "Si están en almacén, salen en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses."),
           ("¿Qué garantía tienen?", "3 años. Los dos primeros, garantía completa con reparación por nuestro técnico. El tercero cubre las piezas. Cada máquina pasa 48 horas de prueba de carga tras el montaje."),
           ("¿Cuánto miden?", "Desde " + f'{xs_[0]["w"]} × {xs_[0]["dp"]} × {xs_[0]["h"]} mm ({xs_[0]["model"]}) hasta {xs_[-1]["w"]} × {xs_[-1]["dp"]} × {xs_[-1]["h"]} mm ({xs_[-1]["model"]}), ancho por fondo por alto.')]
    final = final_cta(f"¿Qué {SHORT[cid] if cid != 'wd' else 'columna'} encaja en tu local?",
                      "Cuéntanos los metros y las tomas de agua, luz y gas. Te proponemos modelo, cantidad y precio.",
                      quiz_btn("Pedir precio", c["biz"], f"Quiero precio de {famname.lower()}.", lg=True, ev="quiz_family_final", cls="btn-white"),
                      f"Hola, quiero precio de {famname.lower()} LamaLux.")
    vid = real_videos() if cid == "w" else ""
    body = (f'<main class="page mq mq-fam">' + hero + cmp_ + vid + search_links(cid) + who + feats + pay + grid + section(trust_html(cid), "", "garantia")
            + faq_block(faq, cid=cid, what=famname.lower()) + guides_block(cid) + final + "</main>")
    items = {"@context": "https://schema.org", "@type": "ItemList", "name": famname, "numberOfItems": n, "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "url": CONFIG["SITE_URL"] + x["url"], "name": f'LamaLux {x["model"]}'} for k, x in enumerate(xs_)]}
    title = f"{famname} de {rng}: {n} modelos | LamaLux"
    desc = FAM_DESC[cid]
    write_page(c["url"], title, desc, body, [crumbs_ld(cr), items, faq_ld(faq)], og=f"{IMG}{cid}-side@2x.webp", priority="0.9")


# ------------------------------------------------------------------ хаб
PICK_BIZ = [("autoservicio", "Lavandería autoservicio", "Lavandería autoservicio"), ("alojamiento", "Hostel o apartahotel", "Hostel o apartamentos"),
            ("alojamiento", "Residencia de estudiantes", "Residencia de estudiantes"), ("hotel", "Hotel o restaurante", "Hotel o restaurante"),
            ("tintoreria", "Tintorería", "Tintorería")]


def build_hub():
    cr = [("Inicio", "/"), ("Máquinas", "/maquinas/")]
    total = sum(len(c["models"]) for c in CATS)
    caps = []
    for c in CATS:
        x = info(c, 0)
        x["url"] = c["url"]
        caps.append((x, f'<b>{esc(c["card"])}</b><span>{c["range"]}</span><span class="mq-fig-h">{len(c["models"])} modelos</span>'))
    hero = (f'<section class="mq-hhero"><div class="wrap">{crumbs_html(cr)}'
            f'<div class="mq-hhead"><h1 class="mq-h1"><span class="mq-code mq-code-f">Máquinas de lavandería industrial</span><span class="sr">: </span><span class="mq-kind">{total} modelos en 4 gamas</span></h1>'
            f'<div><p class="mq-answer">Lavadoras y secadoras industriales para empresas y negocios: lavadoras soft mount de 13 a 45 kg, secadoras de 13 a 33 kg, '
            f'secadoras dobles y columnas. Lavadoras automáticas, con programas que creas y editas, para autoservicio con monedero o para tu lavandería propia.</p>'
            f'<div class="mq-cta">{quiz_btn("Pedir precio", "", "Quiero precio de maquinaria LamaLux.", lg=True, ev="quiz_hub")}'
            f'<a class="btn btn-line btn-lg" href="#elegir">Elegir por negocio</a></div></div></div>'
            f'<div class="mq-stage-dark">{stage(caps, maxh=340, cls="mq-line-hub", eager=True)}'
            f'<p class="mq-note mq-note-d">El modelo más pequeño de cada gama, a escala, con las medidas de la ficha técnica. Toca una gama para ver todos sus modelos.</p></div></div></section>')

    # быстрый подбор по задаче: PLANS ядра
    sizes = list(PLANS["autoservicio"].keys())
    bchips = "".join(f'<button type="button" class="mq-chip" data-plan="{p}" data-biz="{esc(b)}" aria-pressed="{"true" if k == 0 else "false"}">{esc(lab)}</button>'
                     for k, (p, b, lab) in enumerate(PICK_BIZ))
    schips = "".join(f'<button type="button" class="mq-chip" data-size="{esc(s)}" aria-pressed="{"true" if s == sizes[1] else "false"}">{esc(s)}</button>' for s in sizes)
    panels = ""
    for p in PLANS:
        for s in sizes:
            items = PLANS[p][s]
            figs, lis = [], ""
            for nn, mid in items:
                c, m = MODEL[mid]
                x = info(c, c["models"].index(m))
                figs += [(x, "")] * nn
                lis += f'<li><a href="{m["url"]}"><b>{nn} ×</b> {esc(c["single"].lower())} {m["load"]} <span>{mid}</span></a></li>'
            biz0 = next(b for pp, b, _ in PICK_BIZ if pp == p)
            hid = "" if (p == "autoservicio" and s == sizes[1]) else " hidden"
            panels += (f'<div class="mq-plan" data-plan="{p}" data-size="{esc(s)}"{hid}>'
                       f'{stage(figs, person=True, maxh=210, cls="mq-line-plan", link=False)}'
                       f'<div class="mq-plan-tx"><ul>{lis}</ul>'
                       f'{quiz_btn("Pedir precio de este equipo", biz0, "Quiero precio de este equipo: " + plan_text(items) + ".", equip=items, lg=True, ev="quiz_hub_pick")}'
                       f'</div></div>')
    pick = section(
        head("Elige por negocio.", "Un equipo orientativo de partida según tu negocio y los metros del local. Lo ajustamos contigo.")
        + f'<div class="mq-pick"><div class="mq-pick-c"><p class="mq-pick-l">Tu negocio</p><div class="mq-chips" role="group" aria-label="Tu negocio">{bchips}</div>'
        f'<p class="mq-pick-l">Metros del local</p><div class="mq-chips" role="group" aria-label="Metros del local">{schips}</div></div>'
        f'<div class="mq-pick-o" aria-live="polite">{panels}</div></div>', "mq-soft", "elegir")

    # все модели по гамам
    groups = ""
    for c in CATS:
        groups += (f'<div class="mq-grp"><div class="mq-grp-h"><h3 class="mq-h3"><a href="{c["url"]}">{esc(FAM[c["id"]][2])}</a></h3>'
                   f'<p>{esc(FAM[c["id"]][3])}</p><a class="link" href="{c["url"]}">Ver la gama y comparar</a></div>'
                   f'<div class="mq-cards">{"".join(card(c, m) for m in c["models"])}</div></div>')
    allm = section(head("Todos los modelos.", "Cifras de la ficha técnica del fabricante.") + groups, "", "modelos")
    faq = [("¿Qué máquinas vende LamaLux?", "Lavadoras industriales soft mount de 13 a 45 kg, secadoras de 13 a 33 kg, secadoras dobles de 2 × 13 a 2 × 27 kg y columnas lavadora y secadora de 13 + 13 a 27 + 27 kg."),
           ("¿Sirven para autoservicio?", "Sí. Todas funcionan en autoservicio con monedero o en lavandería propia (OPL). Aceptan monedas, fichas, QR, tarjeta y app o pago a distancia."),
           ("¿Cuánto cuestan?", "Depende del modelo y de la cantidad. Te enviamos el precio por WhatsApp con el presupuesto."),
           ("¿Qué garantía tienen?", "3 años. Los dos primeros, garantía completa con reparación por nuestro técnico. El tercero cubre las piezas. Cada máquina pasa 48 horas de prueba de carga tras el montaje."),
           ("¿Cuánto tardan en llegar?", "Si están en almacén, salen en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses.")]
    final = final_cta("¿No sabes qué equipo necesitas?", "Cuéntanos tu negocio y los metros del local. Te proponemos máquinas y precio.",
                      quiz_btn("Pedir precio", "", "Quiero precio de maquinaria LamaLux.", lg=True, ev="quiz_hub_final", cls="btn-white"),
                      "Hola, quiero precio de lavadoras y secadoras LamaLux. Mi negocio es:")
    body = f'<main class="page mq mq-hub">' + hero + real_videos() + pick + search_links() + allm + section(trust_html("w"), "", "garantia") + faq_block(faq, cid="w", what="tu equipo") + final + "</main>"
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Máquinas LamaLux", "numberOfItems": total, "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "url": CONFIG["SITE_URL"] + m["url"], "name": f'LamaLux {m["model"]}'}
        for k, (c, m) in enumerate((c, m) for c in CATS for m in c["models"])]}
    write_page("/maquinas/", "Máquinas de lavandería industrial: 21 modelos | LamaLux",
               "Lavadoras industriales para empresas: soft mount de 13 a 45 kg, secadoras, secadoras dobles y columnas. 21 modelos con ficha técnica. Precio por WhatsApp.",
               body, [crumbs_ld(cr), ld, faq_ld(faq)], og=f"{IMG}w-side@2x.webp", priority="0.9")


# ------------------------------------------------------------------ посадочные под коммерческие кластеры (semantica.md, раздел 4)
URL_COIN, URL_GAS, URL_CAP = "/maquinas/lavadoras-con-monedero/", "/maquinas/secadoras-industriales-a-gas/", "/maquinas/por-capacidad/"
CAP_W = [12, 15, 20, 25, 30]   # что ищут (keywords.csv), лавадоры
CAP_D = [15, 20, 25, 30]       # что ищут, секадоры
PAY_PH = [("w-panel", "w", "Lavadora: monedero y pulsador"), ("ui-pago", "w", "Pantalla de pago de la lavadora"),
          ("dd-centro", "dd", "Secadora doble: un monedero por tambor"), ("wd-centro", "wd", "Columna: pago de cada máquina")]


def cap_anchor(kind, kg):
    return f"{URL_CAP}#{kind}-{kg}-kg"


def near(cid, kg):
    """Ближайшие реальные модели к запрошенному весу: (ниже, выше) или одна, если вес вне линейки."""
    c = CAT[cid]
    lo = [m for m in c["models"] if m["kg"] <= kg]
    hi = [m for m in c["models"] if m["kg"] >= kg]
    out = ([lo[-1]] if lo else []) + ([hi[0]] if hi and (not lo or hi[0] is not lo[-1]) else [])
    return [info(c, c["models"].index(m)) for m in out]


def ld_items(name, xs_):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "numberOfItems": len(xs_), "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "url": CONFIG["SITE_URL"] + x["url"], "name": f'LamaLux {x["model"]}'} for k, x in enumerate(xs_)]}


def all_info(cids):
    return [info(CAT[cid], k) for cid in cids for k in range(len(CAT[cid]["models"]))]


def land_head(cr, kind, title, answer, btn, visual, link2=("", "")):
    l2 = f'<a class="btn btn-line btn-lg" href="{link2[0]}">{link2[1]}</a>' if link2[0] else ""
    return (f'<section class="mq-fhero"><div class="wrap">{crumbs_html(cr)}'
            f'<div class="mq-fhead"><h1 class="mq-h1"><span class="mq-code mq-code-f">{title}</span><span class="sr">: </span><span class="mq-kind">{kind}</span></h1>'
            f'<div><p class="mq-answer">{answer}</p><div class="mq-cta">{btn}{l2}</div></div></div>{visual}</div></section>')


def build_coin():
    cr = [("Inicio", "/"), ("Máquinas", "/maquinas/"), ("Con monedero", URL_COIN)]
    xs_ = all_info(["w", "ds", "dd", "wd"])
    btn = quiz_btn("Pedir precio", "Lavandería autoservicio", "Quiero precio de lavadoras y secadoras con monedero.", lg=True, ev="quiz_coin")
    tiles = "".join(f'<a class="mq-coin-t" href="{CAT[cid]["url"]}"><span class="mq-coin-ph{" is-scr" if stem.startswith("ui-") else ""}">{pic(stem, lab, "(max-width: 760px) 50vw, 280px").replace(" loading=" + chr(34) + "lazy" + chr(34), "")}</span>'
                    f'<span class="mq-coin-l">{esc(lab)}</span></a>' for stem, cid, lab in PAY_PH)
    hero = land_head(cr, "Para lavandería autoservicio o automática", "Lavadoras y secadoras con monedero",
                     "Todas las máquinas LamaLux funcionan en autoservicio con monedero o en lavandería propia (OPL). "
                     "El monedero de las lavadoras admite hasta 12 tipos de monedas o fichas, y además se puede pagar con QR, tarjeta o app. "
                     "21 modelos, de 13 a 45 kg.", btn, f'<div class="mq-coin-grid">{tiles}</div>'
                     f'<p class="mq-note">Monederos y paneles de pago de las máquinas LamaLux. La pantalla de pago, del catálogo del fabricante.</p>', ("#modelos", "Ver modelos"))
    ways = [("Monedas", "El monedero de la lavadora se programa: hasta 12 tipos de monedas o fichas."),
            ("Fichas", "El mismo monedero acepta fichas propias de tu lavandería."),
            ("QR y tarjeta", "Pago sin efectivo, con QR o con tarjeta."),
            ("App", "El cliente ve qué máquina está libre, reserva y paga desde el móvil.")]
    wl = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in ways)
    pay = section(head("Formas de pago.", "Monedas, fichas, QR, tarjeta o app: el cliente elige y tú no necesitas personal en la tienda.")
                  + f'<div class="mq-ways"><figure class="mq-scr mq-ways-scr"><span class="mq-scr-f">{pic("ui-pago", "Pantalla de pago de la lavadora", "(max-width: 760px) 92vw, 520px")}</span>'
                  f'<figcaption><span>Pantalla de pago del sistema de control, del catálogo del fabricante (en inglés; trae 16 idiomas).</span></figcaption></figure>'
                  f'<ul class="mq-ways-l">{wl}</ul></div>', "mq-soft", "pago")
    steps = [("ui-programas", "Elige el programa", "En la pantalla táctil de la lavadora. Los programas los creas y editas tú."),
             ("ui-pago", "Paga", "Con monedas, fichas, QR, tarjeta o app. La pantalla muestra el importe y lo pagado."),
             ("w-puerta", "Lava o seca", "La máquina hace el ciclo pagado. En la secadora doble, cada tambor va con su pago."),
             (None, "Tú controlas los precios", "Desde el móvil: estado de cada máquina, alertas, precios y programas, sin ir a la tienda.")]
    sl = ""
    for k, (stem, a, b) in enumerate(steps):
        ph = (f'<span class="mq-how-ph{" is-scr" if stem and stem.startswith("ui-") else ""}">{pic(stem, a, "(max-width: 760px) 92vw, 280px")}</span>' if stem else
              '<span class="mq-how-ph mq-board" aria-hidden="true">' + "".join(
                  f'<span class="mq-board-m"><img src="{xs_src(cid)}" alt="" width="40" height="63" loading="lazy"><i class="{cl}">{st}</i></span>'
                  for cid, st, cl in (("w", "Libre", "ok"), ("w", "En uso", "on"), ("ds", "Libre", "ok"), ("dd", "Mantenimiento", "mt"))) + "</span>")
        sl += f'<li>{ph}<span class="mq-step-n">{k + 1}</span><b>{a}</b><span>{b}</span></li>'
    how = section(head("Cómo funciona una lavadora de monedas.", "Cuatro pasos, sin personal en la tienda.")
                  + f'<ol class="mq-how">{sl}</ol><p class="mq-note">Paso 4: ilustración de los estados que ves en el control a distancia (libre, en uso, mantenimiento).</p>', "", "como-funciona")
    groups = ""
    gtxt = {"w": "Lavadoras con monedero programable: hasta 12 tipos de monedas o fichas, QR, tarjeta y app.",
            "ds": "Secadoras de monedas: monedas, fichas, QR, tarjeta o pago a distancia.",
            "dd": "Secadoras dobles: cada tambor con su pago y su programa.",
            "wd": "Columnas: lavadora y secadora, cada una con su control y su pago."}
    for c in CATS:
        groups += (f'<div class="mq-grp"><div class="mq-grp-h"><h3 class="mq-h3"><a href="{c["url"]}">{esc(FAM[c["id"]][2])}</a></h3>'
                   f'<p>{gtxt[c["id"]]}</p><a class="link" href="{c["url"]}">Ver la gama y comparar</a></div>'
                   f'<div class="mq-cards">{"".join(card(c, m) for m in c["models"])}</div></div>')
    capl = "".join(f'<a class="mq-chip" href="{cap_anchor("lavadora", kg)}">Lavadora {kg} kg</a>' for kg in CAP_W[1:]) + \
           "".join(f'<a class="mq-chip" href="{cap_anchor("secadora", kg)}">Secadora {kg} kg</a>' for kg in CAP_D[:2])
    models = section(head("Modelos con monedero.", "Los 21 modelos LamaLux. Cifras de la ficha técnica del fabricante.")
                     + f'<div class="mq-capq"><b>¿Buscas una capacidad concreta?</b><div class="mq-chips">{capl}</div></div>' + groups, "", "modelos")
    faq = [("¿Cómo funciona una lavadora de monedas?", "El cliente elige el programa, paga con monedas, fichas, QR, tarjeta o app y la máquina hace el ciclo. Tú cambias precios y programas desde el móvil."),
           ("¿Cuántos tipos de monedas acepta el monedero?", "El monedero de las lavadoras LamaLux se programa para hasta 12 tipos de monedas o fichas."),
           ("¿Se puede pagar sin monedas?", "Sí: con QR, tarjeta o app. Las secadoras aceptan monedas, fichas, QR, tarjeta o pago a distancia."),
           ("¿Las secadoras también llevan monedero?", "Sí. En la secadora doble cada tambor tiene su pago, y en la columna cada máquina tiene el suyo."),
           ("¿Puedo cambiar el precio del lavado?", "Sí, desde el control a distancia: precios, programas y duración de los ciclos, sin ir a la tienda."),
           ("¿Cuánto cuesta una lavadora con monedero?", "Depende del modelo y de la cantidad. Te enviamos el precio por WhatsApp con el presupuesto."),
           ("¿Sirven también sin monedero?", "Sí. Todas funcionan en autoservicio con monedero o en lavandería propia (OPL).")]
    final = final_cta("¿Cuántas máquinas con monedero necesitas?", "Cuéntanos los metros del local y el tipo de cliente. Te proponemos el equipo y el precio.",
                      quiz_btn("Pedir precio", "Lavandería autoservicio", "Quiero precio de lavadoras y secadoras con monedero.", lg=True, ev="quiz_coin_final", cls="btn-white"),
                      "Hola, quiero precio de lavadoras y secadoras con monedero LamaLux.")
    vid = real_videos("Así se ve en una lavandería real.",
                      "Lavadoras LamaLux en una lavandería Flander de Valencia, la red de la misma empresa que LamaLux.",
                      "En el recorrido vertical se ve también la caja de pago de la tienda, con tarjeta y monedas.")
    body = (f'<main class="page mq mq-land">' + hero + pay + vid + how + models + section(trust_html("w"), "", "garantia")
            + faq_block(faq, cid="w", what="las máquinas con monedero") + guides_block("w", ["sistemas-de-pago-lavanderia-autoservicio", "app-de-reservas-para-lavanderias",
                                                                                           "control-remoto-de-lavanderias", "como-montar-una-lavanderia-autoservicio"]) + final + "</main>")
    write_page(URL_COIN, "Lavadoras y secadoras industriales con monedero | LamaLux",
               "Lavadoras industriales con monedero de 13 a 45 kg y secadoras de monedas: monedas, fichas, QR, tarjeta y app. 21 modelos. Precio por WhatsApp.",
               body, [crumbs_ld(cr), ld_items("Máquinas LamaLux con monedero", xs_), faq_ld(faq)], og=f"{IMG}w-panel@2x.webp", priority="0.9")


def build_gas():
    cr = [("Inicio", "/"), ("Máquinas", "/maquinas/"), ("Secadoras a gas", URL_GAS)]
    xs_ = all_info(["ds", "dd", "wd"])
    ds = [x for x in xs_ if x["cid"] == "ds"]
    btn = quiz_btn("Pedir precio", "Lavandería autoservicio", "Quiero precio de secadoras industriales a gas.", lg=True, ev="quiz_gas")
    caps = [(x, f'<b>{x["model"]}</b><span>{x["load"]}</span><span class="mq-fig-h">{n2(x["d"]["gas_kgh"][x["i"]])} kg/h</span>') for x in ds]
    g0, g1 = min(S.SRC["DS"]["gas_kgh"]), max(S.SRC["DS"]["gas_kgh"])
    hero = land_head(cr, "15 modelos: secadoras, secadoras dobles y columnas", "Secadoras industriales a gas",
                     f'Todas las secadoras LamaLux tienen versión a gas, eléctrica o de vapor: secadoras de 13 a 33 kg, secadoras dobles de 2 × 13 a 2 × 27 kg '
                     f'y la secadora de las columnas. Toma de gas de {S.SRC["DS"]["gas_in"]} y consumo de {n2(g0)} a {n2(g1)} kg/h por tambor, según la ficha del fabricante.',
                     btn, f'<div class="mq-stage-dark">{stage(caps, maxh=340, cls="mq-line-fam", eager=True)}'
                     f'<p class="mq-note mq-note-d">Secadoras de 13 a 33 kg a escala, con su consumo de gas de la ficha técnica.</p></div>', ("#consumo", "Ver consumo de gas"))
    rows, grp = "", None
    for x in xs_:
        d, i, two = x["d"], x["i"], "2 × " if x["cid"] == "dd" else ""
        if x["cid"] != grp:
            rows += f'<tr class="mq-g"><th colspan="6" scope="colgroup">{esc(FAM[x["cid"]][2])}{" (secadora de arriba)" if x["cid"] == "wd" else ""}</th></tr>'
            grp = x["cid"]
        rows += (f'<tr><th scope="row"><a href="{x["url"]}">{x["model"]}</a></th><td data-l="Carga">{x["load"]}</td><td data-l="Consumo de gas">{two}{n2(d["gas_kgh"][i])} kg/h</td>'
                 f'<td data-l="Potencia térmica">{two}{fmtn(d["btu"][i]) if d["btu"][i] >= 10000 else d["btu"][i]} BTU/h</td>'
                 f'<td data-l="Caudal de aire">{two}{fmtn(d["air_m3h"][i])} m³/h</td><td data-l="Salida de aire">{two}{d["exhaust_mm"]} mm</td></tr>')
    table = section(head("Consumo de gas por modelo.", "Datos de la ficha técnica del fabricante, tal cual: consumo en kg/h y potencia térmica en BTU/h.")
                    + f'<div class="mq-cmp-w"><table class="mq-cmp-t mq-gas-t"><thead><tr><th scope="col">Modelo</th><th scope="col">Carga</th><th scope="col">Consumo de gas</th>'
                    f'<th scope="col">Potencia térmica</th><th scope="col">Caudal de aire</th><th scope="col">Salida de aire</th></tr></thead><tbody>{rows}</tbody></table></div>'
                    f'<p class="mq-small">En la secadora doble, «2 ×» indica las cifras de cada tambor. Entrada de gas de {S.SRC["DS"]["gas_in"]} en todos los modelos.</p>', "mq-soft", "consumo")
    ex = info(CAT["ds"], 3)
    inst = "".join(f'<li>{ico(k)}<b>{esc(t)}</b><span>{esc(v)}</span></li>' for k, t, v in install(ex))
    req = section(head("Qué necesita el local.", f'Ejemplo con la {ex["model"]}. Cada modelo tiene sus cifras en su ficha.')
                  + f'<div class="mq-spec"><div class="mq-inst"><h3 class="mq-h3">{ex["model"]}, {ex["load"]}</h3>{install_svg(ex)}'
                  f'<p class="mq-note">Esquema orientativo, visto de lado. La posición real de cada toma puede variar.</p><ul>{inst}</ul></div>'
                  f'<div class="mq-gas-side"><h3 class="mq-h3">¿Gas o electricidad?</h3>'
                  f'<p>Las mismas secadoras existen en versión eléctrica: de {n2(min(S.SRC["DS"]["heat_kw"]))} a {n2(max(S.SRC["DS"]["heat_kw"]))} kW de calefacción en las secadoras '
                  f'y de {n2(min(S.SRC["DD"]["heat_kw"]))} a {n2(max(S.SRC["DD"]["heat_kw"]))} kW por tambor en las dobles. También de vapor.</p>'
                  f'<p>¿Qué gas tienes en el local? Dínoslo y te confirmamos la versión de secadora para tu instalación.</p>'
                  + "".join(f'<a class="link" href="/guias/{s}/">{esc(GUIDES[s]["title"])}</a>' for s in ("secadora-industrial-de-gas-o-electrica", "requisitos-de-instalacion-secadora-industrial") if s in GUIDES)
                  + '</div></div>', "", "instalacion")
    feats = section(head("Por qué estas secadoras.", "La máquina, de cerca.")
                    + features_html("ds", skip=("ds-panel",)),
                    "mq-soft", "detalles")
    models = ""
    for cid in ("ds", "dd", "wd"):
        c = CAT[cid]
        models += (f'<div class="mq-grp"><div class="mq-grp-h"><h3 class="mq-h3"><a href="{c["url"]}">{esc(FAM[cid][2])}</a></h3>'
                   f'<p>{"Gas, electricidad o vapor." if cid != "wd" else "Secadora arriba: gas o electricidad."}</p></div>'
                   f'<div class="mq-cards">{"".join(card(c, m) for m in c["models"])}</div></div>')
    models = section(head("Modelos a gas.", "Secadoras, secadoras dobles y columnas.")
                     + f'<div class="mq-capq"><b>¿Buscas una capacidad concreta?</b><div class="mq-chips">'
                     + "".join(f'<a class="mq-chip" href="{cap_anchor("secadora", kg)}">Secadora {kg} kg</a>' for kg in CAP_D) + '</div></div>' + models, "", "modelos")
    faq = [("¿Cuánto gas consume una secadora industrial?", f'Según la ficha del fabricante, de {n2(g0)} a {n2(g1)} kg/h en las secadoras LamaLux de 13 a 33 kg. En la secadora doble, la cifra es por tambor.'),
           ("¿Qué toma de gas necesita?", f'Entrada de gas de {S.SRC["DS"]["gas_in"]} y salida de aire de {S.SRC["DS"]["exhaust_mm"]} mm. La instalación de gas la hace un instalador autorizado.'),
           ("¿Funcionan con gas natural, butano o propano?", "Dinos qué gas tienes en el local y te confirmamos la versión de secadora para tu instalación."),
           ("¿Qué secadoras a gas tiene LamaLux?", "Secadoras de 13, 16, 19, 22, 27 y 33 kg, secadoras dobles de 2 × 13 a 2 × 27 kg y columnas lavadora y secadora de 13 + 13 a 27 + 27 kg."),
           ("¿Hay versión eléctrica?", f'Sí. Las secadoras van a gas, eléctricas o de vapor. En eléctrico, de {n2(min(S.SRC["DS"]["heat_kw"]))} a {n2(max(S.SRC["DS"]["heat_kw"]))} kW de calefacción.'),
           ("¿Cuánto cuesta una secadora industrial a gas?", "Depende del modelo y de la cantidad. Te enviamos el precio por WhatsApp con el presupuesto.")]
    final = final_cta("¿Secadora a gas para tu local?", "Dinos qué gas tienes y cuántos kilos secas al día. Te proponemos modelo y precio.",
                      quiz_btn("Pedir precio", "Lavandería autoservicio", "Quiero precio de secadoras industriales a gas.", lg=True, ev="quiz_gas_final", cls="btn-white"),
                      "Hola, quiero precio de secadoras industriales a gas LamaLux.")
    body = (f'<main class="page mq mq-land">' + hero + table + req + feats + models + section(trust_html("ds"), "", "garantia")
            + faq_block(faq, cid="ds", what="las secadoras a gas") + guides_block("ds") + final + "</main>")
    write_page(URL_GAS, "Secadoras industriales a gas de 13 a 33 kg | LamaLux",
               f'Secadoras industriales de gas de 13 a 33 kg, dobles y columnas. Toma de {S.SRC["DS"]["gas_in"]}, consumo de {n2(g0)} a {n2(g1)} kg/h según la ficha. Precio por WhatsApp.',
               body, [crumbs_ld(cr), ld_items("Secadoras LamaLux a gas", xs_), faq_ld(faq)], og=f"{IMG}ds-side@2x.webp", priority="0.9")


def cap_rows(x):
    d, i = x["d"], x["i"]
    if x["cid"] == "w":
        r = [("Tambor", f'{d["vol_l"][i]} L'), ("Centrifugado", f'{d["spin_rpm"][i]} rpm'), ("Calefacción eléctrica", f'{n2(S.heat_total(d["heat_kw"][i]))} kW')]
    else:
        r = [("Tambor", f'{d["vol_l"][i]} L'), ("Consumo de gas", f'{n2(d["gas_kgh"][i])} kg/h'), ("Calefacción eléctrica", f'{n2(d["heat_kw"][i])} kW')]
    return [("Carga", x["load"])] + r + [("Medidas", f'{x["w"]} × {x["dp"]} × {x["h"]} mm'), ("Peso", f'{x["net"]} kg'), ("Suelo", f'{x["m2"]} m²')]


def build_capacity():
    cr = [("Inicio", "/"), ("Máquinas", "/maquinas/"), ("Por capacidad", URL_CAP)]
    btn = quiz_btn("Pedir consejo", "Lavandería autoservicio", "Quiero ayuda para elegir la capacidad de lavadoras y secadoras.", lg=True, ev="quiz_cap")
    # карта: ось 10–46 кг, реальные модели и искомые веса
    lo_, hi_ = 10, 46
    pos = lambda kg: f"{(kg - lo_) / (hi_ - lo_) * 100:.2f}%"

    def axis(cid, kind, wanted):
        dots = "".join(f'<a class="mq-ax-m" style="--x:{pos(m["kg"])}" href="{m["url"]}"><b>{m["kg"]}</b><span>{m["model"]}</span></a>' for m in CAT[cid]["models"])
        asks = "".join(f'<a class="mq-ax-q" style="--x:{pos(kg)}" href="#{kind}-{kg}-kg">{kg}</a>' for kg in wanted)
        return f'<div class="mq-ax"><span class="mq-ax-t">{"Lavadoras" if cid == "w" else "Secadoras"}</span><div class="mq-ax-l">{asks}{dots}</div></div>'
    ticks = "".join(f'<span style="--x:{pos(k)}">{k} kg</span>' for k in range(15, 46, 5))
    vis = (f'<div class="mq-axes">{axis("w", "lavadora", CAP_W)}{axis("ds", "secadora", CAP_D)}<div class="mq-ax-k" aria-hidden="true">{ticks}</div>'
           f'<p class="mq-note"><b class="mq-ax-legend"></b> Modelo LamaLux. <b class="mq-ax-legend q"></b> Capacidad que se busca a menudo: toca para ver los modelos más cercanos.</p></div>')
    hero = land_head(cr, "Lavadoras de 13 a 45 kg, secadoras de 13 a 33 kg", "Lavadoras y secadoras por capacidad",
                     "No hay un modelo para cada carga: hay 6 lavadoras y 6 secadoras. Si buscas 15, 20, 25 o 30 kg, aquí tienes los dos modelos más cercanos, "
                     "con sus cifras reales para comparar.", btn, vis, ("#lavadora-20-kg", "¿Buscas 20 kg?"))
    secs, faq, listed = "", [], []
    for kind, cid, wanted in (("lavadora", "w", CAP_W), ("secadora", "ds", CAP_D)):
        for kg in wanted:
            ns = near(cid, kg)
            listed += [x for x in ns if x not in listed]
            exact = any(x["kg"] == kg for x in ns)
            names = " y ".join(f'{x["model"]} ({x["load"]})' for x in ns)
            lead = (f'No hay {kind} LamaLux de {kg} kg. Las más cercanas: {names}.' if len(ns) > 1 else
                    f'No hay {kind} LamaLux de {kg} kg. La más cercana: {names}.')
            cols = ""
            for x in ns:
                rr = "".join(f"<tr><th scope='row'>{a}</th><td>{esc(b)}</td></tr>" for a, b in cap_rows(x))
                cols += (f'<div class="mq-capc"><a class="mq-capc-h" href="{x["url"]}"><b>{x["model"]}</b><span>{x["load"]}</span></a>'
                         f'<table class="mq-capc-t"><tbody>{rr}</tbody></table><a class="link" href="{x["url"]}">Ficha y medidas del {x["model"]}</a></div>')
            figs = stage([(x, f'<b>{x["model"]}</b><span>{x["load"]}</span>') for x in ns], person=True, maxh=200, cls="mq-line-cap", link=True)
            same = [mm for oc in CATS if oc["id"] in (("dd",) if cid == "ds" else ("wd",)) for mm in oc["models"] if mm["kg"] in {x["kg"] for x in ns}]
            also = (f'<p class="mq-small">Con la misma carga también hay: ' + ", ".join(f'<a class="link" href="{mm["url"]}">{mm["model"]} ({mm["load"]})</a>' for mm in same) + ".</p>") if same else ""
            secs += (f'<article class="mq-cap" id="{kind}-{kg}-kg"><div class="mq-cap-h"><h2 class="mq-h3">¿Buscas una {kind} industrial de {kg} kg?</h2><p>{esc(lead)}</p></div>'
                     f'<div class="mq-cap-g"><div class="mq-stage-dark mq-cap-st">{figs}</div><div class="mq-capcs">{cols}</div></div>{also}</article>')
            if kg in (15, 20, 30) or (kind == "lavadora" and kg == 25):
                faq.append((f"¿Hay {kind} industrial de {kg} kg?", lead + " Compara carga, tambor, medidas y peso para elegir."))
    faq += [("¿Qué capacidad de lavadora necesito?", "Depende de lo que laves y de cuántos clientes tengas. En autoservicio, lavadoras de 13 y 16 kg para el día a día y de 22 a 45 kg para edredones y alfombras."),
            ("¿Cuánto cuesta una lavadora industrial de 20 kg?", "No tenemos modelo de 20 kg; el precio del LX16-W o del LX22-W depende de la cantidad. Te lo enviamos por WhatsApp con el presupuesto.")]
    final = final_cta("¿No sabes qué capacidad elegir?", "Cuéntanos qué vas a lavar y cuántos clientes esperas. Te proponemos capacidades, número de máquinas y precio.",
                      quiz_btn("Pedir consejo", "Lavandería autoservicio", "Quiero ayuda para elegir la capacidad de lavadoras y secadoras.", lg=True, ev="quiz_cap_final", cls="btn-white"),
                      "Hola, ¿qué capacidad de lavadora y secadora me recomendáis? Mi negocio es:")
    body = (f'<main class="page mq mq-land">' + hero + section(secs, "mq-soft mq-caps", "capacidades") + section(trust_html("w"), "", "garantia")
            + faq_block(faq, cid="w", what="capacidades") + guides_block("w", ["que-capacidad-de-lavadora-industrial-elegir", "cuantas-lavadoras-y-secadoras-necesita-una-lavanderia"]) + final + "</main>")
    write_page(URL_CAP, "Lavadoras y secadoras industriales de 15, 20, 25 y 30 kg | LamaLux",
               "¿Buscas una lavadora o secadora industrial de 15, 20, 25 o 30 kg? Compara los modelos LamaLux más cercanos: carga, tambor, medidas y peso.",
               body, [crumbs_ld(cr), ld_items("Lavadoras y secadoras LamaLux por capacidad", listed), faq_ld(faq)], og=f"{IMG}w-side@2x.webp", priority="0.8")


def search_links(cid=None):
    """Блок «Buscar de otra forma»: на хабе и в семействах. Ведёт на три посадочные."""
    items = [(URL_COIN, "w-panel", "Con monedero", "Monedas, fichas, QR, tarjeta y app. Las 21 máquinas."),
             (URL_GAS, "ds-tambor", "Secadoras a gas", "Secadoras, dobles y columnas, con su consumo de gas."),
             (URL_CAP, "w-puerta", "Por capacidad", "¿15, 20, 25 o 30 kg? Los modelos más cercanos.")]
    if cid == "w":
        items = [items[0], items[2]]
    out = "".join(f'<a class="mq-sl" href="{u}"><span class="mq-sl-ph">{pic(st, "", "(max-width: 760px) 30vw, 160px")}</span>'
                  f'<span class="mq-sl-tx"><b>{t}</b><span>{d}</span></span></a>' for u, st, t, d in items)
    caps = ""
    if cid in ("w", "ds", "dd"):
        kind, wanted = ("lavadora", CAP_W[1:]) if cid == "w" else ("secadora", CAP_D)
        caps = (f'<div class="mq-capq"><b>¿Buscas {"una lavadora" if cid == "w" else "una secadora"} de {wanted[1]} kg?</b><div class="mq-chips">'
                + "".join(f'<a class="mq-chip" href="{cap_anchor(kind, kg)}">{kg} kg</a>' for kg in wanted) + "</div></div>")
    return section(head("Buscar de otra forma.") + caps + f'<div class="mq-sls">{out}</div>', "mq-soft", "buscar")


def build():
    build_hub()
    build_coin()
    build_gas()
    build_capacity()
    for c in CATS:
        build_family(c)
        for i in range(len(c["models"])):
            build_model(c, i)


def llms():
    url = CONFIG["SITE_URL"]
    out = ["## Máquinas por necesidad",
           f"- [Lavadoras y secadoras con monedero]({url}{URL_COIN}): monedas, fichas (hasta 12 tipos en lavadoras), QR, tarjeta y app; 21 modelos",
           f"- [Secadoras industriales a gas]({url}{URL_GAS}): secadoras de 13 a 33 kg, dobles y columnas; consumo de gas por modelo según la ficha",
           f"- [Lavadoras y secadoras por capacidad]({url}{URL_CAP}): 15, 20, 25 y 30 kg, con los modelos reales más cercanos", "",
           "## Modelos LamaLux"]
    for c in CATS:
        for i, m in enumerate(c["models"]):
            x = info(c, i)
            out.append(f'- [{KIND[c["id"]]} {m["model"]}]({url}{m["url"]}): {", ".join(f"{lbl} {v} {u}".strip() for v, u, lbl in plate(x))}; '
                       f'{x["w"]} × {x["dp"]} × {x["h"]} mm, {x["net"]} kg')
    return out + [""]
