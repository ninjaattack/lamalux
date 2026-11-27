"""Раздел «sectores»: хаб /sectores/ и посадочные страницы под Google Ads /sectores/<ниша>/.

Контракт: src/sections/README.md. Имена ядра (write_page, esc, CATS, MODEL, quiz_btn, ...) доступны как глобальные.
Данные ниш (тексты, калькуляторы, FAQ, объявления): work/content/sectores/nichos*.py.
Исследование и источники норм: work/content/sectores/research.md. Объявления: google_ads.csv (make_ads.py).
Старые /soluciones/<slug>/ = страницы-переадресации (noindex, meta refresh, canonical на новую).
"""
DIRS = ["sectores", "soluciones"]

_SX = ROOT / "work" / "content" / "sectores"


def _load_nichos():
    ns = {"_ALL": []}
    for f in sorted(_SX.glob("nichos*.py")):
        try:  # битый файл ниши не должен ронять раздел (и сборки других сессий)
            exec(compile(f.read_text(encoding="utf-8"), str(f), "exec"), ns)
        except Exception as e:
            print(f"sectores: пропускаю {f.name}: {e}")
            ns.pop("NICHOS", None)
            continue
        ns["_ALL"].extend(ns.pop("NICHOS", []))
    return ns


_NS = _load_nichos()
GROUPS = _NS["GROUPS"]          # [(id, nombre)] orden del hub
SIZING = _NS["SIZING"]          # constantes del dimensionado (ciclo, llenado, secado) con fuente
NICHOS = sorted(_NS["_ALL"], key=lambda n: (n.get("order", 99), n["name"]))
NI = {n["slug"]: n for n in NICHOS}
assert len(NI) == len(NICHOS), "slugs duplicados en nichos"

FOOTER = [(NI[s]["short"], f"/sectores/{s}/") for s in _NS["FOOTER_SLUGS"] if s in NI] + [("Todos los sectores", "/sectores/")]

SX_IMG = "/assets/img/sectores"
SOLUCIONES_MAP = {  # /soluciones/<viejo>/ -> /sectores/<nuevo>/
    "lavanderia-autoservicio": "lavanderia-autoservicio",
    "hostels-y-apartamentos-turisticos": "hostels-y-albergues",
    "residencias-de-estudiantes": "residencias-de-estudiantes",
    "hoteles-y-restaurantes": "hoteles",
    "tintorerias": "tintorerias",
}


# ------------------------------------------------------------------ cálculo (igual que en sectores.js)
def sx_eval(expr, vals):
    assert re.fullmatch(r"[\sA-Za-z_0-9.+\-*/()]+", expr), expr
    return float(eval(expr, {"__builtins__": {}}, dict(vals)))


def sx_pick(need, ids, maxn=6, units=1):
    """Menos máquinas primero, luego la más pequeña que cubre la carga. units=2 en secadoras dobles (2 tambores)."""
    ms = sorted(ids, key=lambda i: MODEL[i][1]["kg"])
    for n in range(1, maxn + 1):
        for i in ms:
            if n * MODEL[i][1]["kg"] * units >= need - 1e-9:
                return n, i, False
    return maxn, ms[-1], True


def sx_size(cfg, vals=None):
    v = {i["id"]: i["val"] for i in cfg["inputs"]}
    v.update(vals or {})
    hours = v.get("horas", cfg.get("hours", 8))
    kg = max(0.0, sx_eval(cfg["expr"], v))
    cyc = max(1, int(hours * 60 // SIZING["cycle_min"]))
    need = kg / (cyc * SIZING["fill"])
    n, w, over = sx_pick(need, cfg["washers"])
    out = [[n, w]]
    wkg = n * MODEL[w][1]["kg"]
    if cfg.get("dryers"):
        units = 2 if MODEL[cfg["dryers"][0]][0]["id"] == "dd" else 1
        dn, d, _ = sx_pick(wkg * cfg.get("dry_ratio", SIZING["dry_ratio"]), cfg["dryers"], units=units)
        out.append([dn, d])
    use = kg / (wkg * cyc * SIZING["fill"]) if wkg else 0
    return {"kg": kg, "cycles": cyc, "loads": kg / (MODEL[w][1]["kg"] * SIZING["fill"]) if kg else 0,
            "equip": out, "use": min(use, 1.5), "over": over}


PLAN_DEFAULT = "Menos de 40 m²"  # el texto «answer» de autoservicio y tintorerías describe este conjunto
NOTE_CALC = "Según tu cálculo de kilos al día."  # подпись квиза над набором (data-for); JS ставит её же после расчёта


def qbiz(n):
    """Negocio para el quiz: etiqueta propia del sector (QUIZ_BIZ) o el botón existente (n["biz"])."""
    return _NS["QUIZ_BIZ"].get(n["slug"], n["biz"])


def note_default(n):
    """Подпись квиза для кнопок hero и финала, пока посетитель не трогал калькулятор."""
    if n["calc"].get("plans"):
        return f"Equipo de partida para un local de {PLAN_DEFAULT.lower()}."
    return "Equipo de partida con los valores típicos de la calculadora de esta página."


def default_equip(n):
    c = n["calc"]
    return PLANS[c["plans"]][PLAN_DEFAULT] if c.get("plans") else sx_size(c)["equip"]


def fmt1(x):
    """7,5 / 12 / 1.250: una decimal por debajo de 10, sin «,0»."""
    if x < 10:
        t = f"{x:.1f}".replace(".", ",")
        return t[:-2] if t.endswith(",0") else t
    return fmtn(round(x))


# ------------------------------------------------------------------ piezas
def mname(mid):
    c, m = MODEL[mid]
    return f'{SHORT[c["id"]]} {m["load"]}'


def wash_svg():
    return ('<svg class="sx-care" viewBox="0 0 28 22" aria-hidden="true"><path d="M2.5 6.5c2.2 0 2.2-2 4.4-2s2.2 2 4.4 2 2.2-2 4.4-2 2.2 2 4.4 2 2.2-2 4.4-2" />'
            '<path d="M3.5 6.8 6 19.5h16l2.5-12.7" /></svg>')


def dry_svg():
    return '<svg class="sx-care" viewBox="0 0 22 22" aria-hidden="true"><rect x="2" y="2" width="18" height="18" rx="2" /><circle cx="11" cy="11" r="6" /></svg>'


def lineup_html(equip, px=0.12, cap=True, maxn=4):
    """Máquinas reales en escala real: la altura de cada foto sale de sus milímetros. maxn=1: una foto por modelo con «×n»."""
    out = ""
    for n, mid in equip:
        c, m = MODEL[mid]
        h = m["h"]
        imgs = "".join(f'<img src="{c["front"]}" alt="" width="{round(h * px * c["ar"])}" height="{round(h * px)}" loading="lazy">'
                       for _ in range(min(n, maxn)))
        more = (f'<span class="sx-x">×{n}</span>' if maxn == 1 else f'<span class="sx-more">+{n - maxn}</span>') if n > maxn else ""
        if maxn > 1 and n > 1:  # на мобиле в калькуляторе: одна фото на модель и «×n»
            more += f'<span class="sx-x sx-x-m">×{n}</span>'
        out += (f'<a class="sx-mach" href="{m["url"]}" style="--h:{h}"><span class="sx-mach-imgs">{imgs}{more}</span>'
                + (f'<span class="sx-mach-cap"><b>{n} × {mname(mid)}</b><span>{mid}</span></span>' if cap else "") + "</a>")
    return out


def fit_px(equip, width, top, gap=14, img_gap=3, maxn=4, hmax=None):
    """px на мм, чтобы ряд машин (до maxn фото на модель) влез в ширину (и в высоту hmax), но не больше top."""
    if hmax:
        top = min(top, hmax / max(MODEL[mid][1]["h"] for _, mid in equip))
    mm = sum(min(q, maxn) * MODEL[mid][1]["h"] * MODEL[mid][0]["ar"] for q, mid in equip)
    pads = gap * (len(equip) - 1) + img_gap * sum(min(q, maxn) - 1 for q, _ in equip) + (24 if maxn > 1 and any(q > maxn for q, _ in equip) else 0)
    return round(min(top, max(0.02, (width - pads) / mm)), 4)


def hero_media(n):
    if n.get("hero_flander"):  # фото настоящих лавандерий Flander (в интерьерах машины другой марки: подпись только «Lavandería Flander»)
        hf_ = n["hero_flander"]
        insets = "".join(f'<span class="sx-inset">{flander_img(x, "160px")}</span>' for x in hf_.get("insets", []))
        media = (flander_img(hf_["main"], "(max-width: 900px) 92vw, 40vw", eager=True)
                 + (f'<span class="sx-insets">{insets}</span>' if insets else "")
                 + f'<span class="sx-real">Foto real: {esc(FLANDER_PHOTOS[hf_["main"]]["caption"])}</span>')
        cls = "sx-photo is-real"
    elif not n.get("photo") and (OUT / "assets/img/sectores" / f'{n["slug"]}-det-960.webp').exists():
        # sin foto propia: la foto del sector (4:3) en lugar de la fila de máquinas sobre fondo oscuro
        im = f'{SX_IMG}/{n["slug"]}-det'
        w, h = Image.open(OUT / f'{im.strip("/")}-960.webp').size
        media = (f'<img src="{im}-960.webp" srcset="{im}-480.webp 480w, {im}-960.webp 960w" sizes="(max-width: 900px) 92vw, 40vw" '
                 f'width="{w}" height="{h}" alt="{esc(_NS["DET_ALT"].get(n["slug"], ""))}" fetchpriority="high">')
        cls = "sx-photo is-det"
    elif n.get("photo"):
        im = f'{SX_IMG}/{n["slug"]}'
        w, h = Image.open(OUT / f'{im.strip("/")}-960.webp').size
        media = (f'<img src="{im}-960.webp" srcset="{im}-480.webp 480w, {im}-960.webp 960w" sizes="(max-width: 900px) 92vw, 40vw" '
                 f'width="{w}" height="{h}" alt="{esc(n["photo_alt"])}" fetchpriority="high">')
        cls = "sx-photo"
    else:
        eq = default_equip(n)
        media = f'<div class="sx-hero-line">{lineup_html(eq, .16, cap=False, maxn=1)}</div>'
        cls = f'sx-photo is-line" style="--sx-pxm:{fit_px(eq, 290, .1, maxn=1, hmax=210)}px;--sx-pxd:{fit_px(eq, 400, .17, maxn=1, hmax=290)}px'
    label = ('<figcaption class="sx-label"><span class="sx-label-t">Se lava aquí</span><ul>'
             + "".join(f"<li>{wash_svg()}{esc(t)}</li>" for t in n["wash"][:4]) + "</ul></figcaption>")
    return f'<figure class="{cls}">{media}{label}</figure>'


def calc_plans_html(n):
    """Equipo por metros del local (PLANS del núcleo): para autoservicio y tintorerías."""
    cfg = n["calc"]
    plans = PLANS[cfg["plans"]]
    tabs, panels = "", ""
    for k, (size, items) in enumerate(plans.items()):
        on = size == PLAN_DEFAULT
        msg = f'Sector: {n["name"]}. Local {size.lower()}. Equipo orientativo: {plan_text(items)}.'
        tabs += f'<button type="button" class="sx-size" aria-pressed="{"true" if on else "false"}" data-i="{k}">{esc(size)}</button>'
        lst = "".join(f'<li><a href="{MODEL[mid][1]["url"]}"><b>{q} ×</b> {mname(mid)} <span>{mid}</span></a></li>' for q, mid in items)
        panels += (f'<div class="sx-plan" data-i="{k}"{"" if on else " hidden"}><div class="sx-line">{lineup_html(items, .12)}</div><div class="sx-rec-side">'
                   f'<ul class="sx-rec-list">{lst}</ul><div class="sx-rec-cta">'
                   f'{quiz_btn("Pedir precio de este equipo", qbiz(n), msg, items, lg=True, ev="quiz_sector_plan", cls="btn-primary", note=f"Según los metros de tu local: {size.lower()}.", skip_local=True)}</div></div></div>')
    how = (f'<details class="sx-how" id="sx-src"><summary>De dónde sale este equipo</summary><div class="sx-how-in"><p>{esc(cfg["how"])}</p>'
           f'<p class="sx-est">Es orientativo: lo ajustamos a tus metros, tomas de agua, luz y gas.</p></div></details>')
    rent = ('<p class="sx-plan-more"><a class="link" href="/#rentabilidad" data-ev="sector_rent">Calcula cuánto puede facturar tu lavandería</a></p>'
            if cfg["plans"] == "autoservicio" else "")
    return (f'<section class="sx-sec sx-calc-sec" id="calcula" aria-labelledby="h-calc"><div class="wrap">'
            f'<div class="sx-head"><h2 class="h h2" id="h-calc">{esc(cfg["title"])}</h2><p class="lead">{esc(cfg["lead"])}</p></div>'
            f'<div class="sx-calc sx-plans"><div class="sx-sizes" role="group" aria-label="Metros del local">{tabs}</div>'
            f'<div class="sx-rec">{panels}</div>{rent}{how}</div></div></section>')


def calc_html(n):
    cfg = n["calc"]
    if cfg.get("plans"):
        return calc_plans_html(n)
    res = sx_size(cfg)
    hours = cfg.get("hours", 8)
    ins = list(cfg["inputs"]) + [{"id": "horas", "label": "Horas de lavandería al día", "min": 2, "max": 16, "step": 1, "val": hours,
                                  "help": "Las horas en que alguien puede cargar y descargar."}]
    rows = ""
    for i in ins:
        sup = f'<a class="sx-src-ref" href="#sx-src">fuente</a>' if i.get("src") else ""
        rows += (f'<label class="sx-rng"><span class="sx-rng-top"><span>{esc(i["label"])}{sup}</span>'
                 f'<output data-o="in-{i["id"]}">{fmtn(i["val"]) if i["val"] >= 1000 else str(i["val"]).replace(".", ",")}</output>'
                 f'{f"<small>{esc(i["unit"])}</small>" if i.get("unit") else ""}</span>'
                 f'<input type="range" min="{i["min"]}" max="{i["max"]}" step="{i["step"]}" value="{i["val"]}" data-k="{i["id"]}" aria-label="{esc(i["label"])}">'
                 + (f'<small class="sx-help">{esc(i["help"])}</small>' if i.get("help") else "") + "</label>")
    eq_txt = ", ".join(f"{a} × {b}" for a, b in res["equip"])
    msg = f'Sector: {n["name"]}. Mi cálculo: {fmt1(res["kg"])} kg al día. Equipo orientativo: {eq_txt}.'
    lst = "".join(f'<li><a href="{MODEL[mid][1]["url"]}"><b>{k} ×</b> {mname(mid)} <span>{mid}</span></a></li>' for k, mid in res["equip"])
    srcs = n["calc"].get("sources") or []
    src_html = ("<ul class=\"sx-srcs\">" + "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener nofollow">{esc(t)}</a></li>' for t, u in srcs) + "</ul>") if srcs else ""
    how = (f'<details class="sx-how" id="sx-src"><summary>Cómo lo calculamos y de dónde salen las cifras</summary><div class="sx-how-in">'
           f'<p><b>Kilos al día.</b> {esc(cfg["how"])}</p>{src_html}'
           f'<p><b>Lavadoras.</b> {esc(SIZING["text"])}</p>'
           + ("<ul class=\"sx-srcs\">" + "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener nofollow">{esc(t)}</a></li>' for t, u in SIZING["sources"]) + "</ul>" if SIZING["sources"] else "")
           + f'<p class="sx-est">{esc(cfg.get("note") or "Es una estimación orientativa. Te proponemos el equipo definitivo con tus datos reales: metros, tomas de agua, luz y gas.")}</p></div></details>')
    data = {"inputs": [{k: i[k] for k in ("id", "min", "max", "step", "val")} for i in ins], "expr": cfg["expr"],
            "washers": cfg["washers"], "dryers": cfg.get("dryers") or [], "S": {**{k: SIZING[k] for k in ("cycle_min", "fill", "dry_ratio")}, **({"dry_ratio": cfg["dry_ratio"]} if cfg.get("dry_ratio") else {})},
            "name": n["name"], "unit": cfg.get("unit_word", "kg")}
    pct = round(min(res["use"], 1) * 100)
    return (f'<section class="sx-sec sx-calc-sec" id="calcula" aria-labelledby="h-calc"><div class="wrap">'
            f'<div class="sx-head"><h2 class="h h2" id="h-calc">{esc(cfg["title"])}</h2><p class="lead">{esc(cfg["lead"])}</p></div>'
            f'<div class="sx-calc" data-cfg=\'{esc(json.dumps(data, ensure_ascii=False))}\'>'
            f'<div class="sx-in">'
            f'<p class="sx-mini" aria-hidden="true"><b><span data-o="kg2">{fmt1(res["kg"])}</span> kg al día</b><span data-o="eq2">{esc(" + ".join(f"{q}\u00a0×\u00a0{mid.replace('-', chr(0x2011))}" for q, mid in res["equip"]))}</span></p>'
            f'{rows}</div>'
            f'<div class="sx-out" aria-live="polite">'
            f'<div class="sx-drum" style="--lvl:{pct}"><svg viewBox="0 0 200 200" aria-hidden="true"><defs>'
            f'<linearGradient id="sxRing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#C9CED8"/><stop offset="1" stop-color="#8E95A3"/></linearGradient>'
            f'<radialGradient id="sxGlass" cx=".5" cy=".42" r=".62"><stop offset="0" stop-color="#2A36C9"/><stop offset=".7" stop-color="#121766"/><stop offset="1" stop-color="#0C1033"/></radialGradient>'
            f'<clipPath id="sxClip"><circle cx="100" cy="100" r="70"/></clipPath></defs>'
            f'<circle cx="100" cy="100" r="97" fill="url(#sxRing)"/><circle cx="100" cy="100" r="84" fill="#0C1033"/>'
            f'<circle cx="100" cy="100" r="70" fill="url(#sxGlass)"/>'
            f'<g clip-path="url(#sxClip)"><g class="sx-water"><path class="sx-wave" d="M-100 0q25-8 50 0t50 0 50 0 50 0 50 0 50 0 50 0 50 0V200H-100Z"/></g></g>'
            f'<circle cx="100" cy="100" r="70" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="2"/><path d="M62 52a52 52 0 0 1 40-18" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="5" stroke-linecap="round"/></svg>'
            f'<p class="sx-kg"><b data-o="kg">{fmt1(res["kg"])}</b><span>kg al día</span></p></div>'
            f'<dl class="sx-plate"><div><dt>Lavados al día</dt><dd data-o="loads">{fmt1(res["loads"])}</dd></div>'
            f'<div><dt>Ocupación de las lavadoras</dt><dd><span data-o="use">{pct}</span> %</dd></div>'
            f'<div><dt>Ciclos posibles por máquina</dt><dd data-o="cycles">{res["cycles"]}</dd></div></dl></div>'
            f'<div class="sx-rec"><h3 class="sx-rec-h">Equipo con el que empezaríamos</h3>'
            f'<div class="sx-line" data-o="line">{lineup_html(res["equip"], .12)}</div><div class="sx-rec-side">'
            f'<ul class="sx-rec-list" data-o="list">{lst}</ul>'
            f'<p class="sx-over" data-o="over"{"" if res["over"] else " hidden"}>Con tanto volumen conviene lavar a turnos o elegir lavadoras más grandes. Te lo calculamos con tus datos.</p>'
            f'<div class="sx-rec-cta">{quiz_btn("Pedir precio de este equipo", qbiz(n), msg, res["equip"], lg=True, ev="quiz_sector_calc", cls="btn-primary sx-calc-cta", note=NOTE_CALC, skip_local=True)}</div></div></div>'
            f'{how}</div></div></section>')


def machines_html(n):
    arts = ""
    for mid, why in n["machines"]:
        c, m = MODEL[mid]
        rows = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in m["rows"][:4])
        img = c["front"].replace(".webp", "@2x.webp")
        arts += (f'<article class="sx-m"><a class="sx-m-img" href="{m["url"]}" tabindex="-1" aria-hidden="true">'
                 f'<img src="{c["front"]}" srcset="{c["front"]} 1x, {img} 2x" alt="" width="{round(240 * c["ar"])}" height="240" loading="lazy" style="--h:{m["h"]}"></a>'
                 f'<div class="sx-m-body"><h3><a href="{m["url"]}">{c["single"]} {m["load"]}</a></h3><p class="sx-m-id">{mid}'
                 + (' <span class="sx-new">Nueva</span>' if m["isNew"] else "") + f'</p><p class="sx-why">{esc(why)}</p>'
                 f'<dl class="sx-specs">{rows}</dl><a class="link" href="{m["url"]}">Ficha completa del {mid}</a></div></article>')
    return (f'<section class="sx-sec sx-ms" aria-labelledby="h-ms"><div class="wrap"><div class="sx-head"><h2 class="h h2" id="h-ms">{esc(n["machines_title"])}</h2>'
            f'<p class="lead">{esc(n["machines_lead"])}</p></div><div class="sx-m-row">{arts}</div></div></section>')


def textiles_html(n):
    items = ""
    for t in n["textiles"]:
        items += (f'<li class="sx-tag"><span class="sx-tag-hole" aria-hidden="true"></span><b>{esc(t[0])}</b><p>{esc(t[1])}</p>'
                  + (f'<p class="sx-tag-fix">{esc(t[2])}</p>' if len(t) > 2 and t[2] else "") + "</li>")
    return (f'<section class="sx-sec sx-wash" aria-labelledby="h-wash"><div class="wrap"><div class="sx-wash-grid">'
            f'<div class="sx-head"><h2 class="h h2" id="h-wash">{esc(n["pain"][0])}</h2><p class="lead">{esc(n["pain"][1])}</p>{wash_media(n)}</div>'
            f'<ul class="sx-tags">{items}</ul></div></div></section>')


def wash_media(n):
    """Визуал блока «Lo que lava…»: видео владельца, фото Flander, фото-деталь ниши (Higgsfield, без машин) или реальная машина с размерами."""
    if n.get("wash_video"):
        return owner_video(n["wash_video"], "sx-wvid")
    if n.get("wash_flander"):
        name = n["wash_flander"]
        return (f'<figure class="sx-wimg">{flander_img(name, "(max-width: 980px) 92vw, 34vw")}'
                f'<figcaption>Foto real: {esc(FLANDER_PHOTOS[name]["caption"])}</figcaption></figure>')
    det = OUT / "assets/img/sectores" / f'{n["slug"]}-det-960.webp'
    if det.exists() and n.get("photo"):  # sin foto propia la foto va en el hero: aquí, la máquina real con medidas
        w, h = Image.open(det).size
        im = f'{SX_IMG}/{n["slug"]}-det'
        return (f'<figure class="sx-wimg"><img src="{im}-960.webp" srcset="{im}-480.webp 480w, {im}-960.webp 960w" '
                f'sizes="(max-width: 980px) 92vw, 34vw" width="{w}" height="{h}" alt="{esc(_NS["DET_ALT"].get(n["slug"], ""))}" loading="lazy"></figure>')
    mid = n["machines"][0][0]  # реальная машина с размерами пола: «cabe aquí»
    c, m = MODEL[mid]
    side, s1 = c["side"], c["side"].replace("@2x", "")
    sw, sh = Image.open(OUT / s1.strip("/")).size
    return (f'<figure class="sx-wimg sx-wdim"><a href="{m["url"]}"><img src="{s1}" srcset="{s1} 1x, {side} 2x" alt="{esc(c["single"])} LamaLux {mid}" '
            f'width="{sw}" height="{sh}" loading="lazy" style="--h:{m["h"]}"></a>'
            f'<figcaption><b>{mid}</b> {m["w"]} × {m["d"]} mm de suelo, {m["h"]} mm de alto</figcaption></figure>')


def features_html(n):
    lis = "".join(f'<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for a, b in n["features"])
    extra = ""
    if n.get("extra"):
        e = n["extra"]
        src = "".join(f'<a href="{esc(u)}" target="_blank" rel="noopener nofollow">{esc(t)}</a>' for t, u in e.get("sources", []))
        extra = (f'<aside class="sx-extra"><h3>{esc(e["title"])}</h3>' + (f'<p>{esc(e["text"])}</p>' if e.get("text") else "")
                 + ("<ul>" + "".join(f'<li><a href="{esc(x[1])}">{esc(x[0])}</a></li>' if isinstance(x, (list, tuple)) else f"<li>{esc(x)}</li>"
                               for x in e.get("items", [])) + "</ul>" if e.get("items") else "")
                 + (f'<p class="sx-extra-src">Fuente: {src}</p>' if src else "") + "</aside>")
    return (f'<section class="sx-sec sx-feat" aria-labelledby="h-feat"><div class="wrap"><div class="sx-feat-grid"><div>'
            f'<h2 class="h h2" id="h-feat">{esc(n["features_title"])}</h2><ul class="sx-feat-list">{lis}</ul></div>{extra}</div></div></section>')


STEPS = [("Nos cuentas tu negocio", "Qué lavas, cuánto y dónde: metros, tomas de agua, luz y gas."),
         ("Te proponemos el equipo", "Máquinas, capacidades y presupuesto por WhatsApp o email."),
         ("Pago y envío", "Si está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses."),
         ("Instalación y puesta en marcha", "Te acompañamos al instalar. 3 años de garantía y soporte 24/7.")]


def trust_html():
    steps = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in STEPS)
    return (f'<section class="sx-sec sx-trust" aria-labelledby="h-trust"><div class="wrap">'
            f'<div class="sx-trust-top"><div class="sx-head"><h2 class="h h2" id="h-trust">Detrás de LamaLux hay {NET_TXT["points"]} lavanderías abiertas en Valencia.</h2>'
            f'<p class="lead">LamaLux es la marca de maquinaria de {esc(LEGAL["name"])}, la empresa de las lavanderías autoservicio Flander. '
            f'Sabemos lo que cuesta una máquina parada. Cada máquina LamaLux pasa 48 horas de prueba de carga antes de salir.</p></div>'
            f'<a class="link sx-trust-map" href="/#red-flander">Ver las {NET_TXT["points"]} lavanderías en el mapa</a></div>'
            f'{flander_gallery()}{reviews_html(limit=3)}'
            f'<div class="sx-steps"><h3 class="sx-steps-h">Cómo trabajamos</h3><ol>{steps}</ol></div></div></section>')


def faq_block(n):
    gl = "".join(f'<li><a href="/guias/{g}/">{esc(GUIDES[g]["title"])}</a></li>' for g in n["guides"] if g in GUIDES)
    rel = "".join(f'<li><a href="/sectores/{s}/">{esc(NI[s]["name"])}</a></li>' for s in n["related"] if s in NI)
    return (f'<section class="sx-sec sx-faq" aria-labelledby="h-faq"><div class="wrap sx-faq-grid"><div>'
            f'<h2 class="h h2" id="h-faq">Preguntas de {esc(n["faq_who"])}</h2><div class="faq">{faq_html(n["faq"])}</div></div>'
            f'<aside class="sx-links">' + (f'<h3>Guías para leer antes de comprar</h3><ul>{gl}</ul>' if gl else "")
            + (f'<h3>Sectores parecidos</h3><ul class="sx-chips">{rel}</ul>' if rel else "")
            + '<h3>Máquinas</h3><ul><li><a href="/maquinas/">Todas las máquinas</a></li><li><a href="/ficha-tecnica/">Ficha técnica completa</a></li></ul>'
            f'</aside></div></section>')


def final_html(n):
    eq = default_equip(n)
    msg = f'Hola, quiero precio de lavadoras y secadoras industriales para {n["for"]}.'
    c, m = MODEL[eq[0][1]]  # главная машина набора: настоящее фото
    return (f'<section class="sx-final"><div class="wrap sx-final-in"><div><h2 class="h h2">{esc(n["final"])}</h2>'
            f'<p>Te respondemos con el equipo y el precio. Sin compromiso.</p><div class="sx-cta">'
            f'{quiz_btn("Pedir precio", qbiz(n), msg, eq, lg=True, ev="quiz_sector_final", cls="btn-white", note=note_default(n), skip_local=True)}'
            f'{line_wa(msg, "Escribir por WhatsApp", ev="wa_sector_final", lg=True)}</div></div>'
            f'<a class="sx-final-m" href="{m["url"]}" aria-label="{esc(c["single"])} {eq[0][1]}"><img src="{c["front"]}" alt="" width="{round(260 * c["ar"])}" height="260" loading="lazy">'
            f'<span>{eq[0][1]}</span></a></div></section>')


# ------------------------------------------------------------------ páginas
def build_niche(n):
    path = f'/sectores/{n["slug"]}/'
    cr = [("Inicio", "/"), ("Sectores", "/sectores/"), (n["name"], path)]
    eq = default_equip(n)
    msg = f'Hola, quiero precio de lavadoras y secadoras industriales para {n["for"]}.'
    hero = (f'<section class="sx-hero"><div class="wrap sx-hero-in"><div class="sx-hero-txt">{crumbs_html(cr)}'
            f'<h1 class="h sx-h1">{esc(n["h1"])}</h1><p class="sx-answer">{esc(n["answer"])}</p>'
            f'<div class="sx-cta">{quiz_btn(n["cta"], qbiz(n), msg, eq, lg=True, ev="quiz_sector_hero", cls="btn-white", note=note_default(n), skip_local=True)}'
            f'<a class="btn btn-line btn-lg sx-calc-link" href="#calcula" data-ev="sector_calc_jump">Calcular cuánto lavas</a></div>'
            f'<div class="sx-hero-trust">{net_badge(dark=True)}</div></div>{hero_media(n)}</div>'
            f'<ul class="wrap sx-facts"><li><b>3 años</b> de garantía</li><li><b>48 horas</b> de prueba de carga por máquina</li>'
            f'<li><b>24 horas</b> envío desde almacén tras el pago</li><li><b>Sin bancada</b> soft mount, se colocan con transpalé</li></ul></section>')
    body = ('<main class="sx sx-page">' + hero + textiles_html(n) + calc_html(n) + por_ciudad_html(n) + machines_html(n) + features_html(n)
            + trust_html() + faq_block(n) + final_html(n) + "</main>")
    service = {"@context": "https://schema.org", "@type": "Service", "name": n["h1"], "serviceType": f'Venta de lavadoras y secadoras industriales para {n["for"]}',
               "description": n["answer"], "provider": {"@id": ORG["@id"], "@type": "Organization", "name": "LamaLux", "url": CONFIG["SITE_URL"] + "/"},
               "areaServed": {"@type": "Country", "name": "España"}, "audience": {"@type": "BusinessAudience", "name": n["name"]},
               "url": CONFIG["SITE_URL"] + path,
               "hasOfferCatalog": {"@type": "OfferCatalog", "name": n["machines_title"], "itemListElement": [
                   {"@type": "Offer", "itemOffered": {"@type": "Product", "name": f'{MODEL[mid][0]["single"]} LamaLux {mid}', "url": CONFIG["SITE_URL"] + MODEL[mid][1]["url"]}}
                   for mid, _ in n["machines"]]}}
    fm = FLANDER_PHOTOS.get((n.get("hero_flander") or {}).get("main", ""), {})
    og = (f'{fm["file"]}-{fm["sizes"][1]}.webp' if fm
          else f'{SX_IMG}/{n["slug"]}-960.webp' if n.get("photo") else f'{SX_IMG}/pack_{n["slug"]}-1600.webp')
    pre = (f'<link rel="preload" as="image" href="{SX_IMG}/{n["slug"]}-960.webp" imagesrcset="{SX_IMG}/{n["slug"]}-480.webp 480w, {SX_IMG}/{n["slug"]}-960.webp 960w" '
           f'imagesizes="(max-width: 900px) 92vw, 40vw" fetchpriority="high">') if n.get("photo") else ""
    write_page(path, n["title"], n["desc"], body, [crumbs_ld(cr), faq_ld(n["faq"]), service], og=og, priority="0.8", head_extra=pre)


def build_hub():
    path = "/sectores/"
    cr = [("Inicio", "/"), ("Sectores", path)]
    chips = '<button type="button" class="sx-chip" aria-pressed="true" data-g="">Todos</button>' + "".join(
        f'<button type="button" class="sx-chip" aria-pressed="false" data-g="{g}">{esc(name)}</button>' for g, name in GROUPS if any(n["group"] == g for n in NICHOS))
    groups = ""
    for g, gname in GROUPS:
        rows = ""
        for n in [x for x in NICHOS if x["group"] == g]:
            eq = default_equip(n)
            det = OUT / "assets/img/sectores" / f'{n["slug"]}-det-480.webp'
            if n.get("photo"):
                thumb = f'<img src="{SX_IMG}/{n["slug"]}-480.webp" alt="" width="480" height="640" loading="lazy">'
            elif det.exists():
                thumb = f'<img src="{SX_IMG}/{n["slug"]}-det-480.webp" alt="" width="480" height="360" loading="lazy">'
            elif n.get("hero_flander"):
                thumb = flander_img(n["hero_flander"]["main"], "480px").replace(' alt="', ' data-alt="', 1).replace("<img ", '<img alt="" ', 1)
            else:
                thumb = (f'<span class="sx-ix-line" style="--sx-pxt:{fit_px(eq, 64, .036, 3, 1, maxn=1)}px;--sx-pxp:{fit_px(eq, 290, .15, 6, 3, maxn=1)}px">'
                         f'{lineup_html(eq, .05, cap=False, maxn=1)}</span>')
            keys = " ".join([n["name"], n["short"], n["h1"]] + n.get("aka", []) + n["wash"]).lower()
            rows += (f'<li class="sx-ix-row" data-g="{g}" data-k="{esc(keys)}"><a href="/sectores/{n["slug"]}/" data-ev="hub_sector">'
                     f'<span class="sx-ix-name">{esc(n["name"])}</span><span class="sx-ix-wash">{esc(", ".join(n["wash"][:3]))}</span>'
                     f'<span class="sx-ix-eq">{esc(" + ".join(f"{a} × {b}" for a, b in eq))}</span>'
                     f'<span class="sx-ix-thumb">{thumb}</span></a></li>')
        if rows:
            groups += f'<li class="sx-ix-grp" data-g="{g}"><h2 class="sx-ix-gh">{esc(gname)}</h2><ol class="sx-ix-list">{rows}</ol></li>'
    total = len(NICHOS)
    # tendedero: las fotos de los sectores colgadas de una cuerda, por prioridad comercial (research.md)
    pins = ""
    for k, s in enumerate([s for s in _NS["RAIL"] if s in NI and NI[s].get("photo")]):
        n = NI[s]
        pins += (f'<li style="--r:{(-1.6, 1.1, -0.6, 1.5, -1.2, 0.7)[k % 6]}deg"><a class="sx-pin" href="/sectores/{s}/" data-ev="hub_rail">'
                 f'<span class="sx-peg" aria-hidden="true"></span><img src="{SX_IMG}/{s}-480.webp" alt="" width="480" height="640"'
                 f'{" loading=\"lazy\"" if k > 5 else ""}><span class="sx-pin-t">{esc(n["short"])}</span></a></li>')
    rail = f'<div class="sx-rail-wrap"><ul class="sx-rail" aria-label="Sectores con foto">{pins}</ul></div>' if pins else ""
    hero = (f'<section class="sx-hero sx-hub-hero"><div class="wrap">{crumbs_html(cr)}'
            f'<h1 class="h sx-h1">Lavadoras industriales para tu negocio</h1>'
            f'<p class="sx-answer">{total} sectores, cada uno con lo que lava, cuántos kilos al día y con qué máquinas empezar. '
            f'Elige el tuyo y calcula tu equipo en un minuto.</p>'
            f'<div class="sx-find"><label class="sr" for="sxFind">Busca tu negocio</label>'
            f'<input id="sxFind" type="search" placeholder="Hotel, gimnasio, peluquería…" autocomplete="off" enterkeyhint="search">'
            f'<div class="sx-chips-row" role="group" aria-label="Filtrar por tipo">{chips}</div></div></div>{rail}</section>')
    empty = (f'<div class="sx-empty" hidden><p>No tenemos una página para ese negocio todavía. Cuéntanos qué lavas y te proponemos el equipo.</p>'
             f'{quiz_btn("Pedir propuesta", "Otro negocio", "Mi negocio no está en la lista de sectores.", ev="quiz_hub_empty")}</div>')
    index = (f'<section class="sx-sec sx-ix-sec" aria-label="Sectores"><div class="wrap sx-ix-wrap"><div class="sx-ix-main"><ol class="sx-ix">{groups}</ol>{empty}</div>'
             f'<aside class="sx-ix-peek" aria-hidden="true"><div class="sx-peek-media"></div><p class="sx-peek-t"></p></aside></div></section>')
    other = (f'<section class="sx-final"><div class="wrap sx-final-in"><div><h2 class="h h2">¿Tu negocio no aparece?</h2>'
             f'<p>Si lavas toallas, sábanas, uniformes o trapos cada día, una lavadora industrial te sale a cuenta antes de lo que crees. Cuéntanos qué lavas.</p></div>'
             f'<div class="sx-cta">{quiz_btn("Pedir propuesta", "Otro negocio", "Quiero una propuesta de equipo para mi negocio.", lg=True, ev="quiz_hub_final", cls="btn-white")}'
             f'{line_wa("Hola, quiero saber qué lavadora industrial necesito para mi negocio:", "Escribir por WhatsApp", ev="wa_hub_final", lg=True)}</div></div></section>')
    marcha = ('<section class="sx-sec sx-marcha" aria-labelledby="h-marcha"><div class="wrap sx-marcha-in"><div class="sx-head">'
              '<h2 class="h h2" id="h-marcha">LamaLux en marcha</h2>'
              '<p class="lead">Lavadoras LamaLux trabajando en una lavandería Flander de Valencia. Vídeo real, sin montaje de estudio.</p>'
              f'<div class="sx-cta">{quiz_btn("Quiero este equipo", "Lavandería autoservicio", "Quiero un equipo como el de la lavandería Flander del vídeo.", ev="quiz_hub_video", lg=True)}</div></div>'
              f'{owner_video("flander_sala", "sx-mvid")}</div></section>')
    body = '<main class="sx sx-hub">' + hero + index + marcha + trust_html() + other + "</main>"
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": "Sectores", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "url": f'{CONFIG["SITE_URL"]}/sectores/{n["slug"]}/', "name": n["h1"]} for k, n in enumerate(NICHOS)]}
    write_page(path, "Lavadoras industriales por sector y negocio | LamaLux",
               f"Lavadoras y secadoras industriales para {total} sectores: hoteles, residencias, peluquerías, gimnasios y más. Calcula tu equipo y pide precio.",
               body, [crumbs_ld(cr), itemlist], og="/assets/img/pack_mediana-1600.webp", priority="0.8")


def build_redirects():
    for old, new in [("", "")] + list(SOLUCIONES_MAP.items()):
        src = f"/soluciones/{old}/" if old else "/soluciones/"
        dst = f"/sectores/{new}/" if new else "/sectores/"
        body = (f'<main class="sx sx-redir"><div class="wrap"><h1 class="h sx-h1">Esta página se ha movido</h1>'
                f'<p><a class="link" href="{dst}">Ir a la nueva página</a></p></div></main>')
        write_page(src, "Página movida | LamaLux", "Esta página se ha movido a la sección de sectores.", body, index=False,
                   head_extra=f'<meta http-equiv="refresh" content="0; url={dst}">', canon=dst)


def sx_packs():
    """Картинка набора из настоящих фото машин в реальном масштабе (tools/pack_images.py): OG для ниш без фото."""
    need = [n for n in NICHOS if not n.get("photo") and not (OUT / "assets/img/sectores" / f'pack_{n["slug"]}-1600.webp').exists()]
    if not need:
        return
    import importlib.util
    spec = importlib.util.spec_from_file_location("sx_pack_images", ROOT / "tools" / "pack_images.py")
    pk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pk)
    pk.OUT = OUT / "assets/img/sectores"
    pk.OUT.mkdir(parents=True, exist_ok=True)
    for n in need:
        pk.render(n["slug"], [tuple(x) for x in default_equip(n)])


# ------------------------------------------------------------------ nicho × ciudad (fase 1, research nicho_x_ciudad.md §5–6)
_CNS = {}
exec(compile((_SX / "ciudades.py").read_text(encoding="utf-8"), str(_SX / "ciudades.py"), "exec"), _CNS)
CIUDADES, INE_LINKS = _CNS["CIUDADES"], _CNS["INE_LINKS"]
_INE_F = _SX / "ine" / "ine_ciudades.json"
INE = json.loads(_INE_F.read_text(encoding="utf-8")) if _INE_F.exists() else {"points": {}, "_meta": {}}
CF = {c["slug"]: c for c in GEO["cities"]}
MESES = dict(zip(["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
                 ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]))
PLURAL = {"lavadora": "lavadoras", "secadora": "secadoras", "secadora doble": "secadoras dobles", "columna": "columnas"}
KG_HAB = 4.5


def nf(x):
    """fmtn del núcleo trunca; aquí redondeamos (134,65 km² -> 135, como en /zonas/)."""
    return fmtn(round(x))
  # Milnor, hotel estándar, kg por habitación ocupada y día (el mismo valor por defecto que /sectores/hoteles/)


def pct(x):
    return f"{x:.1f}".replace(".", ",") + " %"  # неразрывный пробел: «92,1 %» не рвётся


def mes_largo(abbr):
    m, y = abbr.split()
    return f"{MESES[m]} de 20{y}"


def eq_words(equip):
    """[[2, "LX35-W"], [3, "LX27-DS"]] -> «2 lavadoras de 35 kg y 3 secadoras de 27 kg»."""
    parts = []
    for q, mid in equip:
        c, m = MODEL[mid]
        w = SHORT[c["id"]]
        parts.append(f'{"una" if q == 1 else q} {w if q == 1 else PLURAL[w]} de {m["load"]}')
    return " y ".join([", ".join(parts[:-1]), parts[-1]] if len(parts) > 1 else parts)


def c_url(c):
    return f'/sectores/{c["nicho"]}/{c["slug"]}/'


def c_zonas(c):
    if c.get("zonas"):
        return c["zonas"], c["name"]
    ct = CF.get(c.get("city") or c.get("near"))
    return (ct.get("url"), ct["name"]) if ct and ct.get("url") else (None, None)


def c_latlon(c):
    return (c["lat"], c["lon"]) if c.get("lat") else (CF[c["city"]]["lat"], CF[c["city"]]["lon"])


def c_pts(c):
    return [INE["points"][p] for p in c["points"] if p in INE["points"]]


def hotel_agg(c):
    """EOH de los puntos de la página: totales (medias de 12 meses) y ocupación por habitaciones mensual ponderada."""
    ps = [p for p in c_pts(c) if p.get("eoh") and p["eoh"].get("hab_avg")]
    if not ps:
        return None
    e0 = ps[0]["eoh"]
    months = e0["months"]
    occ = []
    for i in range(len(months)):
        num = sum(p["eoh"]["occ_hab"][i] * p["eoh"]["hab"][i] for p in ps
                  if i < len(p["eoh"]["occ_hab"]) and p["eoh"]["occ_hab"][i] is not None and p["eoh"]["hab"][i])
        den = sum(p["eoh"]["hab"][i] for p in ps if i < len(p["eoh"]["occ_hab"]) and p["eoh"]["occ_hab"][i] is not None and p["eoh"]["hab"][i])
        occ.append(num / den * 100 / 100 if den else None)
    ok = [(v, i) for i, v in enumerate(occ) if v is not None]
    peak, pi = max(ok)
    a = {"estab": sum(p["eoh"]["estab_avg"] or 0 for p in ps), "hab": sum(p["eoh"]["hab_avg"] or 0 for p in ps),
         "plazas": sum(p["eoh"]["plazas_avg"] or 0 for p in ps), "personal": sum(p["eoh"].get("personal_avg") or 0 for p in ps),
         "months": months, "occ": occ, "occ_avg": sum(v for v, _ in ok) / len(ok), "peak": peak, "peak_month": months[pi],
         "period": e0["period"], "n": len(ps)}
    pern = [p["pern"] for p in ps if p.get("pern")]
    if pern:
        a["pern"] = sum(x["total"] for x in pern)
        a["pern_ext"] = sum(x["extranjero"] for x in pern)
    a["typ"] = a["hab"] / a["estab"]
    a["kg_typ_peak"] = a["typ"] * a["peak"] / 100 * KG_HAB
    a["kg_typ_avg"] = a["typ"] * a["occ_avg"] / 100 * KG_HAB
    return a


def chart_svg(months, vals, label):
    """Barras mensuales (0–100 %), el mes punta en ultramar. Tabla oculta con los mismos datos para lectores y buscadores."""
    mx = max(v for v in vals if v is not None)
    bars = "".join(f'<div class="b{" pk" if v == mx else ""}" style="--v:{v:.1f}"><i>{round(v)}</i><s></s><span>{esc(m.split()[0])}</span></div>'
                   if v is not None else f'<div class="b"><i>-</i><s></s><span>{esc(m.split()[0])}</span></div>' for m, v in zip(months, vals))
    table = ('<div class="sr"><table><caption>' + esc(label) + '</caption><tr>' + "".join(f"<th>{esc(m)}</th>" for m in months)
             + "</tr><tr>" + "".join(f"<td>{pct(v) if v is not None else '-'}</td>" for v in vals) + "</tr></table></div>")
    return (f'<figure class="sx-chart"><div class="sx-bars" aria-hidden="true">{bars}</div>'
            f'<figcaption>{esc(label)}, en %. En azul, el mes de más ocupación.</figcaption>{table}</figure>')


def grid_cols(n):
    """Columnas en escritorio para n tarjetas y cuántas ocupa la última (sin huecos al final)."""
    cols = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 3, 7: 4, 8: 4, 9: 3, 10: 5}.get(n, 4)
    rem = n % cols
    return cols, (cols - rem + 1) if rem else 1


def stat_tiles(tiles):
    cols, span = grid_cols(len(tiles))
    return (f'<dl class="sx-stats" style="--cols:{cols};--span:{span}">' + "".join(
        f'<div><dt>{esc(l)}</dt><dd>{v}</dd>' + (f'<span>{esc(s)}</span>' if s else "") + "</div>" for v, l, s in tiles) + "</dl>")


def src_line(keys):
    links = [x for k in keys for x in INE_LINKS[k]]
    return ('<p class="sx-src-line">Fuente: ' + ", ".join(f'<a href="{esc(u)}" target="_blank" rel="noopener nofollow">{esc(t)}</a>' for t, u in links)
            + f'. Datos descargados del API del INE el {esc(INE["_meta"].get("fetched", "")[:10])}; los últimos meses son provisionales.</p>')


def city_calc(n, overrides, title, lead, extra_how, extra_src):
    """La misma calculadora del sector con valores locales por defecto (copia: no toca el sector nacional)."""
    import copy
    m = copy.deepcopy(n)
    cfg = m["calc"]
    for i in cfg["inputs"]:
        if i["id"] in overrides:
            v, step = overrides[i["id"]]
            i["val"], i["step"] = v, step
            i["max"] = max(i["max"], v * 2)
            i["min"] = min(i["min"], step)
            i["src"] = True
    cfg["title"], cfg["lead"] = title, lead
    cfg["how"] = extra_how + " " + cfg["how"]
    cfg["sources"] = list(extra_src) + list(cfg.get("sources") or [])
    return m


def logistics_html(c):
    facts = ["Si la máquina está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses.",
             "Te acompañamos en la instalación y la puesta en marcha.",
             "Cada máquina pasa 48 horas de prueba de carga antes de salir.",
             "3 años de garantía, soporte técnico 24/7 y repuestos esenciales en stock."]
    near = CF.get(c.get("city") or c.get("near"))
    if c.get("local"):
        head = f"Estamos en {c['name']}"
        txt = (f'Nuestra sede está en {LEGAL["street"]}, {LEGAL["zip"]} {LEGAL["city"]}. En la ciudad y alrededores funcionan '
               f'{NET_TXT["points"]} lavanderías autoservicio Flander, de la misma empresa que LamaLux: puedes ir a ver cómo trabajan.')
        extra = points_map_html(title=False)
    elif c["slug"] == "canarias":
        head, txt, extra = "Envío a Canarias", "Canarias está fuera de la península: el plazo y el coste del transporte a cada isla te los confirmamos en el presupuesto.", ""
    else:
        km = near["d_sede"] if near else None
        isla = f' {c["name"]} está en {c["isla"]}: el plazo y el coste del transporte te los confirmamos en el presupuesto.' if c.get("isla") else ""
        head = f"De Valencia a {c['name']}"
        txt = (f'{near["name"] if c.get("region") else c["name"]} está a unos {km} km en línea recta de nuestra sede de Valencia.{isla}' if km else isla.strip())
        extra = ""
    lis = "".join(f"<li>{esc(f)}</li>" for f in facts)
    return (f'<section class="sx-sec sx-log" aria-labelledby="h-log"><div class="wrap"><div class="sx-log-grid"><div>'
            f'<h2 class="h h2" id="h-log">{esc(head)}</h2><p class="lead">{esc(txt)}</p></div><ul class="sx-log-list">{lis}</ul></div>{extra}</div></section>')


def city_links_html(c, n):
    sib = [x for x in CIUDADES if x["nicho"] == c["nicho"] and x is not c]
    la, lo = c_latlon(c)
    sib.sort(key=lambda x: (c_latlon(x)[0] - la) ** 2 + (c_latlon(x)[1] - lo) ** 2)
    zu, zn = c_zonas(c)
    items = [(f'{n["name"]} en toda España', f'/sectores/{n["slug"]}/')]
    if zu:
        items.append((f"{zn}: datos de la ciudad y envío", zu))
    items += [(f'{n["short"]} en {x["name"]}', c_url(x)) for x in sib[:3]]
    items += [(GUIDES[g]["title"], f"/guias/{g}/") for g in n["guides"][:2] if g in GUIDES]
    return ('<section class="sx-sec sx-clinks" aria-label="Seguir leyendo"><div class="wrap"><h2 class="sx-steps-h">Seguir leyendo</h2><ul class="sx-chips">'
            + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in items) + "</ul></div></section>")


def city_hero(c, n, h1, answer, equip, tiles, media):
    cr = [("Inicio", "/"), ("Sectores", "/sectores/"), (n["name"], f'/sectores/{n["slug"]}/'), (c["name"], c_url(c))]
    msg = f'Hola, quiero precio de lavadoras y secadoras industriales para {n["for"]} en {c["name"]}.'
    card = ('<figcaption class="sx-dcard"><span class="sx-label-t">' + esc(c["name"]) + ' en cifras</span><ul>'
            + "".join(f"<li><b>{v}</b>{esc(l)}</li>" for v, l, _ in tiles[:3]) + '</ul><span class="sx-dcard-src">INE</span></figcaption>')
    return cr, (f'<section class="sx-hero"><div class="wrap sx-hero-in"><div class="sx-hero-txt">{crumbs_html(cr)}'
                f'<h1 class="h sx-h1">{esc(h1)}</h1><p class="sx-answer">{esc(answer)}</p>'
                f'<div class="sx-cta">{quiz_btn(n["cta"], qbiz(n), msg, equip, lg=True, ev="quiz_city_hero", cls="btn-white", note=f"Según los datos del INE para {c["name"]}.", skip_local=True)}'
                f'<a class="btn btn-line btn-lg sx-calc-link" href="#calcula" data-ev="city_calc_jump">Calcular con tus datos</a></div>'
                f'<div class="sx-hero-trust">{net_badge(dark=True)}</div></div>{media.replace("</figure>", card + "</figure>")}</div></section>')


def niche_photo(n, alt_extra=""):
    im = f'{SX_IMG}/{n["slug"]}'
    w, h = Image.open(OUT / f'{im.strip("/")}-960.webp').size
    return (f'<figure class="sx-photo is-city"><img src="{im}-960.webp" srcset="{im}-480.webp 480w, {im}-960.webp 960w" '
            f'sizes="(max-width: 900px) 92vw, 40vw" width="{w}" height="{h}" alt="{esc(n["photo_alt"])}" fetchpriority="high"></figure>')


def build_city(c):
    n = NI[c["nicho"]]
    ps = c_pts(c)
    region = c.get("region")
    city = CF.get(c.get("city", ""))
    blocks, tiles, src_keys, extra_src = "", [], [], []
    if c["nicho"] == "hoteles":
        a = hotel_agg(c)
        typ, pk = round(a["typ"]), a["peak"]
        m = city_calc(n, {"hab": (typ, 1), "ocu": (round(pk), 1)},
                      f"¿Cuántos kilos lava un hotel de {c['name']}?",
                      f"Hemos puesto el hotel medio de {c['name']} en su mes de más ocupación. Cambia los valores por los de tu hotel.",
                      f"Por defecto, el hotel medio de {c['name']}: {typ} habitaciones (habitaciones entre hoteles abiertos, media de 12 meses) "
                      f"y la ocupación por habitaciones de {mes_largo(a['peak_month'])}, {pct(pk)}, según la EOH del INE.",
                      INE_LINKS["eoh"])
        res = sx_size(m["calc"])
        tiles = [(nf(a["estab"]), "hoteles abiertos", "media de 12 meses"), (nf(a["hab"]), "habitaciones", "media de 12 meses"),
                 (pct(a["occ_avg"]), "ocupación media por habitaciones", ""), (pct(pk), f"en {mes_largo(a['peak_month'])}", "el mes de más ocupación"),
                 (nf(a["plazas"]), "plazas", "media de 12 meses")]
        if a.get("pern"):
            tiles.append((nf(a["pern"]), "pernoctaciones en 12 meses", f"{round(a['pern_ext'] / a['pern'] * 100)} % de residentes en el extranjero"))
            src_keys.append("pern")
        if a.get("personal"):
            tiles.append((nf(a["personal"]), "personas trabajando en hoteles", "media de 12 meses"))
        src_keys = ["eoh"] + src_keys
        city_t = a["hab"] * a["occ_avg"] / 100 * KG_HAB / 1000
        where = c.get("en") or f"en {c['name']}"
        de = where.replace("en ", "de ", 1)
        h1 = f"Lavadoras industriales para hoteles {where}"
        quien = (f"Un hotel de los {a['n']} municipios turísticos {de} que mide el INE" if region else f"Un hotel de {c['name']}")
        answer = (f"{quien} tiene de media {typ} habitaciones (INE). En {mes_largo(a['peak_month'])}, su mes de más ocupación, "
                  f"llena el {pct(pk)} y lava unos {nf(res['kg'])} kg de ropa al día: proponemos {eq_words(res['equip'])}.")
        intro = (f"Con {nf(a['estab'])} hoteles abiertos de media y {nf(a['hab'])} habitaciones, los hoteles {de} lavan unas "
                 f"{nf(city_t)} toneladas de ropa al día con la ocupación media (estimación con la norma de Milnor, {str(KG_HAB).replace('.', ',')} kg por habitación ocupada).")
        chart = chart_svg(a["months"], a["occ"], f"Ocupación por habitaciones en los hoteles {de}, {a['period']} (INE, EOH)")
        rtab = ""
        if region:
            rows = ""
            for p in sorted(ps, key=lambda p: -(p.get("eoh") or {}).get("hab_avg", 0) or 0):
                e = p.get("eoh") or {}
                if not e.get("hab_avg"):
                    continue
                full = sum(1 for v in e["occ_hab"] if v is not None) == 12
                rows += (f'<tr><th scope="row">{esc(p["name"])}</th><td>{nf(e["estab_avg"])}</td><td>{nf(e["hab_avg"])}</td>'
                         f'<td>{pct(e["occ_hab_avg"]) if full else "-"}</td><td>{nf((p.get("vte") or {}).get("viv") or 0)}</td></tr>')
            rtab = (f'<div class="sx-rtab"><table><caption>Puntos turísticos {where} (INE, media de {a["period"]}; viviendas turísticas, {ps[0]["vte"]["period"]})</caption>'
                    '<thead><tr><th scope="col">Municipio</th><th scope="col">Hoteles</th><th scope="col">Habitaciones</th><th scope="col">Ocupación media</th>'
                    f'<th scope="col">Viviendas turísticas</th></tr></thead><tbody>{rows}</tbody></table></div>')
            src_keys.append("vte")
            tiles.insert(0, (str(a["n"]), "municipios con datos de la EOH", ""))
        blocks = (f'<section class="sx-sec sx-data" aria-labelledby="h-data"><div class="wrap"><div class="sx-head"><h2 class="h h2" id="h-data">'
                  f'Los hoteles {de} en cifras</h2><p class="lead">{esc(intro)}</p></div>{stat_tiles(tiles)}{chart}{rtab}{src_line(src_keys)}</div></section>')
        media = niche_photo(n)
        desc = (f"{nf(a['estab'])} hoteles y {nf(a['hab'])} habitaciones {where} (INE). Calcula los kilos de tu hotel y el equipo de lavandería. Pide precio.")
    elif c["nicho"] == "apartamentos-turisticos":
        p = ps[0]
        v, ap = p["vte"], p.get("eoap") or {}
        m = city_calc(n, {"pla": (round(v["ppv"], 2), 0.05)},
                      f"¿Cuántos kilos lavas con tus apartamentos de {c['name']}?",
                      f"Hemos puesto las plazas por vivienda turística de {c['name']}. Pon tus salidas del día más fuerte.",
                      f"Por defecto, {str(v['ppv']).replace('.', ',')} plazas por vivienda: la media de las viviendas turísticas de {c['name']} (INE, {v['period']}).",
                      INE_LINKS["vte"])
        res = sx_size(m["calc"])
        kg = res["kg"]
        tiles = [(nf(v["viv"]), "viviendas turísticas", v["period"]), (nf(v["plazas"]), "plazas en viviendas turísticas", v["period"]),
                 (str(v["ppv"]).replace(".", ","), "plazas por vivienda", v["period"])]
        src_keys = ["vte"]
        chart = ""
        if ap.get("aps_avg"):
            tiles += [(nf(ap["aps_avg"]), "apartamentos turísticos reglados", "media de 12 meses, EOAP"),
                      (pct(ap["occ_aps_avg"]), "ocupación media por apartamentos", "EOAP"),
                      (pct(ap["occ_aps_peak"]), f"en {mes_largo(ap['occ_aps_peak_month'])}", "el mes de más ocupación")]
            chart = chart_svg(ap["months"], ap["occ_aps"], f"Ocupación por apartamentos en {c['name']}, {ap['period']} (INE, EOAP)")
            src_keys.append("eoap")
        h1 = f"Lavadora industrial para apartamentos turísticos en {c['name']}"
        answer = (f"{c['name']} tiene {nf(v['viv'])} viviendas turísticas con {nf(v['plazas'])} plazas (INE, {v['period']}). "
                  f"Si en tu día más fuerte tienes 10 salidas, lavas unos {fmt1(kg)} kg: te basta {eq_words(res['equip'])}.")
        intro = (f"De media, cada vivienda turística de {c['name']} tiene {str(v['ppv']).replace('.', ',')} plazas. "
                 + (f"En los apartamentos turísticos reglados la ocupación llega al {pct(ap['occ_aps_peak'])} en {mes_largo(ap['occ_aps_peak_month'])}: "
                    "ese es el mes para el que conviene calcular." if ap.get("aps_avg") else ""))
        blocks = (f'<section class="sx-sec sx-data" aria-labelledby="h-data"><div class="wrap"><div class="sx-head"><h2 class="h h2" id="h-data">'
                  f'El alquiler turístico en {c["name"]}, en cifras</h2><p class="lead">{esc(intro)}</p></div>{stat_tiles(tiles)}{chart}{src_line(src_keys)}</div></section>')
        media = niche_photo(n)
        desc = f"{nf(v['viv'])} viviendas turísticas en {c['name']} (INE). Calcula los kilos de tus salidas y la lavadora y secadora que necesitas. Pide precio."
    else:  # lavanderia-autoservicio
        p = ps[0]
        v, e = p["vte"], p.get("eoh") or {}
        m = n
        res = {"equip": default_equip(n)}
        tiles = [(nf(city["pop"]), "habitantes", f"INE, {city['year']}"), (nf(city["dens"]), "habitantes por km²", f"{nf(city['area'])} km²"),
                 (nf(v["viv"]), "viviendas turísticas", v["period"]), (nf(e["plazas_avg"]), "plazas hoteleras", "media de 12 meses")]
        if p.get("pern"):
            tiles.append((nf(p["pern"]["total"]), "pernoctaciones hoteleras en 12 meses", ""))
        src_keys = ["vte", "eoh", "pern"]
        pop_src = f'<p class="sx-src-line">Población y superficie: INE, cifras oficiales {city["year"]}, vía <a href="https://www.wikidata.org/wiki/{city["wd"]}" target="_blank" rel="noopener nofollow">Wikidata</a>.</p>'
        h1 = f"Lavandería autoservicio en {c['name']}: máquinas y equipo"
        if c.get("local"):
            answer = (f"En {c['name']} funcionan {NET_TXT['points']} lavanderías autoservicio Flander, de la misma empresa que LamaLux, con "
                      f"{NET_TXT['rating']} de media y {NET_TXT['reviews']} reseñas en Google. Para un local de menos de 40 m² empezamos con {eq_words(res['equip'])}.")
            intro = (f"{c['name']} tiene {nf(city['pop'])} habitantes, {nf(city['dens'])} por km², y {nf(v['viv'])} viviendas turísticas. "
                     "Aquí están nuestras propias lavanderías: mira dónde y cómo las valoran sus clientes.")
            media = (f'<figure class="sx-photo is-real">{flander_img("fachada-amado-granell", "(max-width: 900px) 92vw, 40vw", eager=True)}'
                     f'<span class="sx-real">Foto real: {esc(FLANDER_PHOTOS["fachada-amado-granell"]["caption"])}</span></figure>')
            proof = f'{owner_video("flander_sala", "sx-pvid")}{flander_gallery()}{reviews_html(limit=3)}'
        else:
            answer = (f"{c['name']} tiene {nf(city['pop'])} habitantes, {nf(city['dens'])} por km², y {nf(v['viv'])} viviendas turísticas (INE). "
                      f"Para un local de menos de 40 m² empezamos con {eq_words(res['equip'])}. Te lo enviamos desde Valencia.")
            intro = (f"Datos oficiales de {c['name']} para tu estudio de mercado. Lo demás depende del barrio y del local: "
                     "te ayudamos a elegir el equipo con tus metros y tus tomas.")
            # foto real de una lavandería Flander (Valencia): así es una autoservicio de la casa; sin decir que es de esta ciudad
            media = (f'<figure class="sx-photo is-real">{flander_img("interior-valladolid", "(max-width: 900px) 92vw, 40vw", eager=True)}'
                     f'<span class="sx-real">Foto real: {esc(FLANDER_PHOTOS["interior-valladolid"]["caption"])} (Valencia)</span></figure>')
            proof = ""
        blocks = (f'<section class="sx-sec sx-data" aria-labelledby="h-data"><div class="wrap"><div class="sx-head"><h2 class="h h2" id="h-data">'
                  f'{c["name"]} en cifras</h2><p class="lead">{esc(intro)}</p></div>{stat_tiles(tiles)}{src_line(src_keys)}{pop_src}{proof}</div></section>')
        desc = (f"Equipo para montar una lavandería autoservicio en {c['name']}: lavadoras, secadoras dobles y pago. Datos del INE y precio por WhatsApp.")
    # regla de índice: ≥3 indicadores oficiales locales y elemento propio local
    official = len(tiles)
    # 19.11.2026 SEO: спроса на «нишу × город» нет (0 из 28 подсказок, частоты 0), страницы остаются посадочными для Ads вне индекса.
    # Прежнее правило (official >= 3 и своя фактура) включается, только если задан CONFIG["SECTOR_CITY_RULE"].
    index = bool(CONFIG.get("INDEX_ALL")) or (bool(CONFIG.get("SECTOR_CITY_RULE")) and bool(c.get("index")) and official >= 3 and bool(c.get("local")))
    cr, hero = city_hero(c, n, h1, answer, res["equip"], tiles, media)
    calc = calc_html(m)
    msg = f'Hola, quiero precio de lavadoras y secadoras industriales para {n["for"]} en {c["name"]}.'
    cm, cmm = MODEL[res["equip"][0][1]]
    final = (f'<section class="sx-final"><div class="wrap sx-final-in"><div><h2 class="h h2">¿Precio para {esc(n["for"])} en {esc(c["name"])}?</h2>'
             f'<p>Te respondemos con el equipo y el precio. Sin compromiso.</p><div class="sx-cta">'
             f'{quiz_btn("Pedir precio", qbiz(n), msg, res["equip"], lg=True, ev="quiz_city_final", cls="btn-white", note=f"Según los datos del INE para {c["name"]}.", skip_local=True)}'
             f'{line_wa(msg, "Escribir por WhatsApp", ev="wa_city_final", lg=True)}</div></div>'
             f'<a class="sx-final-m" href="{cmm["url"]}" aria-label="{esc(cm["single"])} {res["equip"][0][1]}"><img src="{cm["front"]}" alt="" '
             f'width="{round(260 * cm["ar"])}" height="260" loading="lazy"><span>{res["equip"][0][1]}</span></a></div></section>')
    body = ('<main class="sx sx-page sx-city">' + hero + blocks + calc + logistics_html(c) + city_links_html(c, n) + final + "</main>")
    area = {"@type": "AdministrativeArea" if region else "City", "name": c["name"]}
    service = {"@context": "https://schema.org", "@type": "Service", "name": h1, "serviceType": f'Venta de lavadoras y secadoras industriales para {n["for"]}',
               "provider": {"@id": ORG["@id"], "@type": "Organization", "name": "LamaLux", "url": CONFIG["SITE_URL"] + "/"},
               "areaServed": area, "url": CONFIG["SITE_URL"] + c_url(c), "description": answer}
    title = f"{h1} | LamaLux" if len(h1) <= 50 else f"{h1}"
    og = (f'{FLANDER_PHOTOS["fachada-amado-granell"]["file"]}-1600.webp' if c["nicho"] == "lavanderia-autoservicio" and c.get("local")
          else f'{SX_IMG}/{n["slug"]}-960.webp' if n.get("photo") else f'{SX_IMG}/pack_{n["slug"]}-1600.webp')
    write_page(c_url(c), title, desc[:158], body, [crumbs_ld(cr), service], og=og, index=index, priority="0.6",
               head_extra="" if not n.get("photo") or c["nicho"] == "lavanderia-autoservicio" else
               f'<link rel="preload" as="image" href="{SX_IMG}/{n["slug"]}-960.webp" imagesrcset="{SX_IMG}/{n["slug"]}-480.webp 480w, {SX_IMG}/{n["slug"]}-960.webp 960w" imagesizes="(max-width: 900px) 92vw, 40vw" fetchpriority="high">')
    return index


def por_ciudad_html(n):
    """Bloque «por ciudad» en la página nacional: solo páginas que existen."""
    cs = [c for c in CIUDADES if c["nicho"] == n["slug"]]
    if not cs:
        return ""
    cards = ""
    for c in cs:
        if c["nicho"] == "hoteles":
            a = hotel_agg(c)
            sub = f'{nf(a["estab"])} hoteles, {pct(a["peak"])} en {MESES[a["peak_month"].split()[0]]}'
        elif c["nicho"] == "apartamentos-turisticos":
            sub = f'{nf(c_pts(c)[0]["vte"]["viv"])} viviendas turísticas'
        else:
            sub = f'{NET_TXT["points"]} lavanderías Flander' if c.get("local") else f'{nf(CF[c["city"]]["pop"])} habitantes'
        cards += f'<li><a href="{c_url(c)}" data-ev="sector_city"><b>{esc(c["name"])}</b><span>{esc(sub)}</span></a></li>'
    return (f'<section class="sx-sec sx-pc" aria-labelledby="h-pc"><div class="wrap"><div class="sx-head"><h2 class="h h2" id="h-pc">'
            f'{esc(n["short"])} por ciudad</h2><p class="lead">Datos oficiales del INE de cada ciudad y el equipo calculado con ellos.</p></div>'
            f'<ul class="sx-pc-list" style="--cols:{grid_cols(len(cs))[0]};--span:{grid_cols(len(cs))[1]}">{cards}</ul></div></section>')


def build():
    sx_packs()
    for n in NICHOS:
        for mid, _ in n["machines"]:
            assert mid in MODEL, f'{n["slug"]}: no existe {mid}'
        for mid in n["calc"].get("washers", []) + (n["calc"].get("dryers") or []):
            assert mid in MODEL, f'{n["slug"]}: no existe {mid}'
        build_niche(n)
    build_hub()
    idx = [c_url(c) for c in CIUDADES if build_city(c)]
    print(f'sectores: {len(CIUDADES)} páginas nicho × ciudad, en índice: {", ".join(idx) or "ninguna"}')
    build_redirects()


def llms():
    url = CONFIG["SITE_URL"]
    return (["## Por sector", f"- [Lavadoras industriales por sector]({url}/sectores/): {len(NICHOS)} sectores con calculadora de kilos al día y equipo recomendado"]
            + [f'- [{n["h1"]}]({url}/sectores/{n["slug"]}/): {n["answer"]}' for n in NICHOS]
            + [f'- [{NI[c["nicho"]]["name"]} en {c["name"]}]({url}{c_url(c)}): datos del INE de {c["name"]} y equipo calculado con ellos'
               for c in CIUDADES if c.get("index") and c.get("local")] + [""])
