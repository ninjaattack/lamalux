"""Раздел «franquicia»: /franquicia/ (хаб), /franquicia/como-funciona/, /franquicia/rentabilidad/.

Контракт: src/sections/README.md. Имена ядра (write_page, esc, quiz_btn, POINTS, ...) доступны как глобальные.
Исследование и источники: work/content/franquicia/research.md. Вопросы владельцу: work/requests/franquicia.md.
Визуальный язык раздела: чертёж помещения (лист --ink с сеткой, размерные линии, штамп чертежа).
"""
DIRS = ["franquicia"]

FR_BIZ = "Franquicia Flander"
FR_URL = "/franquicia/"
FR_TEL = CONFIG["PHONE"]

# Условия франшизы: владелец ещё не дал. Пока все None, блок «Condiciones» на страницах не выводится.
FR_TERMS = [
    ("Inversión total", None),
    ("Canon de entrada", None),
    ("Royalty o cuota mensual", None),
    ("Duración del contrato", None),
    ("Plazo hasta abrir", None),
    ("Metros mínimos del local", None),
]

# Источники (у каждой цифры на странице есть ссылка). Даты: когда опубликовано.
SRC_LINKS = {
    "ocu": ("OCU, 22.01.2026", "https://www.ocu.org/electrodomesticos/lavadora/noticias/lavanderias-autoservicio"),
    "aef19": ("AEF en Franquicias al Día, 30.10.2019", "https://www.franquiciasaldia.es/noticias/2019-10-30/las-lavanderias-autoservicio-crecen-un-65-en-espana-en-los-ultimos-tres-anos/"),
    "aef24": ("AEF en Electrolux Professional, 9.03.2025", "https://www.electroluxprofessional.com/es/historia-lavanderias-autoservicio/"),
    "ine": ("INE, Estadística Continua de Población, 1.07.2025", "https://ine.es/dyngs/Prensa/ECP2T25.htm"),
    "ine_efe": ("EFE en Público, 26.08.2025", "https://www.publico.es/sociedad/hogares-unipersonales-espana-casi-alcanzan-dos-miembros.html"),
    "flander": ("flander.es", "https://flander.es/"),
    "gmaps": ("Google Maps, 14.11.2026", "https://www.google.com/maps/search/Lavander%C3%ADa+Autoservicio+Flander"),
}
HOGARES_1, HOGARES = 5541399, 19596099  # INE ECP a 1.07.2025

# Пять шагов Flander (flander.es, блок «Construye tu propia lavandería con nosotros»)
STEPS = [
    {"t": "Modelo financiero", "fl": "Modelo financiero personalizado",
     "q": "Analizamos tu inversión y te enseñamos una proyección financiera detallada.",
     "you": ["Nos dices cuánto quieres invertir y en qué zona.", "Haces tus primeros números con el simulador."],
     "links": [("Simulador de rentabilidad", "/franquicia/rentabilidad/"), ("¿Cuánto factura una lavandería?", "/guias/cuanto-factura-una-lavanderia-autoservicio/")],
     "img": "/assets/img/franquicia/plano", "alt": "Dos personas revisan el plano de un local sobre una mesa"},
    {"t": "Local", "fl": "Selección de ubicación",
     "q": "Te ayudamos a encontrar el lugar con más potencial para tu negocio.",
     "you": ["Eliges el barrio y das el sí al local.", "Antes de firmar, compruebas con el ayuntamiento que admite la actividad."],
     "links": [("Cómo elegir el local", "/guias/como-elegir-local-para-una-lavanderia-autoservicio/"), ("Licencias para abrir", "/guias/licencias-para-abrir-una-lavanderia-autoservicio/")],
     "real": "fachada-amado-granell"},
    {"t": "Maquinaria", "fl": "Suministro de equipamiento",
     "q": "Suministramos la maquinaria y gestionamos su instalación.",
     "you": ["Eliges con nosotros cuántas lavadoras y secadoras caben y en qué tamaños.", "Decides cómo te pagan tus clientes: monedas, fichas, QR, tarjeta o app."],
     "links": [("¿Cuántas máquinas necesito?", "/guias/cuantas-lavadoras-y-secadoras-necesita-una-lavanderia/"), ("Lavadoras industriales LamaLux", "/maquinas/lavadoras-industriales/"),
               ("¿Secadora de gas o eléctrica?", "/guias/secadora-industrial-de-gas-o-electrica/")],
     "video": "flander_sala"},
    {"t": "Obra", "fl": "Trabajos de instalación",
     "q": "Nos encargamos de las obras necesarias en el local.",
     "you": ["Te das de alta como autónomo o creas una sociedad.", "Presentas el permiso de actividad del ayuntamiento."],
     "links": [("Cómo montar una lavandería", "/guias/como-montar-una-lavanderia-autoservicio/"), ("Requisitos de instalación", "/guias/requisitos-de-instalacion-lavadora-industrial/")],
     "img": "/assets/img/franquicia/obra", "alt": "Fontanero instala tuberías de agua y desagüe en un local en obras"},
    {"t": "Soporte", "fl": "Soporte continuo",
     "q": "Te acompañamos después de abrir, con soporte técnico 24/7.",
     "you": ["Llevas la tienda desde el móvil: precios, programas y estado de cada máquina.", "Organizas la limpieza diaria del local."],
     "links": [("Control a distancia", "/guias/control-remoto-de-lavanderias/"), ("Sistemas de pago", "/guias/sistemas-de-pago-lavanderia-autoservicio/")],
     "real": "pago-tamarit"},
]

GUIDE_LINKS = ["como-montar-una-lavanderia-autoservicio", "licencias-para-abrir-una-lavanderia-autoservicio",
               "como-elegir-local-para-una-lavanderia-autoservicio", "cuanto-factura-una-lavanderia-autoservicio",
               "cuantas-lavadoras-y-secadoras-necesita-una-lavanderia", "sistemas-de-pago-lavanderia-autoservicio",
               "control-remoto-de-lavanderias"]


# ------------------------------------------------------------------ мелочи
def src_a(key, label=None):
    t, u = SRC_LINKS[key]
    return f'<a class="fr-srclink" href="{u}" target="_blank" rel="noopener">{esc(label or t)}</a>'


def pic(base, alt, sizes="(max-width:900px) 100vw, 50vw", eager=False, w=1600, h=900):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="{base}-960.webp" srcset="{base}-960.webp 960w, {base}-1600.webp 1600w" sizes="{sizes}" '
            f'alt="{esc(alt)}" width="{w}" height="{h}" {load}>')


def real_fig(name, sizes="(max-width:900px) 100vw, 44vw", cls="fr-photo real", cap=None):
    """Настоящее фото точки Flander (ядро: flander_img) с подписью-адресом. Машины на фото не LamaLux: не подписывать марку."""
    return f'<figure class="{cls}">{flander_img(name, sizes)}<figcaption>{esc(cap or FLANDER_PHOTOS[name]["caption"])}</figcaption></figure>'


def step_fig(s):
    if s.get("video"):
        return owner_video(s["video"], "fr-stepvid")
    return real_fig(s["real"]) if s.get("real") else f'<figure class="fr-photo">{pic(s["img"], s["alt"], "(max-width:900px) 100vw, 44vw")}</figure>'


def strip_html(names, title=None, hid="", note="Fotos de las lavanderías Flander en Valencia, publicadas en Google Maps."):
    figs = "".join(real_fig(n, "(max-width:700px) 72vw, 30vw", "fr-sfig") for n in names)
    head = f'<h2 class="h2 fr-strip-h"{f" id={chr(34)}{hid}{chr(34)}" if hid else ""}>{title}</h2>' if title else ""
    return f'{head}<div class="fr-strip">{figs}</div><p class="fr-src">{note}</p>'


def eur(x):
    return f"{fmtn(round(x))} €"


def dec(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def fr_quiz(label="Quiero abrir mi lavandería", msg="Hola, quiero información sobre la franquicia Flander.", lg=True, cls="btn-primary", ev="quiz_franquicia"):
    return quiz_btn(label, FR_BIZ, msg, lg=lg, ev=ev, cls=cls)


def head_crumbs(cr):
    return crumbs_html(cr)


# ------------------------------------------------------------------ блоки
def stamp_html():
    """Штамп чертежа: кто стоит за франшизой. Все цифры: Google Maps 14.11.2026 и реквизиты Flander."""
    n_vlc = sum(1 for p in POINTS if p["city"] == "València")
    others = sorted({p["city"] for p in POINTS if p["city"] != "València"})
    where = "Valencia" + (f" y {', '.join(others)}" if others else "")
    return (f'<dl class="fr-stamp" aria-label="Datos de la red Flander">'
            f'<div class="c1"><dt>Red</dt><dd><b>{NET_TXT["points"]}</b> lavanderías Flander abiertas en {esc(where)}</dd></div>'
            f'<div class="c2"><dt>Google</dt><dd><b>{NET_TXT["rating"]}</b>{stars_svg(NETWORK["rating"])} de media con {NET_TXT["reviews"]} reseñas</dd></div>'
            f'<div class="c3"><dt>Método</dt><dd><b>5</b> pasos, del modelo financiero al soporte</dd></div>'
            f'<div class="c4"><dt>Empresa</dt><dd>{esc(LEGAL["name"])}<br>CIF {LEGAL["cif"]}, {esc(LEGAL["city"])}</dd></div>'
            f'<div class="c5"><dt>Datos</dt><dd>{src_a("gmaps")} y {src_a("flander")}</dd></div></dl>')


def why_html(compact=False):
    """Почему этот бизнес: только цифры с источником, ссылка рядом."""
    rows = [(2016, 1130, "1.130", "aef19"), (2019, 1730, "más de 1.730", "aef19"), (2024, 1976, "más de 1.976", "aef24")]
    top = max(r[1] for r in rows)
    bars = "".join(f'<li style="--v:{v / top:.3f}"><span class="y">{y}</span><span class="b"><i><b>{lbl}</b></i></span></li>'
                   for y, v, lbl, _ in rows)
    share = HOGARES_1 / HOGARES * 100
    chart = (f'<figure class="fr-chart"><figcaption>Lavanderías autoservicio en España</figcaption><ol>{bars}</ol>'
             f'<p class="fr-src">Datos de la Asociación Española de Franquiciadores (AEF): {src_a("aef19", "2016 y 2019")}, {src_a("aef24", "principios de 2024")}.</p></figure>')
    facts = (f'<dl class="fr-facts">'
             f'<div><dt>{fmtn(HOGARES_1)}</dt><dd>hogares de una sola persona en España, el {dec(share)} % del total. Pisos pequeños, poco sitio para tender y para una secadora.'
             f'<span class="fr-src">{src_a("ine_efe", "INE vía EFE")} y {src_a("ine", "INE")}, a 1 de julio de 2025.</span></dd></div>'
             f'<div><dt>4,50 € y 2 €</dt><dd>precio medio en España de un lavado de 10 kg y de un secado en lavandería. Las lavanderías suelen abrir los 365 días del año.'
             f'<span class="fr-src">{src_a("ocu")}.</span></dd></div>'
             f'<div><dt>Sin personal</dt><dd>el cliente lava, seca y paga solo con monedas, fichas, QR, tarjeta o app. Tú ves la tienda desde el móvil.'
             f'<span class="fr-src"><a class="fr-srclink" href="/guias/sistemas-de-pago-lavanderia-autoservicio/">Sistemas de pago</a> y '
             f'<a class="fr-srclink" href="/guias/control-remoto-de-lavanderias/">control a distancia</a>.</span></dd></div></dl>')
    head = ('<div class="fr-head"><h2 class="h2">Un negocio que no ha parado de crecer.</h2>'
            '<p class="lead">Cada vez hay más lavanderías autoservicio y más gente que vive sola en pisos pequeños.</p></div>') if not compact else ""
    return f'{head}<div class="fr-why">{chart}{facts}</div>'


def steps_html(link=True):
    items = "".join(
        f'<li><span class="n" aria-hidden="true">{k + 1:02d}</span><h3>{s["t"]}</h3><p>{esc(s["q"])}</p></li>' for k, s in enumerate(STEPS))
    more = f'<a class="btn btn-line" href="/franquicia/como-funciona/" data-ev="fr_how">Cómo funciona, paso a paso</a>' if link else ""
    return (f'<section class="sec on-dark fr-blue" aria-labelledby="fr-h-steps"><div class="wrap">'
            f'<div class="fr-head"><h2 class="h2" id="fr-h-steps">De la idea al primer cliente, con un solo equipo.</h2>'
            f'<p class="lead">Así trabaja Flander con quien abre su lavandería autoservicio. {src_a("flander", "Fuente: flander.es")}</p></div>'
            f'<ol class="fr-steps">{items}</ol>'
            f'<div class="fr-row">{fr_quiz("Empezar por mi modelo financiero", "Hola, quiero empezar por el modelo financiero de mi lavandería Flander.", cls="btn-white", ev="quiz_fr_steps")}{more}</div>'
            f'</div></section>')


def sim_defaults():
    """Значения по умолчанию симулятора. Цены: OCU (enero 2026). Остальное: примеры, так и подписано."""
    return {"m": 60, "u": 3, "pw": 4.5, "pd": 2.0, "dr": 70, "rent": 1000, "sup": 600, "oth": 500}


def sim_plan(m):
    key = "Menos de 40 m²" if m < 40 else "De 40 a 80 m²" if m < 80 else "De 80 a 150 m²" if m <= 150 else "Más de 150 m²"
    items = PLANS["autoservicio"][key]
    w = sum(n for n, mid in items if MODEL[mid][0]["id"] == "w")
    dd = sum(n for n, mid in items if MODEL[mid][0]["id"] == "dd")
    return items, w, dd


def field(fid, label, mn, mx, step, val, out, note, cls=""):
    return (f'<div class="fr-f{(" " + cls) if cls else ""}"><label for="{fid}">{label}<output id="{fid}o" for="{fid}">{out}</output></label>'
            f'<div class="fr-rng{" be" if fid == "frU" else ""}"><input id="{fid}" type="range" min="{mn}" max="{mx}" step="{step}" value="{val}">'
            + ('<i class="fr-bemark" id="frBeMark" hidden></i>' if fid == "frU" else "")
            + f'</div><p class="fr-note"{" id=" + chr(34) + fid + "n" + chr(34) if fid == "frU" else ""}>{note}</p></div>')


def sim_html(full=False):
    """Симулятор: план помещения сверху (рисует JS) + расчёт. Без JS видны те же цифры по умолчанию."""
    d = sim_defaults()
    items, W, DD = sim_plan(d["m"])
    per = d["pw"] + d["dr"] / 100 * d["pd"]
    rev = W * d["u"] * 30 * per
    cost = d["rent"] + d["sup"] + d["oth"]
    left = rev - cost
    be = cost / (W * 30 * per)
    ex = "Ejemplo: pon el tuyo."
    ocu = f'Media en España, {src_a("ocu")}.'
    main = (field("frM", "Metros del local", 25, 200, 5, d["m"], f'{d["m"]} m²', "Ejemplo. El plano y las máquinas cambian con los metros.")
            + field("frU", "Lavados al día por lavadora", 1, 12, 0.5, d["u"], dec(d["u"]) if d["u"] % 1 else str(d["u"]),
                    f"Ejemplo prudente. La marca negra en la regla: cubres gastos desde {dec(be)} lavados.")
            + field("frR", "Alquiler al mes", 0, 5000, 50, d["rent"], eur(d["rent"]), ex))
    more = (field("frPW", "Precio por lavado", 2, 9, 0.5, d["pw"], "4,50 €", ocu)
            + field("frPD", "Precio por secado", 1, 6, 0.5, d["pd"], "2,00 €", ocu)
            + field("frD", "Clientes que también secan", 0, 100, 5, d["dr"], f'{d["dr"]} %', ex)
            + field("frS", "Luz, agua y gas al mes", 0, 4000, 50, d["sup"], eur(d["sup"]), ex)
            + field("frO", "Otros gastos al mes", 0, 4000, 50, d["oth"], eur(d["oth"]), "Ejemplo: detergente, limpieza, seguros, gestoría y mantenimiento."))
    equip_txt = f"{W} lavadoras y {DD} secadoras dobles"
    msg = (f"Hola, quiero información sobre la franquicia Flander. Mi cálculo: local de {d['m']} m², {W} lavadoras, "
           f"{d['u']} lavados al día, lavado {dec(d['pw'], 2)} €, secado {dec(d['pd'], 2)} €, alquiler {eur(d['rent'])}.")
    cta = quiz_btn("Quiero estudiar mi caso", FR_BIZ, msg, items, lg=True, ev="quiz_fr_sim", cls="btn-white")
    return (f'<div class="fr-sim{" full" if full else ""}" id="frSim">'
            f'<div class="fr-sheet">'
            f'<svg class="fr-plan" id="frPlan" viewBox="0 0 520 300" role="img" aria-labelledby="frPlanT"><title id="frPlanT">Plano de ejemplo: local de {d["m"]} m² con {equip_txt}</title></svg>'
            f'<dl class="fr-sum" aria-live="polite">'
            f'<div><dt>Ingresos al mes</dt><dd id="frRev">{eur(rev)}</dd></div>'
            f'<div><dt>Gastos que pones</dt><dd id="frCost">{eur(cost)}</dd></div>'
            f'<div class="left"><dt>Queda</dt><dd id="frLeft">{eur(left)}</dd></div></dl></div>'
            f'<div class="fr-mini" aria-hidden="true"><span>Ingresos <b id="frMRev">{eur(rev)}</b></span>'
            f'<span class="left">Queda al mes <b id="frMLeft">{eur(left)}</b></span></div>'
            f'<div class="fr-ctrl">{main}<details class="fr-more"{" open" if full else ""}><summary>Precios y gastos</summary>{more}</details></div>'
            f'<div class="fr-res"><div class="fr-bar" id="frBar" aria-hidden="true"><i class="rent"></i><i class="sup"></i><i class="oth"></i><i class="ok"></i><i class="neg"></i></div>'
            f'<ul class="fr-key" aria-hidden="true"><li class="rent">Alquiler</li><li class="sup">Luz, agua y gas</li><li class="oth">Otros</li><li class="ok">Queda</li><li class="neg" hidden>Faltan para cubrir gastos</li></ul>'
            f'<p class="fr-be" id="frBe">Con estos gastos, cubres costes a partir de <b>{dec(be)}</b> lavados al día por lavadora.</p>'
            f'<p class="fr-eq" id="frEq">Máquinas de ejemplo para {d["m"]} m²: <b>{equip_txt}</b>.</p>'
            f'<div class="fr-row">{cta}</div>'
            f'<p class="fr-disc">Es tu cálculo, con tus datos. No es una previsión de Flander ni una promesa de ingresos. '
            f'No incluye impuestos, la compra o financiación de las máquinas, la obra ni las condiciones de la franquicia.</p></div>'
            f'</div>')


def sim_section(full=False):
    head = ('<div class="fr-head"><h2 class="h2" id="fr-h-sim">Dibuja tu lavandería y haz números.</h2>'
            '<p class="lead">Mueve los metros, los lavados y tus gastos. El plano y la cuenta cambian al momento. Todo se calcula en tu móvil, no guardamos nada.</p></div>')
    more = '' if full else '<p class="fr-after"><a class="link" href="/franquicia/rentabilidad/">Cómo se calcula y qué no incluye</a></p>'
    return (f'<section class="sec fr-simsec" id="simulador" aria-labelledby="fr-h-sim"><div class="wrap">{head}{sim_html(full)}{more}</div></section>')


def terms_html():
    """Условия франшизы: появятся, когда владелец пришлёт цифры (FR_TERMS)."""
    rows = [(k, v) for k, v in FR_TERMS if v]
    if not rows:
        return ""
    return (f'<section class="sec fr-terms" aria-labelledby="fr-h-terms"><div class="wrap"><div class="fr-head"><h2 class="h2" id="fr-h-terms">Condiciones de la franquicia.</h2></div>'
            '<dl class="fr-stamp light">' + "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in rows) + "</dl></div></section>")


def app_html():
    return (f'<section class="sec fr-app" aria-labelledby="fr-h-app"><div class="wrap fr-split">'
            f'<div class="fr-appfig"><figure class="fr-photo">{pic("/assets/img/owner_app", "Dueño de una lavandería revisa en el móvil qué máquinas están libres")}</figure>'
            f'{real_fig("pago-tamarit", "(max-width:900px) 40vw, 16vw", "fr-inset real", "Pago en Flander Tamarit")}</div>'
            f'<div><h2 class="h2" id="fr-h-app">La tienda se lleva desde el móvil.</h2>'
            f'<ul class="ticks"><li>Ves qué máquina está libre, en uso o en mantenimiento.</li><li>Cambias precios, programas y duración de los ciclos sin ir a la tienda.</li>'
            f'<li>Tus clientes pagan con monedas, fichas, QR, tarjeta o app.</li><li>Si abres más de una, las ves todas en el mismo panel.</li></ul>'
            f'<p class="fr-p">En las lavanderías Flander el cliente paga con QR sin contacto y ve en un mapa qué máquinas están libres ({src_a("flander")}).</p>'
            f'<p class="fr-p"><a class="link" href="/guias/control-remoto-de-lavanderias/">Cómo se controla una lavandería a distancia</a></p></div></div></section>')


def network_html():
    return (f'<section class="sec fr-net" aria-label="Red de lavanderías Flander"><div class="wrap">{points_map_html()}'
            f'{reviews_html(6)}</div></section>')


def faq_block(faq, title="Preguntas sobre la franquicia."):
    return (f'<section class="sec fr-faq" aria-labelledby="fr-h-faq"><div class="wrap"><div class="fr-head"><h2 class="h2" id="fr-h-faq">{title}</h2></div>'
            f'<div class="faq">{faq_html(faq)}</div></div></section>')


def cta_html(title="Cuéntanos dónde quieres abrir.", ev="quiz_fr_end", real="fachada-portugal"):
    return (f'<section class="sec on-dark fr-blue fr-end" aria-labelledby="fr-h-end"><div class="wrap fr-endgrid">'
            f'<div><h2 class="h2" id="fr-h-end">{title}</h2>'
            f'<p class="lead">Te llamamos, vemos tu caso y empezamos por tu modelo financiero.</p>'
            f'<div class="fr-row">{fr_quiz("Quiero información", "Hola, quiero información sobre la franquicia Flander. Zona donde quiero abrir:", cls="btn-white", ev=ev)}'
            f'{line_wa("Hola, quiero información sobre la franquicia Flander.", "Escribir por WhatsApp", ev="wa_fr_end", lg=True)}</div>'
            f'<p class="fr-tel">O llama al <a href="tel:{CONFIG["PHONE_TEL"]}" data-ev="call_fr_end">{FR_TEL}</a>.</p></div>'
            + (real_fig(real, "(max-width:900px) 100vw, 40vw", "fr-keys real") if real else
               f'<figure class="fr-keys">{pic("/assets/img/franquicia/llaves", "Mano con las llaves de un local frente a su puerta de cristal", "(max-width:900px) 100vw, 40vw")}</figure>')
            + '</div></section>')


def reads_html(slugs=GUIDE_LINKS, extra=()):
    links = [(GUIDES[s]["title"], f"/guias/{s}/") for s in slugs if s in GUIDES] + list(extra)
    return (f'<section class="sec fr-reads" aria-labelledby="fr-h-reads"><div class="wrap"><h2 class="h3" id="fr-h-reads">Antes de decidir, lee esto.</h2>'
            '<ul class="fr-links">' + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in links) + "</ul></div></section>")


def sources_html(keys):
    return ('<section class="fr-sources" aria-label="Fuentes"><div class="wrap"><p class="fr-src"><b>Fuentes:</b> '
            + ", ".join(src_a(k) for k in keys) + ". Fotos con dirección: lavanderías Flander, publicadas en Google Maps. Local vacío, plano, obra y llaves: imágenes de ambiente generadas.</p></div></section>")


def org_flander():
    return {"@type": "Organization", "name": "Lavandería Autoservicio Flander", "legalName": LEGAL["name"], "taxID": LEGAL["cif"],
            "url": NETWORK["web"], "sameAs": [NETWORK["instagram"]], "telephone": NETWORK["phone"].replace(" ", ""),
            "address": {"@type": "PostalAddress", "streetAddress": LEGAL["street"], "postalCode": LEGAL["zip"],
                        "addressLocality": LEGAL["city"], "addressCountry": "ES"}}


def points_ld():
    return {"@context": "https://schema.org", "@type": "ItemList", "name": "Lavanderías Autoservicio Flander", "numberOfItems": len(POINTS),
            "itemListElement": [{"@type": "ListItem", "position": k + 1, "item": {
                "@type": "DryCleaningOrLaundry", "name": p["name"], "url": p["maps_url"],
                "address": {"@type": "PostalAddress", "streetAddress": p["address"], "addressLocality": p["city"], "addressCountry": "ES"},
                "geo": {"@type": "GeoCoordinates", "latitude": p["lat"], "longitude": p["lon"]}}} for k, p in enumerate(POINTS)]}


# ------------------------------------------------------------------ страницы
FAQ_HUB = [
    ("¿Qué incluye la franquicia Flander?", "Un modelo financiero con la proyección de tu inversión, ayuda para elegir el local, el suministro y la instalación de la maquinaria, las obras del local y soporte continuo después de abrir, con soporte técnico 24/7."),
    ("¿Cuánto hay que invertir?", "Depende de los metros del local, de su estado y de las máquinas que caben. Por eso el primer paso es tu modelo financiero: con tu zona y tu local te enseñamos la inversión y la proyección."),
    ("¿Dónde se puede abrir?", "Cuéntanos la ciudad y el barrio y lo estudiamos contigo. Hoy la red Flander tiene 17 lavanderías en Valencia y Torrent."),
    ("Ya tengo un local, ¿me sirve?", "Puede servir. Antes de firmar nada, mira que tenga agua, desagüe, luz con potencia suficiente, gas si lo vas a usar y salida para el aire de las secadoras. Mándanos los metros y unas fotos y lo vemos."),
    ("¿Tengo que estar en la tienda?", "No todo el día. El cliente lava, seca y paga solo, y tú ves el estado de cada máquina desde el móvil. La limpieza del local sí hay que organizarla."),
    ("¿Cuánto se gana con una lavandería autoservicio?", "Depende del barrio, de tus precios y de tus gastos, y no damos cifras sin conocer tu caso. Con el simulador ves tus ingresos y a partir de cuántos lavados al día cubres tus gastos, con tus propios datos."),
    ("¿Qué condiciones tiene la franquicia?", "Te las explicamos en una llamada, con tu zona y tu local delante. Escríbenos o deja tu teléfono y te llamamos."),
]

FAQ_HOW = [
    ("¿Quién busca el local?", "Lo eliges tú. Flander te ayuda a encontrar el sitio con más potencial y a revisar si tiene agua, desagüe, luz, gas y salida de aire para las secadoras."),
    ("¿Quién hace la obra?", "Flander se encarga de las obras necesarias en el local. Las instalaciones de gas y electricidad las hace y certifica un instalador autorizado."),
    ("¿Qué papeles necesito?", "El permiso de actividad de tu ayuntamiento, que según el municipio es una licencia de actividad o una declaración responsable, y el alta como autónomo o sociedad."),
    ("¿Qué pasa después de abrir?", "Flander te sigue acompañando con soporte continuo y soporte técnico 24/7. Tú llevas la tienda desde el móvil."),
    ("¿Cuánto tarda en abrir?", "Depende sobre todo del permiso del ayuntamiento y de la obra que necesite tu local. Lo vemos con tu caso."),
]

FAQ_RENT = [
    ("¿Es rentable una lavandería autoservicio?", "Puede serlo, pero depende del barrio, del alquiler, de tus precios y de cuántos lavados hace cada máquina. Con el simulador ves a partir de cuántos lavados al día cubres tus gastos."),
    ("¿Cuánto cobra una lavandería por lavado?", "Según la OCU (enero de 2026), la media en España es de 4,50 € por un lavado de 10 kg y 2 € por el secado. El simulador parte de esos precios; cámbialos por los de tu zona."),
    ("¿Cuántos lavados al día hace una lavadora?", "No hay una cifra única: cambia con el barrio, la competencia, el precio y la época del año. Empieza con un valor prudente y mira cuánto margen te queda sobre tu punto de equilibrio."),
    ("¿Qué gastos tiene una lavandería autoservicio?", "Alquiler, luz, agua y gas, detergente y productos, limpieza, mantenimiento, seguros, gestoría e impuestos, y la compra o financiación de las máquinas."),
    ("¿El resultado del simulador es lo que voy a ganar?", "No. Es una cuenta con los datos que pones tú, antes de impuestos, de la inversión y de las condiciones de la franquicia. Para tu caso real, Flander te prepara un modelo financiero."),
]


def build_hub():
    cr = [("Inicio", "/"), ("Franquicia", FR_URL)]
    hero = (f'<section class="fr-hero on-dark" aria-labelledby="fr-h1">'
            f'<div class="fr-hero-media" aria-hidden="true">'
            f'<video class="lazyv" muted playsinline loop preload="none" poster="/assets/video/hero_storefront-poster.webp" '
            f'data-src="/assets/video/hero_storefront.mp4" data-src-sm="/assets/video/hero_storefront-sm.mp4"></video></div>'
            f'<div class="wrap fr-hero-in"><div class="fr-hero-txt">{head_crumbs(cr)}'
            f'<h1 class="h1" id="fr-h1">Abre tu propia lavandería autoservicio con Flander.</h1>'
            f'<p class="lead">Somos la empresa de las {NET_TXT["points"]} lavanderías Flander de Valencia. Te ayudamos con los números, el local, la maquinaria, la obra y el día a día.</p>'
            f'<div class="fr-row">{fr_quiz(cls="btn-white", ev="quiz_fr_hero")}<a class="btn btn-line btn-lg" href="#simulador" data-ev="fr_to_sim">Hacer mis números</a></div></div>'
            f'{stamp_html()}</div></section>')
    why = f'<section class="sec fr-whysec" aria-label="Por qué una lavandería autoservicio"><div class="wrap">{why_html()}</div></section>'
    gal = (f'<section class="sec fr-gal" aria-labelledby="fr-h-gal"><div class="wrap"><div class="fr-head"><h2 class="h2" id="fr-h-gal">Así es una lavandería Flander por dentro.</h2>'
           f'<p class="lead">Escaparate a la calle, sala luminosa y pago sin personal. Vídeo y fotos reales de nuestras tiendas en Valencia.</p></div>'
           f'<div class="fr-galgrid">{owner_video("flander_tour", "fr-tour")}<div>{flander_gallery()}</div></div></div></section>')
    body = ('<main class="fr">' + hero + why + gal + steps_html() + sim_section() + network_html() + app_html() + terms_html()
            + faq_block(FAQ_HUB) + cta_html() + reads_html(extra=[("Lavandería autoservicio: equipo y precio", "/sectores/lavanderia-autoservicio/"),
                                                                ("Lavadoras industriales LamaLux", "/maquinas/lavadoras-industriales/"),
                                                                ("Secadoras dobles", "/maquinas/secadoras-dobles/")])
            + sources_html(["aef19", "aef24", "ine", "ine_efe", "ocu", "flander", "gmaps"]) + "</main>")
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Franquicia de lavandería autoservicio Flander",
           "serviceType": "Franquicia de lavandería autoservicio", "url": CONFIG["SITE_URL"] + FR_URL, "inLanguage": "es-ES",
           "description": "Modelo financiero, selección del local, suministro e instalación de maquinaria, obras y soporte continuo para abrir una lavandería autoservicio.",
           "provider": org_flander(), "brand": {"@id": ORG["@id"]}}
    pre = '<link rel="preload" as="image" href="/assets/video/hero_storefront-poster.webp" fetchpriority="high">'
    write_page(FR_URL, "Franquicia de lavandería autoservicio Flander | LamaLux",
               f"Abre tu lavandería autoservicio con Flander: {NET_TXT['points']} lavanderías en Valencia y {NET_TXT['rating']} ★ en Google. "
               "Modelo financiero, local, maquinaria, obra y soporte. Haz tus números.",
               body, [crumbs_ld(cr), svc, points_ld(), faq_ld(FAQ_HUB)], og="/assets/img/hero_storefront-1600.webp", priority="0.9", head_extra=pre)


def build_how():
    cr = [("Inicio", "/"), ("Franquicia", FR_URL), ("Cómo funciona", FR_URL + "como-funciona/")]
    head = (f'<header class="fr-pagehead"><div class="wrap fr-ph-grid"><div>{head_crumbs(cr)}'
            f'<h1 class="h1">Cómo funciona la franquicia Flander.</h1>'
            f'<p class="answer">Cinco pasos: modelo financiero, local, maquinaria, obra y soporte. Tú decides dónde y cuánto inviertes; '
            f'Flander lo monta contigo y te acompaña después de abrir.</p>'
            f'<div class="fr-row">{fr_quiz("Quiero empezar", "Hola, quiero abrir una lavandería con Flander. Quiero empezar por el modelo financiero.", ev="quiz_fr_how")}</div></div>'
            f'<figure class="fr-frame" aria-hidden="true"><span class="fr-dim h"><i></i><em>fachada</em></span><span class="fr-dim v"><i></i><em>fondo</em></span>'
            f'<div class="fr-frame-in"><video class="lazyv" muted playsinline loop preload="none" poster="/assets/img/franquicia/local_vacio-960.webp" '
            f'data-src="/assets/video/franquicia/local_vacio.mp4" data-src-sm="/assets/video/franquicia/local_vacio-sm.mp4"></video></div></figure>'
            f'</div></header>')
    rows = ""
    for k, s in enumerate(STEPS):
        you = "".join(f"<li>{esc(x)}</li>" for x in s["you"])
        links = "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in s["links"])
        rows += (f'<li class="fr-stepx">{step_fig(s)}'
                 f'<div class="fr-stepx-txt"><span class="n" aria-hidden="true">{k + 1:02d}</span><h2 class="h3">{s["t"]}</h2>'
                 f'<p class="fr-fl"><b>Flander</b>{esc(s["q"])}</p>'
                 f'<div class="fr-you"><b>Tú</b><ul>{you}</ul></div><p class="fr-more-links">{links}</p></div></li>')
    steps = f'<section class="sec fr-howsteps" aria-label="Los cinco pasos"><div class="wrap"><ol class="fr-steplist">{rows}</ol></div></section>'
    split = ('<section class="sec fr-who" aria-labelledby="fr-h-who"><div class="wrap"><div class="fr-head"><h2 class="h2" id="fr-h-who">Quién hace qué.</h2></div>'
             '<div class="fr-cols"><div><h3>Tú</h3><ul><li>Eliges la zona y el local.</li><li>Decides cuánto inviertes.</li><li>Te das de alta y pides el permiso de actividad.</li>'
             '<li>Llevas la tienda y organizas la limpieza.</li></ul></div>'
             '<div class="dark"><h3>Flander</h3><ul><li>Te prepara el modelo financiero.</li><li>Te ayuda a encontrar el local.</li><li>Suministra e instala la maquinaria.</li>'
             f'<li>Hace las obras del local.</li><li>Te da soporte continuo y técnico 24/7.</li></ul><p class="fr-src">Según {src_a("flander")}.</p></div></div></div></section>')
    revs = (f'<section class="sec fr-net" aria-labelledby="fr-h-rev"><div class="wrap"><div class="fr-head"><h2 class="h2" id="fr-h-rev">Así hablan de las lavanderías Flander.</h2>'
            f'<p class="lead">Reseñas reales en Google de nuestras {NET_TXT["points"]} lavanderías en Valencia.</p></div>'
            f'{strip_html(["interior-valladolid", "escaparate-portugal", "cristalera-tamarit"])}{reviews_html(3)}</div></section>')
    body = ('<main class="fr sub-fr">' + head + steps + split + revs
            + terms_html() + faq_block(FAQ_HOW, "Preguntas sobre el proceso.") + cta_html(ev="quiz_fr_how_end", real=None)
            + reads_html(extra=[("Franquicia Flander", FR_URL), ("Simulador de rentabilidad", "/franquicia/rentabilidad/")]) + sources_html(["flander"]) + "</main>")
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": "Cómo abrir una lavandería autoservicio con la franquicia Flander", "inLanguage": "es-ES",
             "step": [{"@type": "HowToStep", "position": k + 1, "name": s["t"], "text": s["q"]} for k, s in enumerate(STEPS)]}
    write_page(FR_URL + "como-funciona/", "Cómo funciona la franquicia de lavandería Flander | LamaLux",
               "Cinco pasos para abrir tu lavandería autoservicio con Flander: modelo financiero, local, maquinaria, obras y soporte continuo. Qué haces tú y qué hace Flander.",
               body, [crumbs_ld(cr), howto, faq_ld(FAQ_HOW)], og="/assets/img/franquicia/local_vacio-1600.webp", priority="0.8",
               head_extra='<link rel="preload" as="image" href="/assets/img/franquicia/local_vacio-960.webp" fetchpriority="high">')


def build_rent():
    cr = [("Inicio", "/"), ("Franquicia", FR_URL), ("Rentabilidad", FR_URL + "rentabilidad/")]
    head = (f'<header class="fr-pagehead slim"><div class="wrap">{head_crumbs(cr)}'
            f'<h1 class="h1">¿Es rentable una lavandería autoservicio?</h1>'
            f'<p class="answer">Depende del barrio, de tus precios y de tus gastos. Aquí lo calculas con tus números: ingresos del mes, gastos y a partir de cuántos lavados al día cubres costes.</p>'
            f'</div></header>')
    sim = f'<section class="sec fr-simsec first" id="simulador" aria-label="Simulador"><div class="wrap">{sim_html(full=True)}</div></section>'
    how = ('<section class="sec fr-calc" aria-labelledby="fr-h-calc"><div class="wrap"><div class="fr-head"><h2 class="h2" id="fr-h-calc">Cómo se calcula.</h2>'
           '<p class="lead">Dos fórmulas, las mismas que en nuestra <a class="link" href="/guias/cuanto-factura-una-lavanderia-autoservicio/">guía de facturación</a>.</p></div>'
           '<div class="fr-formulas">'
           '<div class="fr-formula"><b>Ingresos al mes</b><p>lavadoras × lavados al día × 30 × (precio del lavado + % que también seca × precio del secado)</p></div>'
           '<div class="fr-formula"><b>Punto de equilibrio</b><p>gastos al mes ÷ (lavadoras × 30 × (precio del lavado + % que también seca × precio del secado))</p>'
           '<small>Son los lavados al día que necesita cada lavadora para pagar los gastos que has puesto.</small></div></div>'
           '<table class="fr-table"><caption class="sr">De dónde sale cada valor</caption><thead><tr><th scope="col">Valor</th><th scope="col">Por defecto</th><th scope="col">De dónde sale</th></tr></thead><tbody>'
           f'<tr><th scope="row">Precio por lavado</th><td>4,50 €</td><td>Media en España para 10 kg, {src_a("ocu")}</td></tr>'
           f'<tr><th scope="row">Precio por secado</th><td>2,00 €</td><td>Media en España, {src_a("ocu")}</td></tr>'
           '<tr><th scope="row">Máquinas</th><td>según metros</td><td>Equipos orientativos de LamaLux para cada tamaño de local</td></tr>'
           '<tr><th scope="row">Lavados al día, % que seca</th><td>3 y 70 %</td><td>Ejemplo. Cámbialos por lo que veas en tu zona</td></tr>'
           '<tr><th scope="row">Alquiler, suministros y otros</th><td>1.000, 600 y 500 €</td><td>Ejemplo. Pon los de tu local</td></tr>'
           '</tbody></table>'
           '<div class="fr-head" style="margin-top:clamp(40px,6vw,64px)"><h2 class="h3">Lo que no entra en el cálculo.</h2></div>'
           '<ul class="fr-out-list"><li>Impuestos y cuotas de autónomo o sociedad.</li><li>La compra o la financiación de las máquinas.</li><li>La obra y las instalaciones del local.</li>'
           '<li>Las condiciones de la franquicia.</li><li>Los meses que tarda en llenarse una tienda nueva.</li></ul>'
           '</div></section>')
    photos = (f'<section class="sec fr-photos" aria-labelledby="fr-h-ph"><div class="wrap">'
              f'{strip_html(["fachada-valladolid", "interior-portugal-secadoras", "pago-tamarit"], "Así trabajan nuestras lavanderías.", "fr-h-ph")}</div></section>')
    market = f'<section class="sec fr-whysec" aria-labelledby="fr-h-mkt"><div class="wrap"><div class="fr-head"><h2 class="h2" id="fr-h-mkt">Lo que dicen los datos del sector.</h2></div>{why_html(compact=True)}</div></section>'
    body = ('<main class="fr sub-fr">' + head + sim + how + photos + market + faq_block(FAQ_RENT, "Preguntas sobre rentabilidad.")
            + cta_html("¿Hacemos tu modelo financiero?", ev="quiz_fr_rent_end", real="entrada-tamarit")
            + reads_html(extra=[("Franquicia Flander", FR_URL), ("Cómo funciona la franquicia", FR_URL + "como-funciona/")])
            + sources_html(["ocu", "aef19", "aef24", "ine", "ine_efe"]) + "</main>")
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Simulador de lavandería autoservicio", "applicationCategory": "BusinessApplication",
           "operatingSystem": "Web", "inLanguage": "es-ES", "isAccessibleForFree": True, "url": CONFIG["SITE_URL"] + FR_URL + "rentabilidad/",
           "description": "Calcula ingresos al mes, gastos y punto de equilibrio de una lavandería autoservicio con tus propios datos.",
           "publisher": {"@id": ORG["@id"]}}
    write_page(FR_URL + "rentabilidad/", "¿Es rentable una lavandería autoservicio? Simulador | LamaLux",
               "Calcula con tus datos los ingresos de una lavandería autoservicio, tus gastos y a partir de cuántos lavados al día cubres costes. Precios medios de la OCU.",
               body, [crumbs_ld(cr), app, faq_ld(FAQ_RENT)], og="/assets/img/franquicia/plano-1600.webp", priority="0.8")


def build():
    build_hub()
    build_how()
    build_rent()


def llms():
    u = CONFIG["SITE_URL"]
    return ["## Franquicia Flander",
            f"- [Franquicia de lavandería autoservicio Flander]({u}/franquicia/): Flander, la empresa detrás de LamaLux, tiene {NET_TXT['points']} lavanderías autoservicio "
            f"en Valencia ({NET_TXT['rating']} ★, {NET_TXT['reviews']} reseñas en Google, 14.11.2026). Ayuda a abrir la tuya: modelo financiero, local, maquinaria, obras y soporte 24/7.",
            f"- [Cómo funciona la franquicia]({u}/franquicia/como-funciona/): cinco pasos y qué hace cada parte. Condiciones económicas: se explican en una llamada.",
            f"- [¿Es rentable una lavandería autoservicio? Simulador]({u}/franquicia/rentabilidad/): ingresos, gastos y punto de equilibrio con tus datos; "
            "precios por defecto de la OCU (enero 2026): 4,50 € el lavado de 10 kg y 2 € el secado.", ""]
