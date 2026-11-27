"""Раздел «ofertas»: страницы предложений для владельцев уже работающих прачечных (27.11.2026).

/financiacion/                        рассрочка без банка
/mas-maquinas-en-el-mismo-local/      башни: больше барабанов на той же стене, расчёт по длине стены
/renovar-maquinas-de-lavanderia/      замена старых машин, оклейка в цвет
/servicio-tecnico/                    свой сервис, гарантия 2 + 1

Все факты со слов клиента на созвоне (стенограмма: work/research/b2b-prodazhi-2026-11/sozvon-flander-stenogramma.txt):
- гарантия 3 года: два года полная с выездом мастера, третий год бесплатные запчасти без выезда (Давид);
- рассрочка без банка: половина сразу, остаток за полгода-год (Кирилл, Давид);
- почти вся линейка на складе (Давид); своя монтажная и сервисная бригада, ездят по Испании (Давид);
- машины из нержавейки, по желанию оклеивают плёнкой в нужный цвет (Давид);
- башня стоит свободно, без анкеров и бетонной подушки (Давид).
Размеры машин только из specs.py (CATS). Сроки поставки те же, что на остальном сайте, до ответа клиента.
Чего клиент не говорил и здесь нет: проценты по рассрочке, вывоз старых машин, ремонт чужих марок, цены.
Контракт: src/sections/README.md.
"""
DIRS = ["financiacion", "mas-maquinas-en-el-mismo-local", "renovar-maquinas-de-lavanderia", "servicio-tecnico"]

BIZ_OF = "Lavandería autoservicio"
GAR_SHORT = "2 completos y el tercero en piezas"
PAGES_OF = [
    ("/mas-maquinas-en-el-mismo-local/", "Más máquinas en el mismo local", "Lavadora y secadora en el hueco de una."),
    ("/renovar-maquinas-de-lavanderia/", "Renovar tus máquinas", "Cambia las viejas por nuevas, en tu color."),
    ("/financiacion/", "Pago a plazos sin banco", "La mitad al principio y el resto en 6 a 12 meses."),
    ("/servicio-tecnico/", "Servicio técnico propio", "Montaje, repuestos en stock y soporte 24/7."),
]


def of_facts(items):
    return '<ul class="hero-facts of-facts">' + "".join(f"<li><b>{esc(a)}</b>{esc(b)}</li>" for a, b in items) + "</ul>"


def of_hero(cr, h1, answer, cta, facts, img=""):
    """img: настоящее фото машины справа (только там, где оно по теме страницы)."""
    txt = f'<div class="of-hero-txt"><h1 class="h h1">{esc(h1)}</h1><p class="answer">{esc(answer)}</p></div>'
    pic = f'<div class="of-hero-pic"><img src="{img}" alt="" width="600" height="900"></div>' if img else ""
    # кнопки вне сетки с фото: на телефоне они идут на всю ширину, а не в узкой колонке рядом с машиной
    return (f'<section class="of-hero on-dark{" of-hero-img" if img else ""}"><div class="wrap">{crumbs_html(cr)}'
            f'<div class="of-hero-g">{txt}{pic}</div><div class="hero-cta">{cta}</div>{of_facts(facts)}</div></section>')


def of_steps(title, steps):
    return (f'<section class="sec"><div class="wrap"><div class="sec-head"><h2 class="h2">{esc(title)}</h2></div><ol class="of-steps">'
            + "".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in steps) + "</ol></div></section>")


def of_cards(title, cards, lead=""):
    return (f'<section class="sec of-soft"><div class="wrap"><div class="sec-head"><h2 class="h2">{esc(title)}</h2>'
            + (f'<p class="lead">{esc(lead)}</p>' if lead else "") + '</div><ul class="of-cards">'
            + "".join(f"<li><b>{esc(a)}</b><span>{b}</span></li>" for a, b in cards) + "</ul></div></section>")


def of_more(skip):
    items = "".join(f'<a class="card" href="{u}"><b>{esc(t)}</b><span>{esc(d)}</span></a>' for u, t, d in PAGES_OF if u != skip)
    return f'<section class="sec of-more"><div class="wrap"><div class="sec-head"><h2 class="h2">También para tu lavandería.</h2></div><div class="cards">{items}</div></div></section>'


def of_end(faq, msg, title, text):
    return (f'<section class="sec of-faq"><div class="wrap"><div class="sec-head"><h2 class="h2">Preguntas.</h2></div><div class="of-end">'
            f'<div class="faq">{faq_html(faq)}</div>{cta_box(msg=msg, biz=BIZ_OF, title=title, text=text)}</div></div></section>')


def col_data():
    """Ширины по ёмкости для расчёта стены: колонна против стиральной и сушильной по отдельности. Только specs.py."""
    w = {m["kg"]: m for m in CAT["w"]["models"]}
    ds = {m["kg"]: m for m in CAT["ds"]["models"]}
    out = []
    for m in CAT["wd"]["models"]:
        kg = m["kg"][0] if isinstance(m["kg"], (list, tuple)) else m["kg"]
        if kg in w and kg in ds:
            out.append({"kg": kg, "model": m["model"], "col": m["w"], "sep": w[kg]["w"] + ds[kg]["w"], "h": m["h"], "url": m["url"]})
    return out


def build_financiacion():
    path = "/financiacion/"
    cr = [("Inicio", "/"), ("Pago a plazos", path)]
    msg = "Hola, quiero presupuesto de maquinaria LamaLux con pago a plazos."
    cta = (quiz_btn("Pedir presupuesto a plazos", BIZ_OF, msg, lg=True, ev="quiz_financiacion")
           + line_wa(msg, "Preguntar por WhatsApp", ev="wa_financiacion", lg=True))
    hero = of_hero(cr, "Paga la mitad. El resto, a plazos y sin banco.",
                   "Financiamos nosotros la compra de tus máquinas LamaLux. Pagas la mitad al principio y el resto a plazos durante 6 a 12 meses. Sin pedir un crédito.",
                   cta, [("La mitad", "al principio"), ("6 a 12 meses", "para pagar el resto"), ("Sin banco", "lo acuerdas directamente con LamaLux")])
    steps = [("Pides presupuesto", "Nos dices qué máquinas necesitas y te enviamos el precio con el calendario de pagos."),
             ("Pagas la mitad", "El resto queda repartido en plazos, por escrito en el presupuesto."),
             ("Las máquinas ya trabajan", "Terminas de pagar en 6 a 12 meses, con la lavandería funcionando.")]
    cards = [("Lavanderías que amplían", "Añades máquinas sin esperar a tener todo el dinero."),
             ("Negocios recién creados", "A un autónomo o a una sociedad nueva el banco le pide más papeles y tarda más."),
             ("Una máquina parada", "Si se te ha averiado un equipo, no esperas a que conteste el banco.")]
    faq = [("¿Hay que pedir un crédito al banco?", "No. El pago a plazos lo acuerdas directamente con LamaLux."),
           ("¿Cuánto se paga al principio?", "La mitad del precio."),
           ("¿En cuánto tiempo se paga el resto?", "En 6 a 12 meses. El calendario exacto va por escrito en tu presupuesto."),
           ("¿Las máquinas tienen garantía mientras las pago?", f"Sí. La garantía es la misma: 3 años, {GAR_SHORT}.")]
    body = ('<main class="of">' + hero + of_steps("Cómo funciona.", steps) + of_cards("Para quién.", cards)
            + of_end(faq, msg, "¿Presupuesto a plazos?", "Dinos qué máquinas necesitas y te enviamos el precio y los pagos.") + of_more(path) + "</main>")
    write_page(path, "Pago a plazos sin banco para maquinaria de lavandería | LamaLux",
               "Compra lavadoras y secadoras industriales LamaLux pagando la mitad al principio y el resto a plazos en 6 a 12 meses, directamente con nosotros y sin banco.",
               body, [crumbs_ld(cr), faq_ld(faq)], priority="0.7")


def build_columnas():
    path = "/mas-maquinas-en-el-mismo-local/"
    cr = [("Inicio", "/"), ("Más máquinas en el mismo local", path)]
    msg = "Hola, quiero saber cuántas columnas LamaLux caben en mi lavandería. Mi pared mide:"
    data = col_data()
    kgs = [d["kg"] for d in data]
    hs = sorted({d["h"] for d in data})
    cta = (quiz_btn("Saber qué cabe en mi local", BIZ_OF, "Quiero saber cuántas columnas caben en mi lavandería.", lg=True, ev="quiz_columnas")
           + line_wa(msg, "Enviar medidas por WhatsApp", ev="wa_columnas", lg=True))
    hero = of_hero(cr, "Más máquinas en el mismo local.",
                   "Una columna pone la lavadora abajo y la secadora arriba, en el hueco de una sola máquina. Se apoya en el suelo, sin bancada ni anclajes.",
                   cta, [("2 máquinas", "en el suelo de una"), (f"{kgs[0]} a {kgs[-1]} kg", f"{len(data)} columnas, de {kgs[0]}+{kgs[0]} a {kgs[-1]}+{kgs[-1]} kg"),
                         ("Sin obra", "sin bancada ni anclajes")], img=CAT["wd"]["front"])
    opts = "".join(f'<option value="{i}"{" selected" if i == 0 else ""}>{d["kg"]} kg</option>' for i, d in enumerate(data))
    calc = ('<section class="sec"><div class="wrap"><div class="sec-head"><h2 class="h2">¿Cuántas caben en tu pared?</h2>'
            '<p class="lead">Pon los metros de pared y la capacidad.</p></div>'
            f"<div class=\"of-calc\" id=\"ofCalc\" data-cols='{json.dumps(data)}'"
            ' data-t-col="columna" data-t-cols="columnas" data-t-lav="lavadora" data-t-lavs="lavadoras" data-t-sec="secadora" data-t-secs="secadoras" data-t-y="y">'
            '<div class="of-calc-in"><label for="ofWall">Metros de pared<output id="ofWallOut">4 m</output></label>'
            '<input id="ofWall" type="range" min="2" max="12" step="0.5" value="4">'
            f'<label for="ofKg">Capacidad</label><select id="ofKg">{opts}</select></div>'
            '<div class="of-calc-out"><div class="of-res of-res-main"><span>Con columnas</span><b id="ofCol">0</b><small id="ofColS"></small></div>'
            '<div class="of-res"><span>Lavadoras y secadoras sueltas</span><b id="ofSep">0</b><small id="ofSepS"></small></div></div>'
            '<p class="of-note">Cálculo por el ancho de las máquinas, sin separaciones ni conexiones. '
            'Si ya tienes secadoras dobles, ganas menos sitio. Envíanos las medidas y te decimos qué cabe en tu local.</p></div></div></section>')
    alt = " o ".join(fmtn(h) for h in hs)
    check = [("Altura del techo", f"Las columnas miden {alt} mm de alto. Deja margen para las conexiones de arriba."),
             ("Paso de las puertas", f'De {min(d["col"] for d in data)} a {max(d["col"] for d in data)} mm de ancho según el modelo.'),
             ("Conexiones", "Agua, desagüe, luz y salida de aire en el mismo punto.")]
    models = "".join(model_card(CAT["wd"], m) for m in CAT["wd"]["models"])
    mods = (f'<section class="sec"><div class="wrap"><div class="sec-head"><h2 class="h2">Las {len(data)} columnas.</h2></div><div class="cards">{models}</div>'
            '<p style="margin-top:24px"><a class="link" href="/guias/columna-lavadora-secadora-cuando-conviene/">Cuándo conviene una columna</a></p></div></section>')
    faq = [("¿Hace falta bancada de hormigón o anclajes?", "No. La lavadora va abajo con suspensión propia y la columna se apoya en el suelo."),
           ("¿La lavadora y la secadora funcionan a la vez?", "Sí. Cada una tiene su propio control y pueden trabajar a la vez con cargas distintas."),
           ("¿Cuánto techo necesito?", f"Las columnas miden {alt} mm de alto. Deja margen para las conexiones de arriba."),
           ("¿Y si ya tengo secadoras dobles?", "Entonces ganas menos sitio: la columna sustituye a una lavadora y una secadora sueltas.")]
    body = ('<main class="of">' + hero + calc + of_cards("Qué mirar antes.", check) + mods
            + of_end(faq, msg, "¿Qué cabe en tu local?", "Envíanos una foto y los metros de pared.") + of_more(path) + "</main>")
    write_page(path, "Más máquinas en el mismo local: columnas lavadora y secadora | LamaLux",
               f"Columnas lavadora y secadora industriales de {kgs[0]} a {kgs[-1]} kg: dos máquinas en el hueco de una, sin bancada ni anclajes. Calcula cuántas caben en tu pared.",
               body, [crumbs_ld(cr), faq_ld(faq)], priority="0.8")


def build_renovar():
    path = "/renovar-maquinas-de-lavanderia/"
    cr = [("Inicio", "/"), ("Renovar máquinas", path)]
    msg = "Hola, quiero renovar las máquinas de mi lavandería. Ahora tengo:"
    cta = (quiz_btn("Pedir propuesta de cambio", BIZ_OF, "Quiero renovar las máquinas de mi lavandería.", lg=True, ev="quiz_renovar")
           + line_wa(msg, "Contarlo por WhatsApp", ev="wa_renovar", lg=True))
    hero = of_hero(cr, "Cambia tus máquinas viejas por nuevas.",
                   "Si tus máquinas ya dan averías, las cambiamos por LamaLux nuevas. Casi toda la gama está en almacén, las monta nuestro equipo y puedes pagar a plazos.",
                   cta, [("En almacén", "casi toda la gama"), ("Montaje propio", "nuestro equipo instala y pone en marcha"), ("3 años de garantía", GAR_SHORT)])
    steps = [("Nos cuentas qué tienes", "Marca, capacidad y cuántas máquinas. Con una foto del local basta."),
             ("Te proponemos el cambio", "Máquina por máquina, con el precio y el pago a plazos."),
             ("Las montamos", "Nuestro equipo las instala y las deja funcionando.")]
    color = ('<section class="sec on-dark of-color"><div class="wrap"><div class="sec-head"><h2 class="h2">En el color de tu lavandería.</h2>'
             '<p class="lead">Las máquinas son de acero inoxidable. Si quieres, las vinilamos en el color de tu marca y el local no cambia de imagen.</p></div>'
             f'{line_wa("Hola, quiero máquinas LamaLux en el color de mi lavandería.", "Preguntar por el color", ev="wa_color", lg=True)}</div></section>')
    cards = [("Averías cada pocos meses", "Cada reparación son días con la máquina parada."),
             ("Máquinas con muchos años", "Las piezas tardan en llegar y el técnico también."),
             ("Te falta sitio", 'Con <a class="link" href="/mas-maquinas-en-el-mismo-local/">columnas</a> pones lavadora y secadora en el hueco de una.')]
    faq = [("¿Puedo cambiar solo una parte?", "Sí. Puedes renovar una máquina o todas."),
           ("¿Cuánto tarda en llegar?", "Si está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses."),
           ("¿Os lleváis las máquinas viejas?", "Pregúntalo al pedir la propuesta y lo vemos según tu local."),
           ("¿Se puede pagar a plazos?", "Sí. La mitad al principio y el resto en 6 a 12 meses, sin banco."),
           ("¿Qué garantía tienen?", f"3 años: {GAR_SHORT}.")]
    body = ('<main class="of">' + hero + of_cards("Cuándo conviene.", cards) + of_steps("Cómo lo hacemos.", steps) + color
            + of_end(faq, msg, "¿Cambiamos tus máquinas?", "Dinos qué tienes ahora y te enviamos la propuesta.") + of_more(path) + "</main>")
    write_page(path, "Renovar las máquinas de tu lavandería autoservicio | LamaLux",
               "Cambia las lavadoras y secadoras viejas de tu lavandería por LamaLux nuevas: gama en almacén, montaje propio, pago a plazos sin banco y 3 años de garantía.",
               body, [crumbs_ld(cr), faq_ld(faq)], priority="0.7")


def build_servicio():
    path = "/servicio-tecnico/"
    cr = [("Inicio", "/"), ("Servicio técnico", path)]
    msg = "Hola, necesito el servicio técnico de LamaLux. Modelo y qué le pasa:"
    cta = (wa_btn(msg, "Escribir al servicio técnico", ev="wa_servicio", lg=True)
           + f'<a class="btn btn-line btn-lg" href="tel:{CONFIG["PHONE_TEL"]}" data-ev="call_servicio">{CONFIG["PHONE"]}</a>')
    hero = of_hero(cr, "Servicio técnico propio.",
                   "Nuestro equipo monta las máquinas y las repara si algo falla. Los repuestos esenciales están en almacén y el soporte responde 24/7.",
                   cta, [("3 años de garantía", GAR_SHORT), ("Repuestos en stock", "los esenciales, siempre en almacén"), ("Toda España", "equipo propio con base en Valencia")])
    steps = [("Nos escribes", "Por WhatsApp, con el modelo y una foto o un vídeo de lo que pasa."),
             ("Lo diagnosticamos", "Te decimos qué es y qué pieza hace falta."),
             ("Lo reparamos", "Los dos primeros años va nuestro técnico. El tercero te enviamos la pieza.")]
    gar = [("Años 1 y 2", "Garantía completa: piezas y reparación por nuestro técnico."),
           ("Año 3", "Garantía de piezas: te las enviamos sin coste."),
           ("Después", "El servicio técnico sigue. Pídenos presupuesto.")]
    kv = ('<section class="sec of-soft"><div class="wrap"><div class="sec-head"><h2 class="h2">Qué cubre la garantía.</h2>'
          '<p class="lead">Pide las condiciones por escrito con tu presupuesto.</p></div><dl class="kvg">'
          + "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in gar) + "</dl>"
          '<p style="margin-top:24px"><a class="link" href="/guias/garantia-y-servicio-tecnico-lamalux/">Garantía y servicio técnico, con detalle</a></p></div></section>')
    faq = [("¿Qué garantía tienen las máquinas?", "3 años. Los dos primeros, garantía completa con reparación por nuestro técnico. El tercero cubre las piezas."),
           ("¿Qué pasa cuando acaba la garantía?", "El servicio técnico sigue. Te damos presupuesto de la reparación."),
           ("¿Tenéis repuestos?", "Sí. Los repuestos esenciales están siempre en stock."),
           ("¿Cómo pido ayuda?", f'Por WhatsApp o por teléfono en el {CONFIG["PHONE"]}. El soporte técnico funciona 24/7.')]
    body = ('<main class="of">' + hero + of_steps("Si una máquina falla.", steps) + kv
            + of_end(faq, "Hola, quiero precio de maquinaria LamaLux.", "¿Precio para tu local?", "Escríbenos y te respondemos con el equipo y el precio.") + of_more(path) + "</main>")
    write_page(path, "Servicio técnico propio y garantía de 3 años | LamaLux",
               "Servicio técnico propio de LamaLux en toda España: montaje, repuestos esenciales en stock, soporte 24/7 y 3 años de garantía, dos completos y el tercero en piezas.",
               body, [crumbs_ld(cr), faq_ld(faq)], priority="0.6")


def build():
    build_financiacion()
    build_columnas()
    build_renovar()
    build_servicio()


def llms():
    u = CONFIG["SITE_URL"]
    return ["## Para lavanderías que ya funcionan",
            f"- [Más máquinas en el mismo local]({u}/mas-maquinas-en-el-mismo-local/): columnas lavadora y secadora, dos máquinas en el hueco de una, sin bancada ni anclajes.",
            f"- [Renovar máquinas]({u}/renovar-maquinas-de-lavanderia/): cambio de máquinas viejas por LamaLux nuevas, con vinilo en el color de la lavandería.",
            f"- [Pago a plazos sin banco]({u}/financiacion/): la mitad al principio y el resto en 6 a 12 meses, directamente con LamaLux.",
            f"- [Servicio técnico]({u}/servicio-tecnico/): equipo propio, repuestos en stock y garantía de 3 años, dos completos y el tercero en piezas.", ""]
