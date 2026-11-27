"""Раздел «referidos»: /programa-de-referidos/. Рекомендуешь клиента, получаешь вознаграждение.

Сумму и условия владелец ещё не назвал (14.11.2026). Пока REF["reward"] пустой, страница не называет цифр:
обещает только то, что условия сообщат до передачи контакта. Когда владелец ответит, вписать сюда.
Контракт: src/sections/README.md.
"""
DIRS = ["programa-de-referidos"]

REF = {
    "reward": None,      # например: "300 € por cada lavandería que compre" (только от владельца)
    "when": None,        # когда платят: "cuando el cliente paga la máquina"
    "who": None,         # кто может участвовать, если есть ограничения
}

WHO = [
    ("Instaladores y fontaneros", "Ves locales que se reforman para lavandería, hostel o gimnasio."),
    ("Electricistas y técnicos de gas", "Te piden presupuesto para tomas de lavadoras y secadoras."),
    ("Agentes de locales comerciales", "Alquilas o vendes locales a quien quiere montar un negocio."),
    ("Gestorías y asesores", "Tus clientes te preguntan qué negocio abrir y cuánto cuesta."),
    ("Proveedores de hostelería", "Visitas hoteles, hostels, residencias y restaurantes cada semana."),
    ("Dueños de lavanderías", "Un conocido quiere abrir la suya y te pregunta por las máquinas."),
]


def build():
    cr = [("Inicio", "/"), ("Programa de referidos", "/programa-de-referidos/")]
    reward = esc(REF["reward"]) if REF["reward"] else "Una recompensa por cada cliente que nos presentes y compre."
    reward_note = ("" if REF["reward"] else
                   '<p class="rf-note">Te contamos la recompensa y las condiciones por escrito antes de que nos pases ningún contacto.</p>')
    steps = [("Consigues tu código", "Dejas tu nombre y tu teléfono y te damos un código y un enlace para compartir."),
             ("Tu contacto nos escribe", "Pasas el enlace a quien va a montar una lavandería, un hostel o un hotel. Nos escribe con tu código y le preparamos el equipo y el precio."),
             ("Si compra, te llevas la recompensa", REF["when"] or "Te avisamos en cada paso y cobras según las condiciones que te enviamos al empezar.")]
    who = "".join(f'<li><b>{esc(a)}</b><span>{esc(b)}</span></li>' for a, b in WHO)
    faq = [("¿Cuánto gano por recomendar?", REF["reward"] or "Depende de lo que compre tu contacto. Escríbenos y te enviamos las condiciones por escrito antes de empezar."),
           ("¿Tengo que ser cliente de LamaLux?", REF["who"] or "Escríbenos y te lo confirmamos con las condiciones."),
           ("¿Tengo que daros el teléfono de mi contacto?", "No. Te damos un código y un enlace. Tu contacto nos escribe él mismo con tu código y así sabemos que viene de tu parte."),
           ("¿Quién no puede participar?", "Empleados, directivos o asesores de la empresa que compra, ni nadie que decida o influya en la compra en su nombre."),
           ("¿Puedo recomendar a más de una persona?", "Sí. Usa el mismo código con todos.")]
    # 14.11 (research/referidos.md): no pedimos el teléfono de otra persona (RGPD, sanciones AEPD).
    # El recomendador recibe un código y un enlace; su contacto nos escribe él mismo con ese código.
    form = ('<form class="rf-form" id="refForm" novalidate>'
            '<div class="rf-fields"><div><label for="rfName">Tu nombre</label><input id="rfName" autocomplete="name" required></div>'
            '<div><label for="rfPhone">Tu teléfono o WhatsApp</label><input id="rfPhone" type="tel" inputmode="tel" autocomplete="tel" required></div></div>'
            '<label class="rf-ok"><input type="checkbox" id="rfOk" required> Acepto que LamaLux use estos datos para el programa de referidos '
            '(<a href="/politica-de-privacidad/">privacidad</a>).</label>'
            '<p class="err" id="rfErr" role="alert"></p>'
            '<button class="btn btn-primary btn-lg" type="submit" data-ev="referral_code">Conseguir mi código</button>'
            '<div class="rf-out" id="rfOut" hidden>'
            '<p class="rf-code">Tu código: <b id="rfCode"></b></p>'
            '<p class="rf-small">1. Regístralo con nosotros. 2. Pasa tu enlace a quien vaya a montar su negocio: nos escribirá él mismo con tu código.</p>'
            '<a class="btn btn-wa" id="rfReg" href="#" target="_blank" rel="noopener" data-ev="referral_register"><svg class="ico"><use href="#i-wa"/></svg>Registrar mi código</a>'
            '<div class="rf-share"><input id="rfLink" readonly aria-label="Enlace para tu contacto">'
            '<button class="btn btn-line" type="button" id="rfCopy" data-ev="referral_copy">Copiar enlace</button>'
            '<button class="btn btn-line" type="button" id="rfShare" data-ev="referral_share" hidden>Compartir</button></div></div>'
            '</form>')
    body = ('<main class="rf">'
            f'<section class="rf-hero on-dark"><div class="wrap">{crumbs_html(cr)}<div class="rf-grid">'
            '<div class="rf-txt"><h1 class="h h1">Recomienda LamaLux. Gana con cada venta.</h1>'
            '<p class="answer">¿Conoces a alguien que va a abrir una lavandería, un hostel o un hotel? Preséntanoslo. Nosotros hacemos el resto.</p>'
            f'<p class="rf-reward"><b>{reward}</b></p>{reward_note}{net_badge(dark=True)}</div>'
            f'<div class="rf-card" id="recomendar"><h2 class="h3">Consigue tu código</h2>{form}</div></div></div></section>'
            '<section class="sec"><div class="wrap"><h2 class="h2">Cómo funciona.</h2><ol class="rf-steps">'
            + "".join(f'<li><b>{esc(a)}</b><span>{esc(b)}</span></li>' for a, b in steps) + '</ol></div></section>'
            '<section class="sec rf-who-sec"><div class="wrap"><h2 class="h2">Quién puede recomendarnos.</h2>'
            '<p class="lead">Cualquiera puede hacerlo. Estos perfiles se cruzan a menudo con gente que abre un negocio.</p>'
            f'<ul class="rf-who">{who}</ul></div></section>'
            f'<section class="sec rf-faq"><div class="wrap"><h2 class="h2">Preguntas.</h2><div class="faq">{faq_html(faq)}</div></div></section></main>')
    write_page("/programa-de-referidos/", "Programa de referidos: recomienda LamaLux y gana | LamaLux",
               "Presenta a quien va a montar una lavandería, un hostel o un hotel. Si compra maquinaria LamaLux, te llevas una recompensa.",
               body, [crumbs_ld(cr), faq_ld(faq)], priority="0.4")


def llms():
    return ["## Programa de referidos", f"- [Programa de referidos]({CONFIG['SITE_URL']}/programa-de-referidos/): recomienda a quien va a montar una lavandería o un negocio con lavandería y recibe una recompensa si compra.", ""]
