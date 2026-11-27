"""Раздел «guias». Гиды /guias/: хаб и статьи из work/content/guides/*.json.

Контракт: src/sections/README.md. Все имена ядра (write_page, esc, CATS, S, ...) доступны как глобальные.

Формат статьи (JSON), всё кроме slug/category/title/answer необязательно:
  published, updated            даты ISO (в Article и в подписи)
  stats  [{v, u, l}]            плашки «Datos clave» (цифры только из specs/facts)
  sections [{h2, p, figure, list, steps, spec, table, p2, tool, note, quote}]
     figure: ключ FIGS (SVG по смыслу), tool: ключ TOOLS (мини-инструмент),
     spec: {cat, keys, models, cap} таблица прямо из specs.py, table: {cap, head, rows},
     quote: часть текста настоящего отзыва Google (GREVIEWS) для подтверждения практикой.
  faq [{q, a}], models [...], related [...], sources [{t, u}], quiz {label, biz, msg}
В тексте можно ставить ссылки [texto](/ruta/); коды моделей (LX13-W) превращаются в ссылки сами.
"""
import math
import re

DIRS = ["guias"]

SITE = CONFIG["SITE_URL"]
HUB = "/guias/"
MES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
NEW_SINCE = "2026-11-14"   # гиды, появившиеся в этой версии, получают метку «Nueva» в хабе

# 5 категорий ядра (GCATS): якорь, короткое описание и иконка (24×24, линия)
GD_CAT = {
    "Montar tu lavandería": ("montar", "Local, licencias, plazos, precios y números antes de abrir.",
                             '<path d="M3.5 9.5 5 4h14l1.5 5.5M4.5 9.5V20h15V9.5M3.5 9.5h17M9.5 20v-5.5h5V20"/>'),
    "Elegir máquinas": ("elegir", "Capacidad, centrifugado, gas o electricidad, columnas y secadoras dobles.",
                        '<rect x="5" y="2.8" width="14" height="18.4" rx="2"/><path d="M5 7h14"/><circle cx="12" cy="13.8" r="4.2"/><circle cx="8" cy="5" r=".6"/>'),
    "Instalación y uso": ("instalacion", "Tomas, potencia, programas, detergente y mantenimiento.",
                          '<path d="M14.6 6.4a4 4 0 0 0-5.3 5.3L3.5 17.5l3 3 5.8-5.8a4 4 0 0 0 5.3-5.3l-2.4 2.4-2.3-.6-.6-2.3z"/>'),
    "Pago y gestión": ("gestion", "Cómo cobra la lavandería y cómo la controlas a distancia.",
                       '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3 9.5h18M6.5 14.5h4"/>'),
    "Por tipo de negocio": ("negocio", "Hostels, residencias, hoteles, restaurantes y tintorerías.",
                            '<path d="M4 21V6l8-3 8 3v15M9.5 21v-4h5v4M8 8.5h1.5M14.5 8.5H16M8 12.5h1.5M14.5 12.5H16"/>'),
}


def gd_icon(cat, cls="gd-ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{GD_CAT[cat][2]}</svg>'


def gd_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MES[int(m) - 1]} de {y}"


def gd_plain(g):
    """Весь читаемый текст статьи: для подсчёта слов и поиска в хабе."""
    parts = [g["answer"]]
    for s in g["sections"]:
        parts += [s["h2"], *s.get("p", []), *s.get("list", []), *s.get("p2", []), s.get("note", "")]
        parts += [f'{x.get("t", "")} {x.get("d", "")}' for x in s.get("steps", [])]
    parts += [f'{f["q"]} {f["a"]}' for f in g.get("faq", [])]
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", " ".join(parts))


def gd_mins(g):
    return max(2, round(len(gd_plain(g).split()) / 190))


# ------------------------------------------------------------------ текст: ссылки и модели
MD = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
MODEL_RE = re.compile(r"\bLX\d{2}-(?:WD|DS|DD|W)\b")
GD_LINKS = []   # (страница, ссылка): проверяются в конце сборки


def gd_models(t, seen):
    def rep(m):
        k = m.group(0)
        if seen is None or k in seen or k not in MODEL:
            return k
        seen.add(k)
        return f'<a href="{MODEL[k][1]["url"]}">{k}</a>'
    return MODEL_RE.sub(rep, t)


UNIT = re.compile(r"(\d) (kg/h|kg|kW|kWh|rpm|mm|m²|m³/h|G|L|€|%|h|años|meses|°)(?=[\s.,;:)]|$)")


def gd_inline(s, seen=None):
    s = UNIT.sub("\\1\u00a0\\2", s)
    out, pos = [], 0
    for m in MD.finditer(s):
        out.append(gd_models(esc(s[pos:m.start()]), seen))
        t, u = m.group(1), m.group(2)
        ext = u.startswith("http")
        if not ext:
            GD_LINKS.append(u)
        out.append(f'<a href="{esc(u)}"' + (' target="_blank" rel="noopener"' if ext else "") + f">{esc(t)}</a>")
        pos = m.end()
    out.append(gd_models(esc(s[pos:]), seen))
    return "".join(out)


# ------------------------------------------------------------------ цифры машин (только specs)
def gd_models_num():
    out = {}
    for c in S.ORDER:
        d = S.SRC[c.upper()]
        for i, m in enumerate(d["model"]):
            w, dd, h = S.dims(c, i)
            e = {"c": c, "kg": d["kg"][i], "w": w, "d": dd, "h": h, "url": MODEL[m][1]["url"], "load": MODEL[m][1]["load"]}
            if c in ("w", "wd"):
                e.update(spin=d["spin_rpm"][i], g=d["g"][i], heat=S.heat_total(d["heat_kw"][i]), motor=d["motor_kw"][i])
            if c == "w":
                e.update(dia=d["drum_d"][i])
            if c in ("ds", "dd"):
                e.update(heat=d["heat_kw"][i], motor=d["motor_kw"][i], fan=d["fan_kw"][i], gas=d["gas_kgh"][i])
            if c == "wd":
                e.update(dheat=d["d_heat_kw"][i], dmotor=d["d_motor_kw"][i], dfan=d["d_fan_kw"][i])
            out[m] = e
    return out


NUM = gd_models_num()


def fx(v, dec=None):
    """Число по-испански: 2,2; 10,5; 1.675 (группы только с 10.000, как в specs.py)."""
    return S.num(v, "es", dec)


GD_KEYS = {"load": "Carga", "vol": "Volumen", "dia": "Diámetro del tambor", "spin": "Centrifugado", "g": "Factor G", "motor": "Motor",
           "heat": "Calefacción eléctrica", "inv": "Variador", "fan": "Ventilador", "gas": "Consumo de gas", "btu": "Potencia térmica",
           "air": "Caudal de aire", "water": "Entrada de agua", "drain": "Desagüe", "gasin": "Entrada de gas", "exh": "Salida de aire",
           "size": "Medidas an × fo × al", "net": "Peso neto"}


def gd_spec(sp):
    c = sp["cat"]
    ms = S.models(c)
    idx = [ms.index(m) for m in sp.get("models", ms)]
    rows, r, gg = S.rows(c, "es"), S.T["es"]["r"], S.T["es"]["g"]
    cols = []
    for k in sp["keys"]:
        grp = None
        if ":" in k:
            gk, k = k.split(":")
            grp = gg[gk]
        for G, L, vals in rows:
            if L == r[k] and (grp is None or G == grp):
                cols.append((GD_KEYS[k] + (f" ({grp.lower()})" if grp else ""), vals))
                break
        else:
            raise KeyError(f"{c}:{k}")
    head = '<tr><th scope="col">Modelo</th>' + "".join(f'<th scope="col">{esc(h)}</th>' for h, _ in cols) + "</tr>"
    body = "".join(f'<tr><th scope="row"><a href="{MODEL[ms[i]][1]["url"]}">{ms[i]}</a></th>' + "".join(f"<td>{esc(v[i])}</td>" for _, v in cols) + "</tr>" for i in idx)
    cap = sp.get("cap") or f'{S.T["es"]["cat"][c][0]} LamaLux'
    return (f'<div class="gd-tbl"><p class="gd-tcap" aria-hidden="true">{esc(cap)}<span>Ficha técnica LamaLux</span></p>'
            f'<div class="gd-tw" tabindex="0" role="region" aria-label="{esc(cap)}"><table class="gd-t"><caption class="sr">{esc(cap)}</caption>'
            f"<thead>{head}</thead><tbody>{body}</tbody></table></div></div>")


def gd_table(t, seen):
    head = "<tr>" + "".join(f'<th scope="col">{esc(h)}</th>' for h in t["head"]) + "</tr>"
    body = "".join("<tr>" + "".join((f'<th scope="row">{gd_inline(x, seen)}</th>' if k == 0 else f'<td data-l="{esc(t["head"][k])}">{gd_inline(x, seen)}</td>') for k, x in enumerate(row)) + "</tr>" for row in t["rows"])
    src = f'<span>{gd_inline(t["src"])}</span>' if t.get("src") else ""
    return (f'<div class="gd-tbl"><p class="gd-tcap" aria-hidden="true">{esc(t["cap"])}{src}</p>'
            f'<div class="gd-tw" tabindex="0" role="region" aria-label="{esc(t["cap"])}"><table class="gd-t gd-t-wrap"><caption class="sr">{esc(t["cap"])}</caption>'
            f"<thead>{head}</thead><tbody>{body}</tbody></table></div></div>")


# ------------------------------------------------------------------ иллюстрации (SVG, тушь + свет барабана)
def svg(vb, title, desc, inner, cls=""):
    k = len(GD_FIGN)
    GD_FIGN.append(1)
    return (f'<svg class="gd-svg {cls}" viewBox="{vb}" role="img" aria-labelledby="gdf{k}t gdf{k}d"><title id="gdf{k}t">{esc(title)}</title>'
            f'<desc id="gdf{k}d">{esc(desc)}</desc>{inner}</svg>')


GD_FIGN = []
HATCH = ('<defs><pattern id="gdHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<line x1="0" y1="0" x2="0" y2="8" class="hatch"/></pattern>'
         '<marker id="gdArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" class="arr"/></marker></defs>')


def spring(x, y0, y1, n=5, w=9):
    step = (y1 - y0) / (n * 2)
    d = f"M{x} {y0}"
    for k in range(n * 2):
        d += f" L{x + (w if k % 2 == 0 else -w)} {y0 + step * (k + 1) - step / 2:.1f}"
    return f'<path d="{d} L{x} {y1}" class="spring"/>'


def fig_softhard():
    hard = ('<text x="22" y="34" class="hd">Hard mount</text>'
            '<rect x="56" y="74" width="168" height="150" rx="10" class="body"/><rect x="64" y="82" width="152" height="16" rx="4" class="pnl"/>'
            '<circle cx="140" cy="158" r="44" class="ln"/><circle cx="140" cy="158" r="31" class="ln2"/>'
            '<rect x="36" y="224" width="208" height="42" class="conc"/><rect x="36" y="224" width="208" height="42" fill="url(#gdHatch)"/>'
            '<path d="M76 214v38M204 214v38" class="bolt"/><rect x="69" y="210" width="14" height="8" class="nut"/><rect x="197" y="210" width="14" height="8" class="nut"/>'
            '<path d="M14 266h252" class="floor"/>'
            '<path d="M96 276l7 9 7-9 7 9 7-9M156 276l7 9 7-9 7 9 7-9" class="vib"/>'
            '<text x="140" y="312" class="t2" text-anchor="middle">Anclada a una bancada</text>')
    soft = ('<text x="302" y="34" class="hd">Soft mount</text>'
            '<rect x="336" y="74" width="168" height="184" rx="10" class="body"/><rect x="344" y="82" width="152" height="16" rx="4" class="pnl"/>'
            '<rect x="358" y="110" width="124" height="98" rx="14" class="tub"/><circle cx="420" cy="158" r="38" class="ln"/><circle cx="420" cy="158" r="27" class="ln2"/>'
            + spring(380, 208, 246) + spring(460, 208, 246) +
            '<path d="M362 246h116" class="ln2"/><rect x="346" y="258" width="18" height="8" class="nut"/><rect x="476" y="258" width="18" height="8" class="nut"/>'
            '<path d="M294 266h252" class="floor"/>'
            '<text x="420" y="234" class="t4" text-anchor="middle">muelles</text>'
            '<text x="420" y="312" class="t2" text-anchor="middle">Suspensión dentro, sin bancada</text>')
    return svg("0 0 560 330", "Hard mount frente a soft mount",
               "A la izquierda, lavadora rígida anclada con pernos a una bancada de hormigón. A la derecha, lavadora soft mount: el tambor cuelga de muelles y amortiguadores dentro de la máquina, que se apoya directamente en el suelo.",
               HATCH + '<path d="M280 18v290" class="sep"/>' + hard + soft)


def fig_gforce():
    dots = "".join(f'<circle cx="{170 + 104 * math.cos(k / 36 * 6.2832):.1f}" cy="{168 + 104 * math.sin(k / 36 * 6.2832):.1f}" r="3.2" class="hole"/>' for k in range(36))
    drops = "".join(f'<path d="M{170 + 132 * math.cos(a):.1f} {168 + 132 * math.sin(a):.1f} L{170 + 160 * math.cos(a):.1f} {168 + 160 * math.sin(a):.1f}" class="drop" marker-end="url(#gdArr)"/>'
                    for a in [k * math.pi / 4 + .35 for k in range(8)])
    inner = (HATCH + '<g class="spin">' + dots + '</g>'
             '<circle cx="170" cy="168" r="120" class="ln"/><circle cx="170" cy="168" r="112" class="cloth"/>' + drops +
             '<path d="M170 168 L85.1 252.9" class="lnw"/><circle cx="170" cy="168" r="5" class="dot"/>'
             '<text x="112" y="200" class="t">r</text>'
             '<path d="M126 104 A62 62 0 0 1 214 104" class="lnw" marker-end="url(#gdArr)"/><text x="170" y="96" class="t" text-anchor="middle">rpm</text>'
             '<text x="340" y="64" class="hd">Factor G</text>'
             '<text x="340" y="104" class="t2">La ropa se aprieta</text><text x="340" y="128" class="t2">contra el tambor y el</text><text x="340" y="152" class="t2">agua sale por los</text><text x="340" y="176" class="t2">agujeros.</text>'
             '<text x="340" y="232" class="big">G = ω² · r / g</text>'
             '<text x="340" y="264" class="t3">ω: giro, en rad/s</text><text x="340" y="286" class="t3">r: radio, D / 2</text><text x="340" y="308" class="t3">g: 9,81 m/s²</text>')
    return svg("0 0 560 330", "Qué es el factor G", "Tambor visto de frente girando: la ropa se pega a la pared y el agua sale por los agujeros. El factor G es igual a omega al cuadrado por el radio, dividido por la gravedad.", inner)


def fig_gaselec():
    inner = (HATCH +
             '<rect x="150" y="40" width="250" height="270" rx="12" class="body"/>'
             '<rect x="178" y="56" width="194" height="52" rx="8" class="heat"/>'
             # llama, resistencia, vapor
             '<path d="M214 98c-12-6-10-20 0-30 1 8 6 10 8 4 7 8 8 20-8 26z" class="flame"/>'
             '<path d="M254 70v6l8 4-16 6 16 6-16 6 8 4v4" class="coil"/>'
             '<path d="M300 98c-6-6 6-10 0-16s6-10 0-16M316 98c-6-6 6-10 0-16s6-10 0-16M332 98c-6-6 6-10 0-16s6-10 0-16" class="steam"/>'
             '<circle cx="275" cy="196" r="74" class="ln"/><circle cx="275" cy="196" r="62" class="ln2"/>'
             '<path d="M275 122v-8M349 196h8M275 270v8M201 196h-8" class="ln2"/>'
             '<path d="M226 160a60 60 0 0 1 72-26" class="lnw" marker-end="url(#gdArr)"/><path d="M324 232a60 60 0 0 1-72 26" class="lnw" marker-end="url(#gdArr)"/>'
             '<rect x="196" y="282" width="120" height="12" rx="3" class="filter"/>'
             '<circle cx="364" cy="288" r="16" class="ln"/><path d="M364 274v28M350 288h28" class="ln2"/>'
             '<path d="M380 288H500" class="duct"/><path d="M500 288h40" class="lnw" marker-end="url(#gdArr)"/>'
             '<path d="M20 82h150" class="lnw" marker-end="url(#gdArr)"/>'
             '<text x="20" y="70" class="t2">Aire del local</text>'
             '<text x="410" y="78" class="t">Calor</text><text x="410" y="100" class="t3">gas, resistencia</text><text x="410" y="120" class="t3">o vapor</text>'
             '<text x="410" y="184" class="t">Giro inverso</text><text x="410" y="206" class="t3">la ropa no se enreda</text>'
             '<text x="196" y="326" class="t3">filtro de pelusa</text>'
             '<text x="420" y="272" class="t">Salida Ø 200 mm</text><text x="420" y="312" class="t3">al exterior</text>')
    return svg("0 0 560 340", "Cómo calienta y saca el aire una secadora",
               "El aire del local entra, se calienta con un quemador de gas, una resistencia eléctrica o vapor, pasa por el tambor con giro inverso, atraviesa el filtro de pelusa y el ventilador lo saca al exterior por un conducto de 200 mm.",
               inner)


def fig_plan():
    """Planta orientativa con el conjunto «De 40 a 80 m²» (PLANS): 4 × LX13-W, 1 × LX22-W, 3 × LX16-DD. A escala: 1 m = 50 px."""
    k = .048
    X0, Y0, L, A = 20, 40, 10000, 6000
    W = lambda mm: mm * k  # noqa: E731
    out = [HATCH, f'<rect x="{X0}" y="{Y0}" width="{W(L)}" height="{W(A)}" class="room"/>']
    # escaparate y puerta (lado izquierdo = calle)
    out.append(f'<path d="M{X0} {Y0 + 20}v{W(A) - 40}" class="glass"/><path d="M{X0} {Y0 + W(A) / 2 - 24}v48" class="door"/>')
    out.append(f'<path d="M{X0} {Y0 + W(A) / 2 + 24} A48 48 0 0 0 {X0 + 48} {Y0 + W(A) / 2 - 24}" class="ln2"/>')
    # lavadoras en la pared de arriba
    x = X0 + W(2200)
    for mid in ["LX13-W"] * 4 + ["LX22-W"]:
        n = NUM[mid]
        out.append(f'<rect x="{x:.1f}" y="{Y0 + 4}" width="{W(n["w"]):.1f}" height="{W(n["d"]):.1f}" rx="3" class="m-w"/>'
                   f'<circle cx="{x + W(n["w"]) / 2:.1f}" cy="{Y0 + 4 + W(n["d"]) * .58:.1f}" r="{W(n["w"]) * .28:.1f}" class="ln2"/>')
        x += W(n["w"]) + W(120)
    wx1 = x
    # desagüe y agua detrás de las lavadoras
    out.append(f'<path d="M{X0 + W(2100)} {Y0 + 2}H{wx1 + 20}V{Y0 - 14}" class="pipe"/>')
    # secadoras dobles en la pared de abajo + conducto de aire
    x = X0 + W(4600)
    for _ in range(3):
        n = NUM["LX16-DD"]
        y = Y0 + W(A) - 4 - W(n["d"])
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{W(n["w"]):.1f}" height="{W(n["d"]):.1f}" rx="3" class="m-d"/>'
                   f'<circle cx="{x + W(n["w"]) / 2:.1f}" cy="{y + W(n["d"]) * .42:.1f}" r="{W(n["w"]) * .3:.1f}" class="ln2"/>')
        x += W(n["w"]) + W(120)
    out.append(f'<path d="M{X0 + W(4800)} {Y0 + W(A) - 2}H{X0 + W(L) + 18}" class="duct2"/>')
    # mesa de plegar, pago, banco, cuadro
    out.append(f'<rect x="{X0 + W(4300)}" y="{Y0 + W(2600)}" width="{W(2600)}" height="{W(800)}" rx="4" class="furn"/>')
    out.append(f'<rect x="{X0 + W(700)}" y="{Y0 + 6}" width="{W(600)}" height="{W(450)}" rx="3" class="pay"/>')
    out.append(f'<rect x="{X0 + W(400)}" y="{Y0 + W(A) - 4 - W(500)}" width="{W(2400)}" height="{W(500)}" rx="3" class="furn"/>')
    out.append(f'<rect x="{X0 + W(L) - 4 - W(300)}" y="{Y0 + W(800)}" width="{W(300)}" height="{W(700)}" class="elec"/>')
    # cotas
    yb = Y0 + W(A) + 22
    out.append(f'<path d="M{X0} {yb}H{X0 + W(L)}" class="dim" marker-start="url(#gdArr)" marker-end="url(#gdArr)"/><text x="{X0 + W(L) / 2}" y="{yb + 22}" class="t3" text-anchor="middle">10 m</text>')
    out.append(f'<path d="M{X0 + W(L) + 24} {Y0}V{Y0 + W(A)}" class="dim" marker-start="url(#gdArr)" marker-end="url(#gdArr)"/><text x="{X0 + W(L) + 32}" y="{Y0 + W(A) / 2 + 6}" class="t3">6 m</text>')
    # rótulos
    out.append(f'<text x="{X0 + W(2200)}" y="{Y0 - 20}" class="t3">desagüe y agua</text>')
    out.append(f'<text x="{X0 + W(4300) + W(1300)}" y="{Y0 + W(2600) + W(400) + 6}" class="t3" text-anchor="middle">mesa de doblar</text>')
    out.append(f'<text x="{X0 + W(L) - 10}" y="{Y0 + W(A) - 70}" class="t3" text-anchor="end">salida de aire</text>')
    out.append(f'<text x="{X0 + 14}" y="{Y0 + W(A) / 2 + 52}" class="t3">entrada</text>')
    legend = ('<g transform="translate(20 392)"><rect width="18" height="18" rx="3" class="m-w"/><text x="26" y="15" class="t3">lavadora</text>'
              '<rect x="120" width="18" height="18" rx="3" class="m-d"/><text x="146" y="15" class="t3">secadora doble</text>'
              '<rect x="290" width="18" height="18" rx="3" class="pay"/><text x="316" y="15" class="t3">pago</text>'
              '<rect x="376" width="18" height="18" rx="3" class="elec"/><text x="402" y="15" class="t3">cuadro eléctrico</text></g>')
    return svg("0 0 560 420", "Planta orientativa de una lavandería autoservicio de 60 m²",
               "Local de 10 por 6 metros. En la pared de arriba, cuatro lavadoras LX13-W y una LX22-W con el agua y el desagüe detrás. Enfrente, tres secadoras dobles LX16-DD con su conducto de aire hasta la fachada. En el centro, mesa de doblar; junto a la entrada, el punto de pago y un banco.",
               "".join(out) + legend, "gd-plan")


def gd_machine_front(c, x, floor, k, mid, show_h=True, extra=""):
    n = NUM[mid]
    w, h = n["w"] * k, n["h"] * k
    y = floor - h
    s = f'<g class="mach" data-h="{n["h"]}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" class="body"/>'
    if c == "w":
        r = NUM[mid]["dia"] * k / 2
        s += f'<rect x="{x + 4:.1f}" y="{y + 4:.1f}" width="{w - 8:.1f}" height="{h * .1:.1f}" rx="3" class="pnl"/>'
        s += f'<circle cx="{x + w / 2:.1f}" cy="{y + h * .56:.1f}" r="{r:.1f}" class="ln"/>'
    elif c == "ds":
        s += f'<circle cx="{x + w / 2:.1f}" cy="{y + h * .45:.1f}" r="{w * .36:.1f}" class="ln"/>'
    elif c == "dd":
        s += f'<circle cx="{x + w / 2:.1f}" cy="{y + h * .25:.1f}" r="{w * .3:.1f}" class="ln"/><circle cx="{x + w / 2:.1f}" cy="{y + h * .72:.1f}" r="{w * .3:.1f}" class="ln"/>'
    elif c == "wd":
        s += f'<circle cx="{x + w / 2:.1f}" cy="{y + h * .24:.1f}" r="{w * .3:.1f}" class="ln"/><path d="M{x:.1f} {y + h * .47:.1f}h{w:.1f}" class="ln2"/><circle cx="{x + w / 2:.1f}" cy="{y + h * .72:.1f}" r="{w * .3:.1f}" class="ln"/>'
    if show_h:
        s += f'<text x="{x + w / 2:.1f}" y="{y - 10:.1f}" class="t3" text-anchor="middle">{fx(n["h"])}</text>'
    return s + extra + "</g>", w


def fig_stack():
    k, floor, x = .112, 300, 20
    out = [HATCH]
    for mid in ["LX13-DS", "LX13-DD", "LX27-DD", "LX13-WD", "LX27-WD"]:
        c = NUM[mid]["c"]
        g, w = gd_machine_front(c, x, floor, k, mid)
        out.append(g + f'<text x="{x + w / 2:.1f}" y="{floor + 26}" class="t" text-anchor="middle">{mid}</text>')
        x += w + 16
    out.append(f'<path d="M10 {floor}H550" class="floor"/>')
    out.append(f'<g class="ceil" data-k="{k}" data-floor="{floor}"><path d="M10 {floor - 2500 * k:.1f}H550" class="ceil-l"/>'
               f'<text x="14" y="{floor - 2500 * k - 8:.1f}" class="t3">techo: <tspan class="ceil-v">2500</tspan> mm</text></g>')
    return svg("0 0 560 340", "Alturas de secadoras, secadoras dobles y columnas, a escala",
               "Cinco máquinas dibujadas a la misma escala: LX13-DS de 1675 mm, LX13-DD de 2005 mm, LX27-DD de 2225 mm, LX13-WD de 2165 mm y LX27-WD de 2315 mm de alto.",
               "".join(out), "gd-stack")


def fig_lineup():
    gap = 12
    k = (524 - gap * 5) / sum(NUM[m]["w"] for m in S.models("w"))
    floor, x = 270, 18
    out = [HATCH]
    for mid in S.models("w"):
        g, w = gd_machine_front("w", x, floor, k, mid)
        out.append(g + f'<text x="{x + w / 2:.1f}" y="{floor + 28}" class="t" text-anchor="middle">{NUM[mid]["kg"]} kg</text>')
        x += w + gap
    out.append(f'<path d="M8 {floor}H552" class="floor"/>')
    return svg("0 0 560 310", "Las seis lavadoras LamaLux a escala",
               "De izquierda a derecha, LX13-W, LX16-W, LX22-W, LX27-W, LX35-W y LX45-W dibujadas a la misma escala, con el círculo del tambor según su diámetro. La altura va de 1365 a 1719 mm.",
               "".join(out))


def fig_dosing():
    jug = lambda x: (f'<path d="M{x} 300v-62a8 8 0 0 1 8-8h30l10 10v60z" class="jug"/><rect x="{x + 12}" y="222" width="14" height="8" class="nut"/>')  # noqa: E731
    inner = (HATCH +
             '<path d="M196 78a30 30 0 0 1 52-28 36 36 0 0 1 66 8 24 24 0 0 1 6 47H200a28 28 0 0 1-4-27z" class="cloud"/>'
             '<text x="258" y="90" class="t" text-anchor="middle">1</text>'
             + jug(24) + jug(78) +
             '<rect x="168" y="196" width="104" height="70" rx="10" class="heat"/><text x="220" y="238" class="t" text-anchor="middle">2</text>'
             '<path d="M72 240C110 240 120 230 168 230M126 252C140 252 150 246 168 246" class="tube"/>'
             '<rect x="352" y="150" width="84" height="150" rx="6" class="body"/><circle cx="394" cy="236" r="26" class="ln"/>'
             '<rect x="456" y="150" width="84" height="150" rx="6" class="body"/><circle cx="498" cy="236" r="26" class="ln"/>'
             '<rect x="372" y="134" width="44" height="22" rx="4" class="mod"/><text x="394" y="150" class="t3" text-anchor="middle">3</text>'
             '<path d="M272 222C312 222 320 196 352 196M272 250C330 250 400 320 456 280" class="tube"/>'
             '<path d="M232 196V120" class="sig" marker-end="url(#gdArr)"/><path d="M394 132C394 90 360 76 318 76" class="sig" marker-end="url(#gdArr)"/>'
             '<text x="20" y="324" class="t3">4. Bidones</text><text x="168" y="290" class="t3">2. Módulo principal</text>'
             '<text x="352" y="324" class="t3">Lavadoras con módulo externo (3)</text><text x="330" y="38" class="t3">1. Software en la nube</text>')
    return svg("0 0 560 340", "Partes del sistema de dosificación de detergente líquido",
               "El software en la nube da las órdenes; el módulo principal toma el detergente de los bidones y lo dosifica a cada lavadora; el módulo externo de cada máquina envía sus señales al software.",
               inner)


def fig_cycle(uv=False):
    base, k = 250, .19
    bars = [("Lavado", 32, "32 rpm"), ("Centrifugado medio", 420, "420 rpm"), ("Centrifugado alto", 1000, "800 a 1000 rpm")]
    out = [HATCH, f'<path d="M30 {base}H540" class="floor"/>']
    for i, (lab, v, t) in enumerate(bars):
        x = 40 + i * 170
        h = max(v * k, 5)
        out.append(f'<rect x="{x}" y="{base - h:.1f}" width="140" height="{h:.1f}" rx="6" class="bar{i}"/>')
        out.append(f'<text x="{x}" y="{base - h - 12:.1f}" class="t">{t}</text><text x="{x}" y="{base + 26}" class="t3">{lab}</text>')
    if uv:
        out.append(f'<rect x="40" y="{base + 44}" width="480" height="22" rx="11" class="uv"/><text x="54" y="{base + 60}" class="t3 dark">2 lámparas UV encendidas en todo el ciclo</text>')
    else:
        out.append(f'<text x="40" y="{base + 56}" class="t3">Alto: 1000 rpm en LX13-W y LX16-W, 900 rpm en LX22-W y LX27-W,</text>'
                   f'<text x="40" y="{base + 76}" class="t3">800 rpm en LX35-W y LX45-W</text>')
    return svg("0 0 560 330", "Velocidades del tambor en un ciclo", "Lavado a 32 rpm, centrifugado medio a 420 rpm y centrifugado alto de 800 a 1000 rpm según el modelo." + (" Las dos lámparas UV funcionan durante todas las fases." if uv else ""),
               "".join(out))


def fig_uv():
    return fig_cycle(uv=True)


# HTML-схемы (лучше читаются на телефоне, чем мелкий текст в SVG)
def fig_journey():
    steps = [("Llega o reserva", "Mira en la app qué máquina está libre y la reserva.", '<path d="M12 21s7-6.3 7-12a7 7 0 0 0-14 0c0 5.7 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>'),
             ("Elige máquina", "Lavadora según la carga: de 13 a 45 kg.", '<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="13.5" r="4"/><path d="M5 7h14"/>'),
             ("Paga", "Monedas, fichas, QR, tarjeta, monedero digital o app.", '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h4"/>'),
             ("Lava", "El programa hace el lavado y el centrifugado.", '<circle cx="12" cy="12" r="8"/><path d="M8.5 13.5c1.5 1.5 5.5 1.5 7 0"/>'),
             ("Seca", "Secadora o tambor de una secadora doble.", '<path d="M12 4c4 4 4 8 0 16M8 6c3 3 3 6 0 12M16 6c3 3 3 6 0 12"/>'),
             ("Recoge", "Aviso en el móvil al terminar si usa la app.", '<path d="M5 12l4 4 10-10"/>')]
    li = "".join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg><b>{t}</b><span>{d}</span></li>' for t, d, ic in steps)
    return f'<ol class="gd-journey">{li}</ol>'


def fig_payments():
    ms = [("Monedas", "Hasta 12 tipos de monedas o fichas en el monedero.", '<circle cx="9" cy="12" r="5.5"/><path d="M14 7.2a5.5 5.5 0 0 1 0 9.6"/>'),
          ("Fichas", "Para bonos, promociones o cuotas.", '<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="3.5"/>'),
          ("QR", "El cliente escanea y paga desde el móvil.", '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 18h2v2h-2zM14 18h2"/>'),
          ("Tarjeta", "Pago sin efectivo en la máquina.", '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/>'),
          ("Monedero digital", "Saldo en el móvil del cliente.", '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10 18.5h4"/>'),
          ("App", "Ve qué máquina está libre, reserva y paga.", '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M9.5 9.5l2 2 3.5-3.5"/>')]
    li = "".join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg><b>{t}</b><span>{d}</span></li>' for t, d, ic in ms)
    return f'<ul class="gd-pay">{li}</ul>'


def fig_states():
    st = [("libre", "Libre", "Lavadora 1"), ("uso", "En uso", "Lavadora 2"), ("uso", "En uso", "Secadora 3"), ("mant", "Mantenimiento", "Lavadora 4")]
    li = "".join(f'<li class="{c}"><span>{m}</span><b>{t}</b></li>' for c, t, m in st)
    return (f'<div class="gd-states"><ul>{li}</ul><p class="gd-alert"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 2 20h20zM12 10v4M12 17v.5"/></svg>'
            f'<span>Alerta: falta de detergente en la tienda 2</span></p></div>')


FIGS = {  # ключ: (рендер, подпись, html?)
    "softhard": (fig_softhard, "Hard mount: la base absorbe la vibración. Soft mount: la suspensión va dentro de la máquina."),
    "gforce": (fig_gforce, "El factor G compara la fuerza del centrifugado con la gravedad. Depende de las vueltas y del diámetro del tambor."),
    "gaselec": (fig_gaselec, "Solo cambia la fuente de calor. El recorrido del aire y la salida de 200 mm son iguales en las tres versiones."),
    "plan": (fig_plan, "Ejemplo a escala con nuestro conjunto orientativo de 40 a 80 m²: 4 × LX13-W, 1 × LX22-W y 3 × LX16-DD. Las separaciones reales las fija tu instalador."),
    "stack": (fig_stack, "A escala, en milímetros. Mueve la altura de tu techo en la herramienta de abajo."),
    "lineup": (fig_lineup, "A escala. El círculo es el diámetro real del tambor: de 635 a 890 mm."),
    "dosing": (fig_dosing, "Las cuatro partes del sistema según el catálogo LamaLux."),
    "cycle": (fig_cycle, "Velocidades del tambor de las lavadoras LamaLux, de la ficha técnica."),
    "uv": (fig_uv, "Las lámparas no se apagan al pasar del lavado al centrifugado."),
    "journey": (fig_journey, "El recorrido del cliente en una lavandería autoservicio sin personal."),
    "payments": (fig_payments, "Formas de pago que admiten las máquinas LamaLux. Puedes combinarlas."),
    "states": (fig_states, "Esquema de lo que ves en el control a distancia: estado de cada máquina y alertas."),
}
HTML_FIGS = {"journey", "payments", "states"}


# ------------------------------------------------------------------ мини-инструменты (HTML сразу с ответом, JS оживляет)
def opt_models(cats, sel=None, flt=None):
    out = ""
    for c in cats:
        out += f'<optgroup label="{CAT[c]["name"]}">'
        for m in S.models(c):
            if flt and not flt(m):
                continue
            out += f'<option value="{m}"{" selected" if m == sel else ""}>{m}, {NUM[m]["load"]}</option>'
        out += "</optgroup>"
    return out


def field(id_, label, val, mn, mx, step, unit=""):
    return (f'<div class="gd-f"><label for="{id_}">{label}</label><div class="gd-fi"><input id="{id_}" type="range" min="{mn}" max="{mx}" step="{step}" value="{val}">'
            f'<input type="number" min="{mn}" max="{mx}" step="{step}" value="{val}" aria-label="{label}" data-for="{id_}">{f"<span>{unit}</span>" if unit else ""}</div></div>')


def tool_box(name, title, sub, inputs, out, note=""):
    return (f'<div class="gd-tool" data-gd-tool="{name}"><div class="gd-tool-in"><p class="gd-tool-k">Herramienta</p><h3>{title}</h3><p class="gd-tool-sub">{sub}</p>{inputs}</div>'
            f'<div class="gd-tool-out" aria-live="polite">{out}{f"<p class=gd-tool-note>{note}</p>" if note else ""}</div></div>')


def tool_gcalc():
    g0 = (2 * math.pi * 1000 / 60) ** 2 * .3175 / 9.81
    pres = [("LX13-W y LX16-W", 635, 1000, 363), ("LX22-W y LX27-W", 740, 900, 343), ("LX45-W", 890, 800, 325)]
    chips = "".join(f'<button type="button" class="gd-chip" data-d="{d}" data-r="{r}" data-g="{gv}" aria-pressed="{"true" if k == 0 else "false"}">{t}</button>' for k, (t, d, r, gv) in enumerate(pres))
    ins = (f'<div class="gd-chips-row" role="group" aria-label="Cargar un modelo">{chips}</div>'
           + field("gcD", "Diámetro del tambor", 635, 400, 1000, 5, "mm") + field("gcR", "Centrifugado", 1000, 300, 1400, 10, "rpm")
           + '<p class="gd-formula">G = (2π × rpm / 60)² × (D / 2) / 9,81</p>')
    out = (f'<p class="gd-out-l">Factor G aproximado</p><p class="gd-big" data-o="g">{round(g0)}</p>'
           f'<p class="gd-out-s" data-o="ficha">Cálculo con el diámetro del tambor. El fabricante declara 363 para este modelo.</p>')
    return tool_box("gcalc", "Calcula el factor G", "Pon el diámetro y las vueltas de cualquier lavadora, también de otra marca.", ins, out,
                    "La fórmula da una aproximación: el fabricante mide en sus condiciones y su dato puede ser unos puntos mayor.")


def tool_fit():
    ins = (field("ftDoor", "Ancho libre de la puerta", 900, 600, 1600, 10, "mm") + field("ftH", "Altura libre del techo", 2500, 1800, 3500, 10, "mm"))
    rows = ""
    for c in S.ORDER:
        rows += f'<li class="gd-fit-h">{CAT[c]["name"]}</li>'
        for m in S.models(c):
            n = NUM[m]
            ok = n["w"] < 900 and n["h"] < 2500
            rows += (f'<li data-w="{n["w"]}" data-h="{n["h"]}" class="{"ok" if ok else "no"}"><a href="{n["url"]}">{m}</a>'
                     f'<span>{fx(n["w"])} × {fx(n["h"])} mm</span></li>')
    out = f'<p class="gd-out-l">Caben <b data-o="n">?</b> de 21 modelos</p><ul class="gd-fit">{rows}</ul>'
    return tool_box("fit", "¿Cabe en tu local?", "Compara el ancho de tu puerta y la altura del techo con las medidas de cada máquina, sin embalaje.", ins, out,
                    "Las máquinas pasan de frente por su ancho. Deja margen para la maniobra con el transpalé.")


def tool_kw():
    ins = (f'<div class="gd-f"><label for="kwM">Máquina</label><select id="kwM">{opt_models(["w", "ds"], "LX13-W")}</select></div>'
           + field("kwH", "Horas al día con la calefacción encendida", 4, 1, 16, 1, "h") + field("kwP", "Precio del kWh de tu factura", .15, .05, .40, .01, "€"))
    out = ('<p class="gd-out-l">Coste máximo de la calefacción</p><p class="gd-big" data-o="day">5,40 €</p><p class="gd-out-s">al día</p>'
           '<ul class="gd-kv"><li><span>Potencia de calefacción</span><b data-o="kw">9 kW</b></li><li><span>Consumo máximo</span><b data-o="kwh">36 kWh al día</b></li><li><span>En 30 días</span><b data-o="month">162 €</b></li></ul>')
    return tool_box("kw", "Calcula el gasto eléctrico", "kW de la ficha × horas × precio del kWh. Pon el precio que aparece en tu factura.", ins, out,
                    "Es un máximo: la resistencia no está encendida todo el ciclo. Las horas y el precio son valores de ejemplo.")


def tool_power():
    plans = PLANS["autoservicio"]
    chips = "".join(f'<button type="button" class="gd-chip" data-plan="{esc(k)}" aria-pressed="{"true" if i == 1 else "false"}">{esc(k)}</button>' for i, k in enumerate(plans))
    ids = sorted({mid for v in plans.values() for _, mid in v} | {"LX16-W", "LX27-W", "LX45-W", "LX13-DD", "LX22-DD", "LX27-DS", "LX33-DS", "LX13-WD"},
                 key=lambda m: (S.ORDER.index(NUM[m]["c"]), NUM[m]["kg"]))
    cnt = dict((m, n) for n, m in plans["De 40 a 80 m²"])
    rows = "".join(f'<li><label for="pw-{m}">{m} <small>{NUM[m]["load"]}</small></label><input id="pw-{m}" type="number" min="0" max="30" value="{cnt.get(m, 0)}" data-m="{m}"></li>' for m in ids)
    ins = (f'<div class="gd-chips-row" role="group" aria-label="Conjunto orientativo por superficie">{chips}</div><ul class="gd-cnt">{rows}</ul>'
           '<div class="gd-seg" role="radiogroup" aria-label="Calefacción de las secadoras"><span>Secadoras</span>'
           '<label><input type="radio" name="pwHeat" value="e" checked> eléctricas</label><label><input type="radio" name="pwHeat" value="g"> de gas</label></div>')
    out = ('<p class="gd-out-l">Potencia instalada</p><p class="gd-big" data-o="tot">0 kW</p>'
           '<ul class="gd-kv"><li><span>Lavadoras: calefacción y motor</span><b data-o="w">0 kW</b></li><li><span>Secadoras: calefacción, motor y ventilador</span><b data-o="d">0 kW</b></li></ul>')
    return tool_box("power", "Suma la potencia de tu equipo", "Elige un conjunto o pon tus máquinas. Sumamos los kW de placa de la ficha técnica.", ins, out,
                    "Es la suma de potencias, no la potencia a contratar: esa la calcula tu electricista con la simultaneidad real.")


def tool_rev():
    ins = (field("rvW", "Lavadoras", 6, 2, 20, 1) + field("rvU", "Lavados por máquina al día", 4, 1, 10, 1)
           + field("rvP", "Precio por lavado", 4.5, 2, 9, .5, "€") + field("rvS", "Precio por secado", 2, 1, 6, .5, "€") + field("rvD", "Clientes que también secan", 70, 0, 100, 5, "%"))
    out = ('<p class="gd-out-l">Facturación bruta estimada</p><p class="gd-big" data-o="m">4250 €</p><p class="gd-out-s">al mes, en 30 días</p>'
           '<p class="gd-formula on-u">lavadoras × lavados al día × 30 × (precio lavado + % que seca × precio secado)</p>')
    return tool_box("rev", "Calcula la facturación bruta", "La misma fórmula que la calculadora de la web. Cambia los valores por los de tu zona.", ins, out,
                    "Ingresos, no beneficio: resta alquiler, energía, química, mantenimiento e impuestos. Precios por defecto: media de la OCU para 10 kg (enero de 2026).")


def tool_plans(k0="autoservicio", s0="De 40 a 80 m²"):
    tabs = {"autoservicio": "Lavandería autoservicio", "alojamiento": "Hostel o residencia", "hotel": "Hotel o restaurante", "tintoreria": "Tintorería"}
    t1 = "".join(f'<button type="button" class="gd-chip" data-k="{k}" aria-pressed="{"true" if k == k0 else "false"}">{v}</button>' for k, v in tabs.items())
    t2 = "".join(f'<button type="button" class="gd-chip" data-s="{esc(s)}" aria-pressed="{"true" if s == s0 else "false"}">{esc(s)}</button>' for s in PLANS["autoservicio"])
    ins = (f'<p class="gd-f-l">Tu negocio</p><div class="gd-chips-row" role="group" aria-label="Tipo de negocio">{t1}</div>'
           f'<p class="gd-f-l">Superficie del local</p><div class="gd-chips-row" role="group" aria-label="Superficie">{t2}</div>')
    li = "".join(f'<li><img src="{xs(MODEL[m][0])}" alt="" width="32" height="50" loading="lazy"><b>{n} ×</b><span>{SHORT[MODEL[m][0]["id"]]} {MODEL[m][1]["load"]}<small>{m}</small></span></li>'
                 for n, m in PLANS[k0][s0])
    out = f'<p class="gd-out-l">Conjunto orientativo</p><ul class="gd-plan-l" data-o="list">{li}</ul><p class="gd-out-s" data-o="sum"></p>'
    return tool_box("plans", "Mira el equipo para tu local", "Conjuntos de partida de LamaLux por tipo de negocio y metros. Los ajustamos a cada local.", ins, out)


def tool_gasdec():
    qs = [("gq1", "¿El local tiene gas o puede tenerlo?"), ("gq2", "¿Puedes contratar mucha potencia eléctrica?"), ("gq3", "¿El edificio ya tiene caldera de vapor?")]
    ins = "".join(f'<fieldset class="gd-yn"><legend>{q}</legend><label><input type="radio" name="{i}" value="1"> Sí</label><label><input type="radio" name="{i}" value="0"> No</label>'
                  f'<label><input type="radio" name="{i}" value="" checked> No lo sé</label></fieldset>' for i, q in qs)
    out = ('<p class="gd-out-l">Lo que encaja</p><p class="gd-big sm" data-o="r">Responde las preguntas</p><p class="gd-out-s" data-o="why">'
           'Te diremos qué versión mirar primero. La decisión final depende de tus tarifas.</p>')
    return tool_box("gasdec", "¿Gas, eléctrica o vapor?", "Tres preguntas sobre tu local.", ins, out)


def tool_wall():
    ins = (f'<div class="gd-f"><label for="wlM">Máquina</label><select id="wlM">{opt_models(S.ORDER, "LX13-W")}</select></div>'
           + field("wlL", "Largo libre de la pared", 4500, 1000, 15000, 50, "mm") + field("wlG", "Separación entre máquinas", 50, 0, 300, 10, "mm"))
    out = ('<p class="gd-out-l">Caben en fila</p><p class="gd-big" data-o="n">5</p><p class="gd-out-s" data-o="s">LX13-W de 839 mm de ancho</p>')
    return tool_box("wall", "¿Cuántas caben en una pared?", "Ancho de la ficha técnica más la separación que te indique el instalador.", ins, out,
                    "La separación es un valor que eliges tú. Comprueba también el fondo y el paso libre por delante.")


TOOLS = {"gcalc": tool_gcalc, "fit": tool_fit, "kw": tool_kw, "power": tool_power, "rev": tool_rev, "plans": tool_plans, "gasdec": tool_gasdec, "wall": tool_wall}


# ------------------------------------------------------------------ фото сети Flander (ядро: FLANDER_PHOTOS, flander_img)
FL_ADDR = {"amado-granell": "Av. d'Amado Granell Mesado, 7", "valladolid": "Av. de Valladolid, 38", "portugal": "Avinguda de Portugal, 7", "tamarit": "Pl. Prof. Tamarit Olmos, 20"}
FL_POOL = ["fachada-amado-granell", "interior-tamarit", "fachada-portugal", "interior-valladolid", "entrada-tamarit", "pasillo-portugal", "fachada-valladolid", "escaparate-portugal"]
FL_NOTE = "Fotos de lavanderías Flander, de la misma empresa que LamaLux, publicadas en Google Maps. Muestran el local, no los modelos de este catálogo."


def fl_caption(name):
    return "Lavandería Flander, " + next(v for k, v in FL_ADDR.items() if k in name)


def gd_photos(names, used):
    figs = ""
    for n in names:
        m = FLANDER_PHOTOS[n]
        used.add(n)
        ar = m["w"] / m["h"]
        figs += (f'<figure style="flex:{ar:.3f} 1 0">{flander_img(n, f"(max-width:640px) {round(100 * ar / max(ar, 1))}vw, {round(440 * ar)}px")}'
                 f"<figcaption>{esc(fl_caption(n))}</figcaption></figure>")
    one = len(names) == 1
    cls = " one-v" if one and FLANDER_PHOTOS[names[0]]["orient"] == "v" else " one-h" if one else f" n{len(names)}"
    # ряд не выше ~400 px: ширина = сумма пропорций × 400 (у одиночного горизонтального фото кадр 16:9)
    sar = 16 / 9 if cls == " one-h" else sum(FLANDER_PHOTOS[n]["w"] / FLANDER_PHOTOS[n]["h"] for n in names)
    return (f'<div class="gd-ph{cls}"><div class="gd-ph-row" style="max-width:{round(sar * 400 + 10 * (len(names) - 1))}px">{figs}</div>'
            f'<p class="gd-ph-note">{FL_NOTE}</p></div>')


# ------------------------------------------------------------------ блоки статьи
def gd_quote(key):
    r = next((x for x in GREVIEWS if key in x["text"]), None)
    if not r:
        raise KeyError(f"нет отзыва с «{key}»")
    by = {p["address"]: p for p in POINTS}
    link = f' <a href="{esc(by[r["point"]]["maps_url"])}" target="_blank" rel="noopener">Ver en Google</a>' if r["point"] in by else ""
    return (f'<figure class="gd-quote"><p class="gd-quote-k">Reseña real en Google de una lavandería Flander, de la misma empresa que LamaLux</p>'
            f'{stars_svg(r["rating"])}<blockquote>{esc(r["text"])}</blockquote>'
            f'<figcaption><b>{esc(r["author"])}</b>, Lavandería Flander de {esc(r["point"])}.{link}</figcaption></figure>')


def gd_section(s, sid, seen, nfig):
    h = f'<section class="gd-sec" id="{sid}"><h2>{esc(s["h2"])}</h2>'
    h += "".join(f"<p>{gd_inline(p, seen)}</p>" for p in s.get("p", []))
    if s.get("figure"):
        f, cap = FIGS[s["figure"]]
        nfig[0] += 1
        cls = " gd-fig-html" if s["figure"] in HTML_FIGS else ""
        h += f'<figure class="gd-fig{cls}">{f()}<figcaption><b>Figura {nfig[0]}.</b> {gd_inline(s.get("fig_cap", cap))}</figcaption></figure>'
    if s.get("photos"):
        h += gd_photos(s["photos"], USED)
    if s.get("formula"):
        h += f'<p class="gd-eq">{gd_inline(s["formula"])}</p>'
    if s.get("big"):
        x = s["big"]
        h += f'<p class="gd-big-stat"><b>{esc(x["v"])}{f"<small>{esc(x.get("u", ""))}</small>" if x.get("u") else ""}</b><span>{gd_inline(x["l"])}</span></p>'
    if s.get("list"):
        h += '<ul class="gd-list">' + "".join(f"<li>{gd_inline(x, seen)}</li>" for x in s["list"]) + "</ul>"
    if s.get("steps"):
        h += '<ol class="gd-steps">' + "".join(f'<li><b>{gd_inline(x["t"], seen)}</b><span>{gd_inline(x["d"], seen)}</span></li>' for x in s["steps"]) + "</ol>"
    if s.get("spec"):
        h += gd_spec(s["spec"])
    if s.get("table"):
        h += gd_table(s["table"], seen)
    h += "".join(f"<p>{gd_inline(p, seen)}</p>" for p in s.get("p2", []))
    if s.get("tool"):
        h += TOOLS[s["tool"]](**s.get("tool_cfg", {}))
    if s.get("note"):
        h += f'<aside class="gd-note"><b>{esc(s.get("note_t", "A tener en cuenta"))}</b><p>{gd_inline(s["note"], seen)}</p></aside>'
    if s.get("quote"):
        h += gd_quote(s["quote"])
    return h + "</section>"


def gd_metric(m):
    n = NUM[m]
    if n["c"] in ("w", "wd"):
        return f'{n["spin"]} rpm, G {n["g"]}'
    return f'{fx(n["heat"], 1)} kW o {fx(n["gas"], 1)} kg/h de gas'


def gd_machines(models):
    fams = []
    for m in models:
        if m in MODEL and MODEL[m][0]["id"] not in fams:
            fams.append(MODEL[m][0]["id"])
    out = ""
    for c in fams:
        cat = CAT[c]
        ms = [m for m in models if m in MODEL and MODEL[m][0]["id"] == c]
        im = Image.open(OUT / cat["front"].lstrip("/"))
        li = "".join(f'<li><a href="{MODEL[m][1]["url"]}"><b>{m}</b><span>{MODEL[m][1]["load"]}</span><span class="gd-m2">{gd_metric(m)}</span></a></li>' for m in ms)
        out += (f'<article class="gd-fam"><a class="gd-fam-ph" href="{cat["url"]}" tabindex="-1" aria-hidden="true"><img src="{cat["front"]}" alt="" width="{im.width}" height="{im.height}" loading="lazy"></a>'
                f'<div><h3><a href="{cat["url"]}">{esc(cat["name"])}</a></h3><p>{esc(FAM[c][3])}</p><ul>{li}</ul></div></article>')
    return out


def gd_sources(g):
    base = [("Ficha técnica LamaLux: carga, tambor, centrifugado, potencias, medidas y peso", "/ficha-tecnica/"),
            ("Catálogo LamaLux en PDF", CONFIG["CATALOG_PDF"])]
    ext = [(s["t"], s["u"]) for s in g.get("sources", [])]
    li = "".join(f'<li><a href="{esc(u)}"' + (' target="_blank" rel="noopener"' if u.startswith("http") else "") + f">{esc(t)}</a></li>" for t, u in ext + base)
    return f'<ul class="gd-src">{li}</ul>'


MARK = LOGO.replace('viewBox="0 0 163 30"', 'viewBox="-1 -2 34 34"').replace('width="163" height="30"', 'width="34" height="34"').replace('aria-label="LamaLux"', 'aria-label="LamaLux" focusable="false"')


USED = set()   # фото Flander, уже показанные на текущей странице


def gd_au_photo(key):
    pool = [n for n in FL_POOL if n not in USED and n in FLANDER_PHOTOS]
    if not pool:
        return ""
    n = pool[sum(map(ord, key)) % len(pool)]
    return (f'<figure class="gd-au-ph">{flander_img(n, "(max-width:900px) 92vw, 260px")}'
            f'<figcaption>{esc(fl_caption(n))}. Foto de Google Maps.</figcaption></figure>')


def gd_author(g):
    pub, upd = g.get("published", "2026-11-13"), g.get("updated", NEW_SINCE)
    return (f'<section class="gd-author" id="sobre-esta-guia" aria-labelledby="gd-au"><div class="gd-au-logo">{MARK}</div><div>'
            f'<h2 id="gd-au">Quién responde</h2>'
            f'<p>Equipo técnico de LamaLux, marca de {esc(LEGAL["name"])} (CIF {LEGAL["cif"]}, {LEGAL["city"]}). La misma empresa está detrás de las '
            f'{NETWORK["points"]} lavanderías autoservicio Flander de Valencia. Un equipo con 15 años de experiencia te ayuda a elegir el equipo.</p>'
            f'{net_badge()}'
            f'<dl class="gd-dates"><div><dt>Publicada</dt><dd><time datetime="{pub}">{gd_date(pub)}</time></dd></div>'
            f'<div><dt>Actualizada</dt><dd><time datetime="{upd}">{gd_date(upd)}</time></dd></div></dl>'
            f'<p class="gd-how">Las cifras de máquinas salen de la ficha técnica del fabricante. Los datos de fuera llevan su fuente enlazada.</p>'
            f'<h3>Fuentes</h3>{gd_sources(g)}</div>{gd_au_photo(g["slug"])}</section>')


def gd_next(g):
    rel = [r for r in g.get("related", []) if r in GUIDES and r != g["slug"]]
    rel += [x["slug"] for x in GUIDES.values() if x["category"] == g["category"] and x["slug"] not in rel and x["slug"] != g["slug"]]
    items = [GUIDES[r] for r in rel[:3]]
    li = "".join(f'<li><a href="/guias/{x["slug"]}/"><span class="gd-nx-c">{gd_icon(x["category"])}{esc(x["category"])}</span>'
                 f'<b>{esc(x["title"])}</b><span class="gd-nx-m">{gd_mins(x)} min</span></a></li>' for x in items)
    return f'<section class="gd-next" aria-labelledby="gd-nx"><h2 id="gd-nx">Sigue leyendo</h2><ul>{li}</ul></section>'


def gd_cta(g):
    q = g.get("quiz") or {}
    label = q.get("label", "Pedir propuesta y precio")
    biz = q.get("biz", "Lavandería autoservicio")
    msg = q.get("msg", f'He leído la guía «{g["title"].strip("¿?")}».')
    title = q.get("title", "¿Te preparamos el equipo para tu local?")
    text = q.get("text", "Tres preguntas sobre tu negocio y te enviamos máquinas y precio. Sin compromiso.")
    return (f'<section class="gd-cta" aria-labelledby="gd-cta-h"><div class="gd-cta-in"><h2 id="gd-cta-h">{esc(title)}</h2><p>{esc(text)}</p>'
            f'<div class="gd-cta-row">{quiz_btn(label, biz, msg, ev="quiz_guia", lg=True, cls="btn-white")}'
            f'<a class="gd-tel" href="tel:{CONFIG["PHONE_TEL"]}" data-ev="call_guia">o llama al {CONFIG["PHONE"]}</a></div></div>'
            f'<svg class="gd-cta-ring" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="92"/><circle cx="100" cy="100" r="70"/><circle cx="100" cy="100" r="48"/></svg></section>')


# ------------------------------------------------------------------ статья
def gd_article_ld(g, url, faq, words):
    org = {"@type": "Organization", "@id": ORG["@id"], "name": "LamaLux", "legalName": LEGAL["name"], "url": SITE + "/", "logo": ORG["logo"]}
    fam = MODEL[g["models"][0]][0] if g.get("models") and g["models"][0] in MODEL else CAT["w"]
    art = {"@context": "https://schema.org", "@type": "Article", "@id": SITE + url + "#article", "headline": g["title"][:110],
           "description": g["description"], "inLanguage": "es-ES", "datePublished": g.get("published", "2026-11-13"),
           "dateModified": g.get("updated", NEW_SINCE), "author": org, "publisher": org, "articleSection": g["category"], "wordCount": words,
           "mainEntityOfPage": {"@type": "WebPage", "@id": SITE + url}, "image": SITE + fam["side"],
           "isPartOf": {"@type": "CollectionPage", "@id": SITE + HUB, "name": "Guías LamaLux"},
           "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".gd-h1", ".gd-answer p"]}}
    if g.get("models"):
        # SEO 19.11.2026: ссылка на товар по @id страницы модели, без второго Product в гиде
        # (Search Console считала такие Product недействительными сниппетами: у них нет offers)
        art["mentions"] = [{"@id": SITE + MODEL[m][1]["url"] + "#product", "name": f'{MODEL[m][0]["single"]} {MODEL[m][1]["load"]} {m}',
                            "url": SITE + MODEL[m][1]["url"]} for m in g["models"] if m in MODEL]
    if g.get("sources"):
        art["citation"] = [s["u"] for s in g["sources"]]
    return art


def gd_article(g):
    url = f'/guias/{g["slug"]}/'
    short = g["title"].strip("¿?")
    cr = [("Inicio", "/"), ("Guías", HUB), (short, url)]
    seen, nfig = set(), [0]
    USED.clear()
    secs, toc = "", []
    for s in g["sections"]:
        sid = slug(s["h2"])[:48].strip("-")
        toc.append((sid, s["h2"]))
        secs += gd_section(s, sid, seen, nfig)
    faq = [(f["q"], MD.sub(r"\1", f["a"])) for f in g.get("faq", [])]   # в JSON-LD без разметки ссылок
    faq_h = "".join(f"<details><summary>{esc(f['q'])}</summary><p>{gd_inline(f['a'])}</p></details>" for f in g.get("faq", []))
    mach = gd_machines(g.get("models", []))
    if mach:
        toc.append(("maquinas", "Máquinas de esta guía"))
    if faq:
        toc.append(("preguntas", "Preguntas frecuentes"))
    toc.append(("sobre-esta-guia", "Quién responde y fuentes"))
    stats = "".join(f'<div class="gd-stat{" gd-stat-l" if len(x["v"]) > 6 else ""}"><b>{esc(x["v"])}{f"<small>{esc(x.get("u", ""))}</small>" if x.get("u") else ""}</b><span>{esc(x["l"])}</span></div>'
                    for x in g.get("stats", []))
    cslug = GD_CAT[g["category"]][0]
    ssrc = g.get("stats_src") or ["Datos de la ficha técnica", "/ficha-tecnica/"]
    if ssrc[1].startswith("/") and "#" not in ssrc[1]:
        GD_LINKS.append(ssrc[1])
    upd = g.get("updated", NEW_SINCE)
    hero = (f'<header class="gd-hero">{crumbs_html(cr)}<div class="gd-hero-grid"><div class="gd-hero-main">'
            f'<a class="gd-cat" href="{HUB}#{cslug}">{gd_icon(g["category"])}{esc(g["category"])}</a>'
            f'<h1 class="gd-h1">{esc(g["title"])}</h1>'
            f'<p class="gd-meta"><span>{gd_mins(g)} min de lectura</span><span>Actualizada el <time datetime="{upd}">{gd_date(upd)}</time></span><span>Equipo técnico de LamaLux</span></p>'
            f'<div class="gd-answer" id="respuesta"><p class="gd-answer-k">Respuesta corta</p><p>{gd_inline(g["answer"])}</p></div></div>'
            + (f'<aside class="gd-keys" aria-label="Datos clave">{stats}<a class="gd-keys-src" href="{esc(ssrc[1])}"'
               + (' target="_blank" rel="noopener"' if ssrc[1].startswith("http") else "") + f'>{esc(ssrc[0])}</a></aside>' if stats else "")
            + "</div></header>")
    tocl = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc)
    tocn = (f'<nav class="gd-toc" aria-label="En esta guía"><button type="button" class="gd-toc-b" aria-expanded="false" aria-controls="gd-toc-l">'
            f'<span class="gd-toc-k">En esta guía</span><span class="gd-toc-cur">{esc(toc[0][1])}</span></button>'
            f'<ol id="gd-toc-l">{tocl}</ol></nav>')
    art = (f'<article class="gd-article">{secs}'
           + (f'<section class="gd-sec gd-wide" id="maquinas"><h2>Máquinas de esta guía</h2><div class="gd-mach">{mach}</div></section>' if mach else "")
           + gd_cta(g)
           + (f'<section class="gd-sec" id="preguntas"><h2>Preguntas frecuentes</h2><div class="faq gd-faq">{faq_h}</div></section>' if faq else "")
           + gd_author(g) + "</article>")
    body = (f'<div class="gd-progress" aria-hidden="true"><i></i></div><main class="gd-page" id="main"><div class="gd-wrap">{hero}'
            f'<div class="gd-body">{tocn}{art}</div>{gd_next(g)}</div></main>')
    words = len(gd_plain(g).split())
    ld = [crumbs_ld(cr), gd_article_ld(g, url, faq, words), faq_ld(faq)]
    need = any(s.get("tool") for s in g["sections"])
    data = {"gd": {"m": NUM, "plans": PLANS}} if need else None
    fam = MODEL[g["models"][0]][0] if g.get("models") and g["models"][0] in MODEL else CAT["w"]
    write_page(url, f'{g["seo_title"]} | LamaLux', g["description"], body, ld, og=fam["side"], priority="0.7", data_extra=data)


# ------------------------------------------------------------------ хаб
# порядок чтения внутри темы (что спросит человек первым); остальное по алфавиту в конце
ORDER = ["como-montar-una-lavanderia-autoservicio", "cuanto-cuesta-montar-una-lavanderia-autoservicio", "montar-lavanderia-autoservicio-con-o-sin-franquicia",
         "plan-de-negocio-lavanderia-autoservicio", "como-funciona-una-lavanderia-autoservicio", "como-elegir-local-para-una-lavanderia-autoservicio",
         "licencias-para-abrir-una-lavanderia-autoservicio", "epigrafe-iae-de-una-lavanderia-autoservicio", "cuantas-lavadoras-y-secadoras-necesita-una-lavanderia",
         "distribucion-de-una-lavanderia-autoservicio", "precios-de-una-lavanderia-autoservicio", "cuanto-factura-una-lavanderia-autoservicio",
         "plazos-de-entrega-de-maquinaria-de-lavanderia",
         "que-capacidad-de-lavadora-industrial-elegir", "lavadora-industrial-o-domestica", "lavadora-industrial-nueva-o-de-segunda-mano", "lavadora-soft-mount-o-hard-mount", "que-es-el-factor-g", "secadora-industrial-de-gas-o-electrica",
         "secadora-doble-cuando-conviene", "columna-lavadora-secadora-cuando-conviene", "desinfeccion-uv-en-lavadoras-industriales", "garantia-y-servicio-tecnico-lamalux",
         "requisitos-de-instalacion-lavadora-industrial", "requisitos-de-instalacion-secadora-industrial", "potencia-electrica-para-una-lavanderia",
         "consumo-electrico-lavadora-y-secadora-industrial", "programas-de-lavado-industrial", "dosificacion-automatica-de-detergente", "mantenimiento-de-lavadoras-industriales",
         "sistemas-de-pago-lavanderia-autoservicio", "app-de-reservas-para-lavanderias", "control-remoto-de-lavanderias",
         "lavanderia-para-hostels-y-apartamentos-turisticos", "lavanderia-para-residencias-de-estudiantes", "lavanderia-propia-para-hoteles-y-restaurantes",
         "que-es-una-lavanderia-opl", "lavado-en-humedo-wet-cleaning-tintorerias"]
TOOL_KIND = {"gcalc": "Calculadora", "kw": "Calculadora", "power": "Calculadora", "rev": "Calculadora", "wall": "Calculadora", "fit": "Comprobador", "plans": "Selector", "gasdec": "Test"}


def gd_tool_kind(g):
    ks = [TOOL_KIND[s["tool"]] for s in g["sections"] if s.get("tool")]
    return ks[0] if ks else ""


FEATURED = ["como-montar-una-lavanderia-autoservicio", "cuanto-cuesta-montar-una-lavanderia-autoservicio", "cuantas-lavadoras-y-secadoras-necesita-una-lavanderia"]


def gd_norm(s):
    import unicodedata
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def gd_hub():
    USED.clear()
    cr = [("Inicio", "/"), ("Guías", HUB)]
    gs = list(GUIDES.values())
    ntools = sum(1 for g in gs if gd_tool_kind(g))
    chips = f'<button type="button" class="gd-hchip" data-c="" aria-pressed="true">Todas <span>{len(gs)}</span></button>' + "".join(
        f'<button type="button" class="gd-hchip" data-c="{v[0]}" aria-pressed="false">{gd_icon(k)}{k} <span>{sum(1 for g in gs if g["category"] == k)}</span></button>'
        for k, v in GD_CAT.items())
    feat = ""
    for s_ in FEATURED:
        g = GUIDES.get(s_)
        if g:
            feat += (f'<li><a href="/guias/{g["slug"]}/"><span class="gd-ft-c">{gd_icon(g["category"])}{esc(g["category"])}</span>'
                     f'<b>{esc(g["title"])}</b><span class="gd-ft-a">{esc(g["answer"].split(". ")[0])}.</span><span class="gd-ft-m">{gd_mins(g)} min</span></a></li>')
    groups = ""
    for cat, (cs, desc, _) in GD_CAT.items():
        items = sorted([g for g in gs if g["category"] == cat], key=lambda g: (ORDER.index(g["slug"]) if g["slug"] in ORDER else 999, g["title"].strip("¿")))
        li = ""
        for g in items:
            tool = gd_tool_kind(g)
            new = g.get("published", "2026-11-13") >= NEW_SINCE
            q = gd_norm(" ".join([g["title"], g["answer"], g["description"], cat, " ".join(f["q"] for f in g.get("faq", []))]))
            li += (f'<li data-q="{esc(q)}"><a href="/guias/{g["slug"]}/"><b>{esc(g["title"])}{" <span class=gd-b-new>Nueva</span>" if new else ""}</b>'
                   f'<span class="gd-ix-a">{esc(g["answer"])}</span>'
                   f'<span class="gd-ix-m"><span>{gd_mins(g)} min</span>{f"<span class=gd-b>{tool}</span>" if tool else ""}</span></a></li>')
        groups += (f'<section class="gd-grp" id="{cs}" data-c="{cs}" aria-labelledby="h-{cs}"><header>{gd_icon(cat, "gd-ico gd-ico-l")}'
                   f'<div><h2 id="h-{cs}">{esc(cat)}</h2><p>{esc(desc)}</p></div><span class="gd-grp-n">{len(items)}</span></header><ol class="gd-ix">{li}</ol></section>')
    hero = (f'<section class="gd-hh"><div class="gd-wrap gd-hh-in"><div class="gd-hh-txt">{crumbs_html(cr)}'
            f'<h1 class="gd-h1">Guías para montar y equipar una lavandería</h1>'
            f'<p class="gd-hh-lead">Respuestas cortas a lo que preguntan quienes abren una lavandería autoservicio o una lavandería propia. '
            f'Con las cifras de la ficha técnica y fuentes enlazadas.</p>'
            f'<form class="gd-search" role="search" action="{HUB}" onsubmit="return false"><label for="gdQ" class="sr">Buscar en las guías</label>'
            f'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>'
            f'<input id="gdQ" type="search" placeholder="Licencia, factor G, gas, precio…" autocomplete="off" enterkeyhint="search"></form>'
            f'<ul class="gd-hh-facts"><li><b>{len(gs)}</b><span>guías</span></li><li><b>{ntools}</b><span>con herramienta interactiva</span></li>'
            f'<li><b>{NETWORK["points"]}</b><span>lavanderías Flander de la misma empresa</span></li></ul></div>'
            f'<figure class="gd-hh-ph">{flander_img("fachada-amado-granell", "(max-width:900px) 92vw, 440px", eager=True)}'
            f'<figcaption>Lavandería Flander, Av. d\'Amado Granell Mesado, 7. La misma empresa que LamaLux.</figcaption></figure></div></section>')
    body = (f'<main class="gd-page gd-hub" id="gdHub">{hero}<div class="gd-wrap">'
            f'<div class="gd-lst"><nav class="gd-hchips" aria-label="Temas">{chips}</nav>'
            f'<section class="gd-feat" aria-labelledby="h-feat"><h2 id="h-feat">Empieza por aquí</h2><ol>{feat}</ol></section>'
            f'<p class="gd-count" aria-live="polite"></p>{groups}'
            f'<div class="gd-empty" hidden><p><b>No hay guías con esa búsqueda.</b> Prueba con otra palabra o pregúntanos directamente.</p>'
            f'{line_wa("Hola, tengo una pregunta sobre mi lavandería:", "Preguntar por WhatsApp", ev="wa_guias_empty")}</div></div>'
            f'<section class="gd-ask"><div><h2>¿No está tu pregunta?</h2><p>Escríbenos y te respondemos. Si se repite, la convertimos en guía.</p></div>'
            f'{line_wa("Hola, tengo una pregunta sobre mi lavandería:", "Hacer una pregunta", ev="wa_guias")}</section>'
            f'<section class="gd-author gd-author-hub" aria-labelledby="gd-au"><div class="gd-au-logo">{MARK}</div><div><h2 id="gd-au">Quién escribe estas guías</h2>'
            f'<p>El equipo técnico de LamaLux, marca de {esc(LEGAL["name"])} (CIF {LEGAL["cif"]}, {LEGAL["city"]}). La misma empresa está detrás de las '
            f'{NETWORK["points"]} lavanderías autoservicio Flander de Valencia.</p>{net_badge()}</div>{gd_au_photo("hub")}</section></div></main>')
    org = {"@type": "Organization", "@id": ORG["@id"], "name": "LamaLux", "legalName": LEGAL["name"], "url": SITE + "/"}
    ld = [crumbs_ld(cr), {"@context": "https://schema.org", "@type": "CollectionPage", "@id": SITE + HUB, "name": "Guías LamaLux", "inLanguage": "es-ES",
                          "description": "Guías para montar y equipar una lavandería: licencias, máquinas, instalación, consumo, pago y gestión.",
                          "publisher": org, "dateModified": max(g.get("updated", NEW_SINCE) for g in gs),
                          "mainEntity": {"@type": "ItemList", "numberOfItems": len(gs), "itemListElement": [
                              {"@type": "ListItem", "position": k + 1, "url": SITE + f'/guias/{g["slug"]}/', "name": g["title"]} for k, g in enumerate(gs)]}}]
    write_page(HUB, "Guías para montar y equipar una lavandería | LamaLux",
               f"{len(gs)} guías con respuestas cortas: licencias, cuántas máquinas, factor G, gas o electricidad, potencia, instalación, pago y precios. Con calculadoras.",
               body, ld, og=CAT["w"]["side"], priority="0.8")


# ------------------------------------------------------------------ проверки
def gd_check():
    known = {"/", "/#contacto", "/#red-flander", "/ficha-tecnica/", HUB, CONFIG["CATALOG_PDF"]} | {f'/guias/{s}/' for s in GUIDES} | {c["url"] for c in CATS} | {m[1]["url"] for m in MODEL.values()}
    bad = sorted({u for u in GD_LINKS if u.split("#")[0] not in known and not (OUT / u.strip("/").split("#")[0]).exists()})
    assert not bad, f"guias: ссылки в никуда {bad}"
    for g in GUIDES.values():
        assert g["category"] in GD_CAT, f'{g["slug"]}: категория {g["category"]}'
        for r in g.get("related", []):
            assert r in GUIDES, f'{g["slug"]}: related {r}'
        for m in g.get("models", []):
            assert m in MODEL, f'{g["slug"]}: модель {m}'


def build():
    for g in GUIDES.values():
        gd_article(g)
    gd_hub()
    gd_check()
