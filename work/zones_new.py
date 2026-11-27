def ordinal(n):
    return f"{n}.ª"


def dens_txt(d):
    return fmtn(round(d))


ALL_CITIES = GEO["cities"]
DENS_RANK = {c["slug"]: k + 1 for k, c in enumerate(sorted(ALL_CITIES, key=lambda c: -c["dens"]))}
N_CITIES = len(ALL_CITIES)
BY_NAME = {c["name"]: c for c in ALL_CITIES}
TOWNHALL = {"Cataluña": "Ajuntament", "Islas Baleares": "Ajuntament", "Galicia": "Concello"}


def rank_in(ct, group):
    """Позиция по населению среди городов группы; только если город ≥ 50 тыс. (тогда все крупнее точно в данных)."""
    if ct["pop"] < 50000:
        return None
    return sorted(group, key=lambda c: -c["pop"]).index(ct) + 1


def profile(ct):
    """Какой пак первым и почему: только из данных города. Возвращает {pack_name: (score, reason)}."""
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
        sc["Hotel o restaurante"][1] = f"{nm} está junto a {ct['sea']}: si llevas un hotel, apartamentos turísticos o un restaurante, la ropa de cama y la mantelería se lavan mejor en casa."
        if not ct["unis"]:
            sc["Hostel o residencia"] = [3, f"Junto a {ct['sea']}, para apartamentos turísticos y hostels: columnas lavadora-secadora que ocupan el suelo de una máquina."]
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
    if rk_r == 1:
        out.append(f"Es la ciudad más poblada de {rname}.")
    elif rk_r:
        out.append(f"Es la {ordinal(rk_r)} ciudad más poblada de {rname}" + (f" y la {ordinal(rk_p)} de la provincia de {ct['prov']}." if rk_p and rk_p > 1 and len(prov_group) > 1 else "."))
    out.append(f"{fmtn(ct['pop'])} habitantes en {fmtn(round(ct['area']))} km²: {dens_txt(ct['dens'])} por km².")
    if ct["elev"] is not None and ct["elev"] >= 500:
        out.append(f"Está a {fmtn(round(ct['elev']))} m de altitud: inviernos fríos y ropa que seca mal al aire, así que las secadoras trabajan más.")
    elif ct["sea"]:
        out.append(f"Ciudad costera, junto a {ct['sea']}: humedad alta, la ropa tarda en secar al aire.")
    if ct["unis"]:
        out.append(f"Universidades: {', '.join(ct['unis'][:4])}{' y otras' if len(ct['unis']) > 4 else ''}.")
    if ct["alias"] and ct["alias"].lower() != nm.lower():
        out.append(f"También se escribe {ct['alias']}.")
    if ct["d_madrid"] > 5:
        out.append(f"A {fmtn(ct['d_madrid'])} km de Madrid en línea recta.")
    return out


def pack_cards(ct, sc):
    nm = ct["name"]
    order = sorted(PACKS, key=lambda p: -sc[p[0]][0])
    html_ = ""
    for k, (name, size, items, img, biz) in enumerate(order):
        msg = f"Hola, quiero el precio del pack «{name}» para un local en {nm}: {plan_text(items)}."
        reason = sc[name][1]
        html_ += (f'<article class="pack{" top" if k == 0 else ""}"><div class="body">' + ('<span class="badge">Recomendado para ' + esc(nm) + '</span>' if k == 0 else "")
                  + f'<h3>{name}</h3><p class="size">{size}</p>' + (f'<p class="why">{esc(reason)}</p>' if reason else "")
                  + f'<ul>{plan_list(items)}</ul><div class="acts">{quiz_btn("Pedir precio", biz, msg, items, ev="quiz_city_pack")}</div></div></article>')
    return html_, order[0][0]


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
    if ct["elev"] is not None and ct["elev"] >= 600:
        faq.append((f"¿Cuántas secadoras necesito en {nm}?", f"A {fmtn(round(ct['elev']))} m de altitud la ropa seca peor al aire en invierno: cuenta con una secadora doble por cada dos lavadoras, o algo más."))
    faq.append((f"¿Cuánto tarda la maquinaria en llegar a {nm}?", "Si está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses. El plazo hasta tu local te lo confirmamos con el presupuesto."))
    return faq


def build_zones():
    hub = ""
    for name, r in sorted(REGIONS.items(), key=lambda kv: -kv[1]["pop"]):
        cs = r["cities"]
        hub += f'<a class="card" href="{r["url"]}"><b>{name}</b><span>{fmtn(r["pop"])} habitantes, {len(cs)} ciudades</span></a>'
        provs = sorted({c["prov"] for c in cs})
        cities = "".join(f'<a class="card" href="{c["url"]}"><b>{c["name"]}</b><span>{fmtn(c["pop"])} hab., {dens_txt(c["dens"])} por km²</span></a>' for c in cs)
        cr = [("Inicio", "/"), ("Zonas", "/zonas/"), (name, r["url"])]
        dens_r = r["pop"] / r["area"] if r.get("area") else None
        coast = [c for c in cs if c["sea"]]
        unis = sorted({u for c in cs for u in c["unis"]})
        densest = max(cs, key=lambda c: c["dens"])
        high = max(cs, key=lambda c: c["elev"] or 0)
        lines = [f"Las ciudades más pobladas son {', '.join(c['name'] for c in cs[:3])}." if len(cs) >= 3 else f"La ciudad principal es {cs[0]['name']}.",
                 f"La más densa es {densest['name']}, con {dens_txt(densest['dens'])} habitantes por km²." if len(cs) > 1 else ""]
        if coast:
            lines.append(f"{len(coast)} de sus {len(cs)} ciudades están en la costa: pisos turísticos, hoteles y humedad que hace necesarias las secadoras.")
        if high["elev"] and high["elev"] >= 500:
            lines.append(f"{high['name']} está a {fmtn(round(high['elev']))} m de altitud, con inviernos en los que la ropa seca mal al aire.")
        if unis:
            lines.append(f"Tiene {len(unis)} universidades presenciales en estas ciudades, con residencias y pisos de estudiantes.")
        isl = name in ISLANDS
        faq = [(f"¿Enviáis máquinas a {name}?", f"Escríbenos con la dirección del local y te confirmamos plazo y coste de envío{' a ' + name if isl else ''} junto con el presupuesto."),
               (f"¿Qué licencia necesito para una lavandería en {name}?", "La actividad se tramita en el ayuntamiento del municipio, con licencia o declaración responsable según el caso. Las instalaciones de gas las hace un instalador autorizado."),
               ("¿Cuánto tarda la maquinaria?", "Si está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses. El plazo hasta tu local te lo confirmamos con el presupuesto.")]
        stats = (f'<div class="stat"><b>{fmtn(r["pop"])}</b><span>habitantes ({r["year"]})</span></div>'
                 + (f'<div class="stat"><b>{fmtn(round(dens_r))}</b><span>habitantes por km²</span></div>' if dens_r else "")
                 + f'<div class="stat"><b>{len(provs)}</b><span>{"provincia" if len(provs) == 1 else "provincias"}</span></div>'
                 + f'<div class="stat"><b>{len(cs)}</b><span>ciudades en esta guía</span></div>')
        sede = '<p>Nuestra sede está en Valencia.</p>' if name == "Comunidad Valenciana" else ""
        body = main_wrap(
            crumbs_html(cr) + f'<div class="page-head solo"><h1 class="h h1">Maquinaria para lavanderías en {name}</h1>'
            f'<p class="answer">LamaLux vende lavadoras industriales de 13 a 45 kg, secadoras y columnas para lavanderías autoservicio, hostels, residencias y hoteles de {name}. Pide precio y te confirmamos el plazo de entrega hasta tu local.</p>'
            f'<div class="stat-row">{stats}</div><div class="cta-row">{quiz_btn("Pedir precio", "", f"Local en {name}.", lg=True)}</div></div>'
            f'<div class="prose" style="margin-bottom:28px">' + "".join(f"<p>{esc(x)}</p>" for x in lines if x) + sede + '</div>'
            f'<h2 class="h h3">Ciudades de {name}</h2><div class="cards" style="margin-top:16px">{cities}</div>'
            f'<div class="blk layout"><div class="prose"><h2>Provincias</h2><p>{", ".join(provs)}.</p><h2>Preguntas</h2><div class="faq">{faq_html(faq)}</div>'
            f'<p class="src">Datos: INE y Wikidata, último dato disponible.</p></div><aside class="aside">{cta_box(f"Hola, quiero precio de maquinaria para un local en {name}.")}</aside></div>')
        write_page(r["url"], f"Maquinaria de lavandería en {name} | LamaLux",
                   f"Lavadoras y secadoras industriales para lavanderías en {name}: {', '.join(c['name'] for c in cs[:3])} y más. Precio y plazo hasta tu local.",
                   body, [crumbs_ld(cr), faq_ld(faq)], priority="0.6")
        for ct in cs:
            build_city(ct, r, name)
    top = "".join(f'<a href="{c["url"]}">{c["name"]}</a>' for c in sorted(GEO["cities"], key=lambda c: -c["pop"])[:40])
    cr = [("Inicio", "/"), ("Zonas", "/zonas/")]
    write_page("/zonas/", "Maquinaria de lavandería en toda España | LamaLux",
               "Lavadoras y secadoras industriales LamaLux para lavanderías en todas las comunidades autónomas y ciudades principales de España.",
               main_wrap(crumbs_html(cr) + '<div class="page-head solo"><h1 class="h h1">Zonas de España</h1><p class="answer">Elige tu comunidad o tu ciudad. Para cualquier local te proponemos el equipo y te confirmamos el plazo de entrega hasta allí.</p></div>'
                         f'<div class="cards">{hub}</div><div class="blk"><h2 class="h h3">Ciudades más buscadas</h2><div class="chips-list">{top}</div></div>'),
               [crumbs_ld(cr)], priority="0.7")


def build_city(ct, r, rname):
    nm = ct["name"]
    cr = [("Inicio", "/"), ("Zonas", "/zonas/"), (rname, r["url"]), (nm, ct["url"])]
    sc = profile(ct)
    packs, best = pack_cards(ct, sc)
    facts = facts_list(ct, r, rname)
    faq = city_faq(ct, rname, best)
    th = TOWNHALL.get(ct["ccaa"], "Ayuntamiento")
    near = []
    for dkm, n in ct["near"]:
        o = BY_NAME.get(n)
        near.append(f'<a href="{o["url"]}">{esc(n)} <span class="src">{dkm} km</span></a>' if o else f"<span>{esc(n)} ({dkm} km)</span>")
    web = ct.get("web")
    web_html = (f'<p>El trámite de actividad lo consultas en la web del {th} de {esc(nm)}: '
                f'<a class="link" href="{esc(web)}" target="_blank" rel="nofollow noopener">{esc(re.sub(r"^https?://(www\\.)?", "", web).rstrip("/"))}</a>.</p>') if web else ""
    sede = ("Nuestra sede está en la propia Valencia, en la Avenida Burjassot." if nm == "Valencia"
            else f"Nuestra sede está en Valencia, a {fmtn(ct['d_sede'])} km de {nm} en línea recta.")
    lead = (f"LamaLux vende lavadoras industriales de 13 a 45 kg, secadoras y columnas para lavanderías de {nm}. "
            f"Para {nm} recomendamos empezar por el pack «{best}». Pide precio y te lo ajustamos a tu local.")
    stats = (f'<div class="stat"><b>{fmtn(ct["pop"])}</b><span>habitantes (INE, {ct["year"]})</span></div>'
             f'<div class="stat"><b>{dens_txt(ct["dens"])}</b><span>habitantes por km²</span></div>'
             + (f'<div class="stat"><b>{len(ct["unis"])}</b><span>{"universidad" if len(ct["unis"]) == 1 else "universidades"}</span></div>' if ct["unis"]
                else f'<div class="stat"><b>{fmtn(round(ct["elev"] or 0))} m</b><span>de altitud</span></div>')
             + f'<div class="stat"><b>{esc(ct["prov"])}</b><span>{"capital de provincia" if ct["capital"] else "provincia"}</span></div>')
    body = main_wrap(
        crumbs_html(cr) + f'<div class="page-head solo"><h1 class="h h1">Lavadoras industriales y maquinaria de lavandería en {nm}</h1>'
        f'<p class="answer">{esc(lead)}</p><div class="stat-row">{stats}</div>'
        f'<div class="cta-row">{quiz_btn("Pedir precio para " + nm, "", f"Local en {nm}.", lg=True, ev="quiz_city")}</div></div>'
        f'<div class="layout"><div class="prose"><h2 style="margin-top:0">Cómo es {nm} para una lavandería</h2><ul>{"".join(f"<li>{esc(x)}</li>" for x in facts)}</ul></div>'
        f'<aside class="aside">{cta_box(f"Hola, quiero precio de maquinaria para un local en {nm}.", title="Precio para " + nm)}</aside></div>'
        f'<div class="blk"><h2 class="h h3">Packs para {nm}, en orden de prioridad</h2><div class="pack-grid" style="margin-top:16px">{packs}</div></div>'
        f'<div class="blk layout"><div class="prose"><h2>Abrir una lavandería en {nm}</h2><ol>'
        f'<li>Busca el local y mira tomas de agua, luz y gas, y por dónde sacar el aire de las secadoras.</li>'
        f'<li>Consulta en el {th} de {esc(nm)} qué trámite pide tu actividad.</li><li>Nos mandas metros y fotos y te proponemos máquinas y precio.</li>'
        f'<li>Pago, envío e instalación hasta la primera colada.</li></ol>{web_html}<p>{esc(sede)}</p>'
        f'<h2>Preguntas</h2><div class="faq">{faq_html(faq)}</div><p class="src">Datos: INE ({ct["year"]}) y Wikidata. Distancias en línea recta.</p></div>'
        f'<aside class="aside"><div class="aside-links"><b>Ciudades cerca de {nm}</b>{"".join(near)}</div>'
        f'<div class="aside-links"><b>{esc(rname)}</b><a href="{r["url"]}">Todas las ciudades</a></div></aside></div>'
        '<div class="blk"><h2 class="h h3">Guías útiles</h2><div class="cards">'
        + "".join(guide_card(GUIDES[s]) for s in (["lavanderia-para-residencias-de-estudiantes"] if ct["unis"] else [])
                  + (["lavanderia-para-hostels-y-apartamentos-turisticos"] if ct["sea"] else [])
                  + ["como-montar-una-lavanderia-autoservicio", "licencias-para-abrir-una-lavanderia-autoservicio", "cuantas-lavadoras-y-secadoras-necesita-una-lavanderia"] if s in GUIDES)
        + "</div></div>")
    alias = f" ({ct['alias']})" if ct.get("alias") and ct["alias"].lower() != nm.lower() else ""
    write_page(ct["url"], f"Lavadoras industriales en {nm} | LamaLux",
               f"Maquinaria de lavandería en {nm}{alias}: recomendamos el pack «{best}». {fmtn(ct['pop'])} habitantes, {dens_txt(ct['dens'])} por km². Precio por WhatsApp."[:158],
               body, [crumbs_ld(cr), faq_ld(faq)], index=CONFIG["INDEX_CITIES"], data_extra={"city": nm}, priority="0.5")
