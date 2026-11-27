#!/usr/bin/env python3
"""PDF-каталог LamaLux (A4, ES и EN) из тех же данных, что и сайт.

  python3 -I src/build_catalog.py          # -> site/catalogo/LamaLux-catalogo-ES.pdf и -EN.pdf

HTML собирается здесь, печатает Chrome headless. Цифры: src/specs.py (каталог производителя, 12 кг -> 13 кг).
Пятая категория (малая стиральная машина) появится, когда будет её ТЗ и фото: см. SMALL_WASHER.
"""
import html
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import specs as S  # noqa: E402
from PIL import Image  # noqa: E402

IMG = ROOT / "work" / "cat_img"
OUT = ROOT / "site" / "catalogo"
WORK = ROOT / "work" / "catalog"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONT = ROOT / "site" / "assets" / "fonts" / "archivo-var-latin.woff2"
LOGO = ROOT / "lamalux-site" / "assets" / "logo.svg"
CONTACT = {"phone": "+34 613 856 675", "email": "info@lamalux.com", "web": "lamalux.online"}
SMALL_WASHER = None  # dict с данными, когда придёт ТЗ: тогда добавится страница пятой категории

L = {
 "es": {
  "doc": "LamaLux · Catálogo de equipos profesionales de lavandería",
  "cover_t": "Equipos profesionales de lavandería",
  "cover_s": "Lavadoras, secadoras y columnas para lavanderías autoservicio, tintorerías, hoteles y residencias.",
  "fam": ["Lavadoras soft mount", "Secadoras", "Secadoras dobles", "Columnas lavadora y secadora"],
  "why_t": "Lavadoras y secadoras para lavanderías y tintorerías",
  "why": [("Más que lavar", "Lavado en húmedo y programas que creas y editas tú."),
          ("Desinfección UV", "Dos lámparas ultravioleta durante todo el lavado."),
          ("Calidad comprobada", "Cada máquina pasa 48 horas de prueba de carga tras el montaje."),
          ("Fiabilidad", "Diseñadas para 35.000 ciclos de vida útil."),
          ("Para autoservicio", "Monedero, QR, tarjeta y app de pago integrados.")],
  "conv_t": "Comodidad y ahorro",
  "conv": [("Experiencia", "Un equipo con 15 años de experiencia te ayuda a elegir el equipo para tu negocio."),
           ("Repuestos en almacén", "Los repuestos esenciales, siempre en stock."),
           ("Instalación y puesta en marcha", "Te acompañamos en la instalación y el arranque."),
           ("Servicio", "Soporte técnico disponible 24/7."),
           ("Precio y rendimiento", "Un buen equilibrio frente a equipos similares de otras marcas.")],
  "del_t": "Entrega y garantía",
  "del": [("Envío en 24 horas", "Desde almacén, tras recibir el pago."),
          ("Bajo pedido, 3 a 4 meses", "Si el modelo no está en almacén."),
          ("3 años de garantía", "Con servicio técnico durante y después de la garantía.")],
  "range_t": "La gama",
  "range_s": "Cuatro familias profesionales. Todos los modelos funcionan en autoservicio con monedero o en lavandería propia (OPL).",
  "new": "Nueva",
  "adv": "Ventajas",
  "spec_t": "Ficha técnica",
  "model": "Modelo",
  "w_rows": "Ancho|Fondo|Alto",
  "size_g": "Medidas, mm",
  "box": "Embalaje, mm",
  "cats": {
   "w": ("Lavadora", "Soft mount", "Lavadoras con suspensión propia, de 13 a 45 kg. Centrifugan hasta 1000 rpm sin bancada ni anclajes."),
   "ds": ("Secadora", "De tambor individual", "Secadoras de 13 a 33 kg con giro inverso, a gas, eléctricas o de vapor."),
   "dd": ("Secadora doble", "Dos tambores apilados", "Dos secadoras independientes, una sobre otra, de 2 × 13 a 2 × 27 kg."),
   "wd": ("Columna", "Lavadora soft mount y secadora", "Lavadora abajo y secadora arriba, de 13 a 27 kg, cada una con su control."),
  },
  "benefits": {
   "w": [("Pantalla táctil en 16 idiomas", "Español, inglés, francés y más. Programas que creas, editas y guardas."),
         ("Centrifugado hasta 1000 rpm", "Factor G hasta 363: la ropa sale más seca y el secado cuesta menos."),
         ("Instalación sencilla", "Soft mount: sin bancada de acero ni hormigón. Se coloca con un transpalé."),
         ("Desinfección UV", "Dos lámparas UV esterilizan el tambor durante todo el ciclo."),
         ("Rodamientos protegidos", "Tres retenes de aceite y uno de agua, con lubricante alemán de alta calidad."),
         ("Acero inoxidable", "Carcasa moldeada sin tornillos a la vista; base y tambor soldados por robot."),
         ("Monedero programable", "Hasta 12 tipos de monedas o fichas, además de QR, tarjeta y app."),
         ("Desagüe de 3 pulgadas", "Válvula y tubo grandes que vacían el tambor más rápido.")],
   "ds": [("Giro inverso automático", "El tambor cambia de sentido: la ropa de cama no se enreda y seca antes."),
          ("Carga cómoda", "Puerta de gran diámetro que abre 180°."),
          ("Componentes de gas de EE. UU.", "Válvulas y controladores White-Rodgers y Fenwal."),
          ("Gas, electricidad o vapor", "Elige la calefacción que encaja con tu local."),
          ("Filtro de pelusa", "Amplio y fácil de limpiar."),
          ("Seguridad", "Sensores con corte de emergencia."),
          ("Pago flexible", "Monedas, fichas, QR, tarjeta o pago a distancia.")],
   "dd": [("Dos secadoras en el suelo de una", "Cada tambor con su pago y su programa."),
          ("Giro inverso automático", "La ropa de cama no se enreda y seca antes."),
          ("Carga cómoda", "Puertas de gran diámetro que abren 180°."),
          ("Componentes de gas de EE. UU.", "Válvulas y controladores White-Rodgers y Fenwal."),
          ("Gas, electricidad o vapor", "Elige la calefacción que encaja con tu local."),
          ("Seguridad", "Sensores con corte de emergencia."),
          ("Pago flexible", "Monedas, fichas, QR, tarjeta o pago a distancia.")],
   "wd": [("Dos máquinas en el suelo de una", "Lavadora soft mount abajo, secadora arriba, cada una con su control."),
          ("Centrifugado hasta 1000 rpm", "Factor G hasta 363 en la lavadora."),
          ("Pantalla en 16 idiomas", "Español, inglés, francés y más."),
          ("Desinfección UV", "Dos lámparas UV en el tambor de la lavadora durante todo el ciclo."),
          ("Secadora con giro inverso", "La ropa no se enreda y el secado es más eficiente."),
          ("Construcción moldeada", "Sin tornillos a la vista; tambor soldado por robot."),
          ("Pago flexible", "Monedas, fichas, QR, tarjeta o pago a distancia.")],
  },
  "dose_t": "Sistema de dosificación de detergente líquido",
  "dose_s": "Por suscripción, en condiciones exclusivas para clientes de LamaLux.",
  "dose": [("Configuración flexible", "Para cualquier número de programas y tipos de química."),
           ("Garantía de por vida", "Si se avería, lo reparamos o lo cambiamos rápido."),
           ("Sigue funcionando ante un fallo", "Si falla un componente, salta una alerta y el resto del sistema sigue."),
           ("Diagnóstico automático", "Sensores de presión y corriente detectan problemas a tiempo."),
           ("Libertad de proveedor", "Trabajas con el proveedor de química que quieras."),
           ("Control del consumo", "Sin exceso ni falta de detergente."),
           ("Datos del sistema", "Rendimiento de cualquier periodo, cuando lo necesites."),
           ("Desde cualquier dispositivo", "Gestiona y controla desde móvil, tablet u ordenador.")],
  "dose_legend": [("Software en la nube", "reparte el detergente a cada máquina según el programa elegido (opcional)."),
                  ("Módulo principal", "dosifica según las órdenes del software."),
                  ("Módulo externo", "envía las señales de la máquina al software."),
                  ("Bidones", "de detergente líquido.")],
  "app_t": "Tu lavandería autoservicio con LamaLux",
  "app_s": "Reservas y pago desde el móvil, y toda la tienda bajo control a distancia.",
  "app": [("Menos coste por lavado", "Con reservas, las máquinas se usan más y la demanda se reparte."),
          ("Clientes que vuelven", "Avisos y recompensas crean el hábito de lavar contigo."),
          ("Sin colas", "Tus clientes ven qué máquina está libre y planifican su tiempo."),
          ("Procesos claros", "Informes y paneles de ingresos y ocupación.")],
  "remote_t": "Control a distancia",
  "remote": ["Estado de cada máquina en tiempo real: libre, en uso o en mantenimiento.",
             "Alertas al instante por fallos o falta de detergente.",
             "Cambia precios, programas y duración de ciclos sin ir a la tienda.",
             "Varias tiendas desde un mismo panel.",
             "Pago con monedas, fichas, QR, tarjeta y monedero digital."],
  "contact_t": "Hablemos de tu proyecto",
  "contact_s": "Te ayudamos a elegir el equipo según tu local y te enviamos el presupuesto.",
  "contact_l": ("Teléfono y WhatsApp", "Email", "Web"),
  "qr": "Más información en la web",
  "page": "Página",
 },
 "en": {
  "doc": "LamaLux · Professional laundry equipment catalog",
  "cover_t": "Professional laundry equipment",
  "cover_s": "Washers, dryers and stack units for self-service laundries, dry cleaners, hotels and residences.",
  "fam": ["Soft mount washers", "Tumble dryers", "Stack dryers", "Stack washer dryers"],
  "why_t": "Washing and drying machines for laundries and dry cleaners",
  "why": [("More than washing", "Wet cleaning and programs you create and edit yourself."),
          ("UV disinfection", "Two UV lamps throughout the whole cycle."),
          ("Quality guarantee", "Every machine undergoes 48-hour load testing after assembly."),
          ("Reliability", "Designed for a 35,000-cycle service life."),
          ("Vending ready", "Coin, QR, card and app payment built in.")],
  "conv_t": "Convenience and cost savings",
  "conv": [("Experience and expertise", "A team with 15 years of experience helps you choose the right equipment."),
           ("Spare parts warehouse", "Essential spare parts always in stock."),
           ("Installation and launch", "Assistance with installation and commissioning."),
           ("Level of service", "Technical support available 24/7."),
           ("Price and performance", "A great balance compared to similar equipment from other brands.")],
  "del_t": "Delivery and guarantee",
  "del": [("Dispatch within 24 hours", "From the warehouse, after prepayment."),
          ("Custom orders in 3 to 4 months", "If the model is not in the warehouse."),
          ("3-year warranty", "With support during and after the warranty.")],
  "range_t": "The range",
  "range_s": "Four professional families. Every model runs coin-operated self-service or on-premise laundry (OPL).",
  "new": "New",
  "adv": "Benefits",
  "spec_t": "Technical specifications",
  "model": "Model",
  "w_rows": "Width|Depth|Height",
  "size_g": "Dimensions, mm",
  "box": "Shipping box, mm",
  "cats": {
   "w": ("Washing machine", "Soft mount", "Washers with their own suspension, 13 to 45 kg. Up to 1000 rpm spin with no steel base or anchoring."),
   "ds": ("Tumble dryer", "Single drum", "Dryers from 13 to 33 kg with reversing drum: gas, electric or steam."),
   "dd": ("Stack dryer", "Two stacked drums", "Two independent dryers, one above the other, from 2 × 13 to 2 × 27 kg."),
   "wd": ("Stack washer dryer", "Soft mount washer and dryer", "Washer below, dryer above, 13 to 27 kg, each with its own controls."),
  },
  "benefits": {
   "w": [("Touch screen in 16 languages", "English, Spanish, French and more. Create, edit and save programs."),
         ("Spin up to 1000 rpm", "G-force up to 363: drier laundry, lower drying costs."),
         ("Simple installation", "Soft mount: no steel base or concrete. Moved into place with a pallet jack."),
         ("UV disinfection", "Two UV lamps sterilize the drum throughout the cycle."),
         ("Protected bearings", "Three oil seals and one water seal, with high-grade German lubricant."),
         ("Stainless steel", "Molded housing with no visible screws; base and drum robot-welded."),
         ("Programmable coin acceptor", "Up to 12 coin or token types, plus QR, card and app."),
         ("3-inch drain", "A large valve and pipe empty the drum faster.")],
   "ds": [("Auto reversing", "The drum changes direction so bedding does not tangle and dries faster."),
          ("Easy loading", "Large-diameter door with a full 180° swing."),
          ("U.S.-made gas components", "White-Rodgers and Fenwal gas valves and controllers."),
          ("Gas, electric or steam", "Choose the heating that suits your site."),
          ("Lint filter", "Spacious and easy to clean."),
          ("Operational safety", "Sensors with emergency shut-off."),
          ("Flexible payment", "Coin, token, QR, card or remote payment.")],
   "dd": [("Two dryers on one footprint", "Each drum with its own payment and program."),
          ("Auto reversing", "Bedding does not tangle and dries faster."),
          ("Easy loading", "Large-diameter doors with a full 180° swing."),
          ("U.S.-made gas components", "White-Rodgers and Fenwal gas valves and controllers."),
          ("Gas, electric or steam", "Choose the heating that suits your site."),
          ("Operational safety", "Sensors with emergency shut-off."),
          ("Flexible payment", "Coin, token, QR, card or remote payment.")],
   "wd": [("Two machines on one footprint", "Soft mount washer below, dryer above, each with its own controls."),
          ("Spin up to 1000 rpm", "G-force up to 363 on the washer."),
          ("16-language interface", "English, Spanish, French and more."),
          ("UV disinfection", "Two UV lamps in the washer drum throughout the cycle."),
          ("Reversing dryer", "Laundry does not tangle and dries more efficiently."),
          ("Molded construction", "No visible screws; robot-welded drum."),
          ("Flexible payment", "Coin, token, QR, card or remote payment.")],
  },
  "dose_t": "Liquid detergent dispensing system",
  "dose_s": "Subscription-based, on exclusive terms for LamaLux equipment customers.",
  "dose": [("Flexible configuration", "For any number of programs and types of chemicals."),
           ("Lifetime warranty", "In case of a breakdown, we quickly fix or replace it."),
           ("Keeps running on error", "If a component fails, an alert is raised while the rest keeps working."),
           ("Automatic diagnostics", "Pressure and current sensors catch issues early."),
           ("Supplier independence", "Work with any detergent supplier you like."),
           ("Consumption tracking", "No over- or under-dosing of detergent."),
           ("Data collection", "System performance data for any period."),
           ("Control from any device", "Manage and monitor from phone, tablet or computer.")],
  "dose_legend": [("Cloud software", "manages detergent supply to each machine by the chosen program (optional)."),
                  ("Main module", "doses detergent on commands from the software."),
                  ("External module", "sends machine signals to the software."),
                  ("Canisters", "of liquid detergent.")],
  "app_t": "Kickstart your vending laundry with LamaLux",
  "app_s": "Booking and payment through a mobile app, and the whole store under remote control.",
  "app": [("Lower cost per wash", "With bookings, machines are used more and demand is levelled."),
          ("Customers who return", "Push notifications and rewards build the habit."),
          ("No queues", "Customers see which machine is free and plan their time."),
          ("Clear processes", "Reports and dashboards for revenue and occupancy.")],
  "remote_t": "Remote control",
  "remote": ["Real-time status of every machine: idle, in use or maintenance.",
             "Instant alerts for errors or low detergent.",
             "Change prices, programs and cycle times remotely.",
             "Several stores from one dashboard.",
             "Coin, token, QR, card and digital wallet payment."],
  "contact_t": "Let's talk about your project",
  "contact_s": "We help you choose the equipment for your site and send you a quote.",
  "contact_l": ("Phone and WhatsApp", "Email", "Web"),
  "qr": "More on our website",
  "page": "Page",
 },
}

# английские подписи строк ficha: для таблицы каталога убираем «Medidas» (её даём тремя строками)


def esc(s):
    return html.escape(str(s))


def logo(color="#232ED1", h=22):
    s = LOGO.read_text(encoding="utf-8")
    s = re.sub(r"<\?xml.*?\?>", "", s).strip().replace('fill="#232ED1"', f'fill="{color}"')
    return s.replace('<svg ', f'<svg style="height:{h}px;width:auto" ', 1)


def img(name):
    return (IMG / name).as_uri()


CSS = """
@font-face{font-family:A;src:url('FONT');font-weight:100 900;font-stretch:62% 125%}
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:A,sans-serif;color:#191C25;font-size:9.4pt;line-height:1.45;background:#fff}
.pg{position:relative;width:210mm;height:297mm;overflow:hidden;page-break-after:always;background:#F4F5F7}
.pg:last-child{page-break-after:auto}
.in{position:absolute;inset:16mm 16mm 18mm}
.h{font-stretch:125%;font-weight:720;letter-spacing:-.02em;line-height:.98}
.h1{font-size:40pt}.h2{font-size:24pt}.h3{font-size:13pt;letter-spacing:-.01em;line-height:1.15}
.sub{font-size:11pt;color:#575D6B;max-width:120mm;margin-top:4mm;line-height:1.4}
.ultra{color:#232ED1}
.foot{position:absolute;left:16mm;right:16mm;bottom:9mm;display:flex;justify-content:space-between;align-items:center;font-size:7.5pt;color:#9AA0AB}
.dark{background:#0C1033;color:#fff}
.dark .sub{color:rgba(255,255,255,.75)}
.dark .foot{color:rgba(255,255,255,.5)}
/* обложка */
.cover .bg{position:absolute;inset:0;background-size:cover;background-position:60% 50%}
.cover .bg::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,#0C1033 8%,rgba(12,16,51,.75) 42%,rgba(12,16,51,.15) 70%,rgba(12,16,51,.35) 100%)}
.cover .top{position:absolute;top:16mm;left:16mm;right:16mm;display:flex;justify-content:space-between;align-items:center;z-index:2;color:#fff;font-size:8.5pt}
.cover .txt{position:absolute;left:16mm;right:16mm;bottom:22mm;z-index:2}
.cover .h1{font-size:46pt;max-width:160mm}
.cover .fam{display:flex;gap:0;margin-top:12mm;border-top:.3mm solid rgba(255,255,255,.3)}
.cover .fam div{flex:1;padding:4mm 4mm 0 0;font-size:9pt;font-weight:600;line-height:1.25}
/* блоки преимуществ */
.items{display:grid;gap:0 8mm}
.items.c2{grid-template-columns:1fr 1fr}.items.c3{grid-template-columns:1fr 1fr 1fr}
.it{border-top:.3mm solid #CDD1D8;padding:3.2mm 0 4.2mm}
.it b{display:block;font-size:10.5pt;font-weight:650;font-stretch:108%;margin-bottom:1mm}
.it span{color:#575D6B;font-size:8.8pt;line-height:1.4;display:block}
.dark .it{border-color:rgba(255,255,255,.2)}.dark .it span{color:rgba(255,255,255,.7)}
.sec{margin-top:10mm}
.sec .h3{margin-bottom:4mm}
.band{position:absolute;left:0;right:0;bottom:0;height:62mm;background-size:cover;background-position:50% 40%}
.band::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#F4F5F7 0%,rgba(244,245,247,0) 35%,rgba(12,16,51,.25) 100%)}
/* гамма */
.fams{display:grid;grid-template-columns:1fr;gap:4.5mm;margin-top:8mm}
.famc{background:#fff;border-radius:5mm;padding:5mm 7mm 5mm 5mm;display:grid;grid-template-columns:30mm 1fr;gap:8mm;align-items:center;height:52mm}
.famc .ph{height:42mm;display:flex;align-items:flex-end;justify-content:center}
.famc .ph img{max-height:42mm;max-width:30mm;object-fit:contain}
.famc h3{font-size:12.5pt}
.famc p{color:#575D6B;font-size:8.8pt;margin:1.5mm 0 3.5mm;max-width:120mm}
.famc ul{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:1.6mm 4mm}
.famc li{white-space:nowrap;font-weight:650;font-size:9pt;font-feature-settings:"tnum" 1;display:flex;gap:1.5mm;align-items:center}
.famc li small{font-weight:500;color:#575D6B;font-size:7.6pt}
.tag{display:inline-block;background:#E5402E;color:#fff;font-size:6.5pt;font-weight:700;padding:.4mm 1.6mm;border-radius:3mm}
/* страница ветки: преимущества */
.hero-p{position:absolute;right:-6mm;bottom:20mm;width:112mm;height:190mm;display:flex;align-items:flex-end;justify-content:center}
.hero-p img{max-width:100%;max-height:100%;object-fit:contain;filter:drop-shadow(0 8mm 8mm rgba(12,16,51,.18))}
.glow{position:absolute;right:-30mm;bottom:-10mm;width:170mm;height:170mm;border-radius:50%;background:radial-gradient(closest-side,#fff 0%,rgba(255,255,255,0) 100%)}
.kick{font-size:10pt;color:#575D6B;margin-bottom:3mm}
.ben{width:88mm;margin-top:10mm}
.models-line{margin-top:8mm;font-size:9pt;color:#575D6B;width:90mm}
.models-line b{color:#191C25;font-feature-settings:"tnum" 1}
/* таблица */
table{border-collapse:collapse;width:100%;table-layout:fixed;font-size:7.8pt;font-feature-settings:"tnum" 1}
th,td{padding:1mm .8mm;text-align:center;border-bottom:.2mm solid #E1E4E9;white-space:nowrap;overflow:hidden}
td:first-child,th:first-child{text-align:left;color:#575D6B;white-space:nowrap;width:34mm;padding-left:2.5mm}
td.box{font-size:6.6pt;letter-spacing:-.01em}
thead th{background:#0C1033;color:#fff!important;font-weight:650;font-size:8.6pt;padding:2.2mm 1.2mm}
tr.grp td{background:#E8EAEE;color:#191C25!important;font-weight:700;font-size:7.6pt;padding-top:1.6mm;padding-bottom:1.6mm}
td.wide{white-space:normal;color:#575D6B}
.photos td{border:0;padding:3mm 1mm 1mm;vertical-align:bottom;height:36mm}
.photos img{display:block;margin:0 auto;width:auto}
.tbl{background:#fff;border-radius:4mm;overflow:hidden;padding:0 0 2mm}
.dense th,.dense td{padding-top:.72mm;padding-bottom:.72mm}
.dense .photos td{height:30mm;padding-top:2mm}
.dense tr.grp td{padding-top:1.1mm;padding-bottom:1.1mm}
.use{display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin-top:4mm;font-size:8.6pt}
.use b{display:block;font-weight:650;font-size:8.6pt}.use span{color:#575D6B}
/* дозирование */
.diagram{margin-top:6mm;background:#fff;border-radius:5mm;padding:6mm;display:grid;grid-template-columns:96mm 1fr;gap:6mm;align-items:center}
.legend{list-style:none;display:grid;gap:3mm;font-size:8.6pt;color:#575D6B}
.legend li{display:grid;grid-template-columns:6mm 1fr;gap:2mm}
.legend i{width:5.5mm;height:5.5mm;border-radius:50%;background:#232ED1;color:#fff;font-style:normal;font-weight:700;font-size:7.5pt;display:grid;place-items:center}
.legend b{color:#191C25}
/* приложение */
.photo-band{position:absolute;left:0;right:0;top:0;height:118mm;background-size:cover;background-position:52% 58%}
.app-in{position:absolute;left:16mm;right:16mm;top:128mm;bottom:18mm}
.ticks{list-style:none;display:grid;gap:2.2mm;font-size:9pt}
.ticks li{padding-left:5.5mm;position:relative}
.ticks li::before{content:"";position:absolute;left:0;top:1.4mm;width:2.4mm;height:2.4mm;border-radius:50%;border:.5mm solid #232ED1}
.two{display:grid;grid-template-columns:1fr 1fr;gap:10mm}
/* контакты */
.back .bg{position:absolute;inset:0;background-size:cover;background-position:50% 50%}
.back .bg::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,16,51,.35) 0%,rgba(12,16,51,.82) 52%,#0C1033 78%)}
.back .txt{position:absolute;left:16mm;right:16mm;bottom:24mm;z-index:2}
.cl{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6mm;margin-top:12mm;border-top:.3mm solid rgba(255,255,255,.3);padding-top:5mm}
.cl small{display:block;color:rgba(255,255,255,.6);font-size:8pt;margin-bottom:1mm}
.cl b{font-size:12pt;font-weight:650}
.qr{display:flex;gap:5mm;align-items:center;margin-top:12mm;font-size:9pt;color:rgba(255,255,255,.75)}
.qr .q{background:#fff;padding:2mm;border-radius:2mm;width:28mm;height:28mm}
.qr .q svg{width:100%;height:100%}
"""


def foot(lang, n, dark=False):
    return f'<div class="foot"><span>{logo("#fff" if dark else "#9AA0AB", 11)}</span><span>{L[lang]["page"]} {n}</span></div>'


def page_cover(t):
    fam = "".join(f"<div>{f}</div>" for f in t["fam"])
    return (f'<section class="pg cover dark"><div class="bg" style="background-image:url({img("hero_storefront.jpg")})"></div>'
            f'<div class="top">{logo("#fff", 26)}<span>{CONTACT["web"]}</span></div>'
            f'<div class="txt"><h1 class="h h1">{t["cover_t"]}</h1><p class="sub" style="max-width:140mm">{t["cover_s"]}</p>'
            f'<div class="fam">{fam}</div></div></section>')


def items(lst, cols=2):
    return f'<div class="items c{cols}">' + "".join(f'<div class="it"><b>{esc(a)}</b><span>{esc(b)}</span></div>' for a, b in lst) + "</div>"


def page_why(t, n):
    return (f'<section class="pg"><div class="in"><h2 class="h h2 ultra">{t["why_t"]}</h2>'
            f'<div class="sec">{items(t["why"], 2)}</div>'
            f'<div class="sec"><h3 class="h h3">{t["conv_t"]}</h3>{items(t["conv"], 2)}</div>'
            f'<div class="sec"><h3 class="h h3">{t["del_t"]}</h3>{items(t["del"], 3)}</div></div>'
            f'<div class="band" style="background-image:url({img("porthole_macro.jpg")})"></div>{foot(t["_lang"], n, True)}</section>')


def load_label(c, kg):
    return {"dd": f"2 × {kg} kg", "wd": f"{kg} + {kg} kg"}.get(c, f"{kg} kg")


def page_range(t, n):
    cards = ""
    for k, c in enumerate(S.ORDER):
        name, sub, desc = t["cats"][c]
        fr = S.PHOTO[c][0]
        lis = "".join(f'<li>{m} <small>{load_label(c, S.SRC[c.upper()]["kg"][i])}</small>{" <span class=tag>" + t["new"] + "</span>" if m in S.NEW else ""}</li>'
                      for i, m in enumerate(S.models(c)))
        cards += (f'<div class="famc"><div class="ph"><img src="{img(fr + ".png")}"></div><div><h3 class="h h3">{t["fam"][k]}</h3>'
                  f'<p>{esc(desc)}</p><ul>{lis}</ul></div></div>')
    return (f'<section class="pg"><div class="in"><h2 class="h h2 ultra">{t["range_t"]}</h2><p class="sub">{t["range_s"]}</p>'
            f'<div class="fams">{cards}</div></div>{foot(t["_lang"], n)}</section>')


def page_benefits(t, c, n):
    name, sub, desc = t["cats"][c]
    side = S.PHOTO[c][1]
    ms = ", ".join(S.models(c))
    return (f'<section class="pg"><div class="glow"></div><div class="hero-p"><img src="{img(side + ".png")}"></div>'
            f'<div class="in"><p class="kick">{t["fam"][S.ORDER.index(c)]}</p><h2 class="h h2 ultra">{name}</h2>'
            f'<p class="h h3" style="margin-top:2mm;color:#575D6B;font-weight:600">{sub}</p>'
            f'<p class="sub" style="max-width:88mm">{esc(desc)}</p>'
            f'<div class="ben"><h3 class="h h3" style="margin-bottom:3mm">{t["adv"]}</h3>{items(t["benefits"][c], 1)}</div>'
            f'</div>{foot(t["_lang"], n)}</section>')


def page_specs(t, c, n):
    lang = t["_lang"]
    rows = S.rows(c, lang)
    ms = S.models(c)
    d = S.SRC[c.upper()]
    fr = S.PHOTO[c][0]
    im = Image.open(IMG / f"{fr}.png")
    hs = [S.dims(c, i)[2] for i in range(len(ms))]
    maxh = max(hs)
    # фото по реальной высоте: самая высокая машина = 40 мм
    photos = "".join(f'<td><img src="{img(fr + ".png")}" style="height:{31 * h / maxh:.2f}mm"></td>' for h in hs)
    body, grp = "", None
    size_lbl = S.T[lang]["r"]["size"]; box_lbl = S.T[lang]["r"]["box"]
    for g, label, vals in rows:
        if label in (size_lbl, box_lbl) or g == S.T[lang]["g"]["use"]:
            continue  # медидас даём тремя строками ниже, «Uso» выносим под заголовок
        if g != grp:
            body += f'<tr class="grp"><td colspan="{len(ms) + 1}">{esc(g)}</td></tr>'; grp = g
        if len(set(vals)) == 1 and len(vals[0]) > 16:
            body += f'<tr><td>{esc(label)}</td><td class="wide" colspan="{len(ms)}">{esc(vals[0])}</td></tr>'
        else:
            body += f'<tr><td>{esc(label)}</td>' + "".join(f"<td>{esc(v)}</td>" for v in vals) + "</tr>"
        if label == S.T[lang]["r"]["usage"]:
            pass
    # медидас: три строки + упаковка
    dims = [v.split("×") for v in d["dims"]]
    names = t["w_rows"].split("|")
    dim_rows = f'<tr class="grp"><td colspan="{len(ms) + 1}">{t["size_g"]}</td></tr>' + "".join(
        f'<tr><td>{names[k]}</td>' + "".join(f"<td>{x[k]}</td>" for x in dims) + "</tr>" for k in range(3))
    dim_rows += f'<tr><td>{t["box"]}</td>' + "".join(f'<td class="box">{v}</td>' for v in d["box"]) + "</tr>"
    # вставляем медидас перед группой «вес» (Medidas y peso -> там остаются веса)
    body = body.replace(f'<tr class="grp"><td colspan="{len(ms) + 1}">{esc(S.T[lang]["g"]["dims"])}</td></tr>', dim_rows +
                        f'<tr class="grp"><td colspan="{len(ms) + 1}">{"Peso" if lang == "es" else "Weight"}</td></tr>')
    head = f'<thead><tr><th>{t["model"]}</th>' + "".join(f"<th>{m}</th>" for m in ms) + "</tr></thead>"
    use = {label: vals[0] for g, label, vals in rows if g == S.T[lang]["g"]["use"]}
    use_html = "".join(f'<div><b>{esc(k)}</b><span>{esc(v)}</span></div>' for k, v in use.items())
    return (f'<section class="pg"><div class="in"><p class="kick">{t["fam"][S.ORDER.index(c)]}</p><h2 class="h h2 ultra">{t["spec_t"]}</h2>'
            f'<div class="use">{use_html}</div>'
            f'<div class="tbl{" dense" if body.count("<tr") > 26 else ""}" style="margin-top:5mm"><table>{head}<tbody><tr class="photos"><td></td>{photos}</tr>{body}</tbody></table></div>'
            f'</div>{foot(lang, n)}</section>')


DOSE_SVG = """<svg viewBox="0 0 520 330" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="A, sans-serif">
<g fill="none" stroke="#232ED1" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
 <path d="M220 52a26 26 0 0 1 50-9 20 20 0 0 1 37 12 18 18 0 0 1-4 36h-84a20 20 0 0 1 1-39z" fill="#EEF0FF"/>
 <path d="M262 92v30M262 122H110v54M262 122h196v60" stroke-dasharray="5 6"/>
 <rect x="62" y="176" width="96" height="66" rx="8" fill="#fff"/><circle cx="110" cy="209" r="16"/>
 <path d="M158 209h132"/>
 <path d="M34 242v34M110 242v34M186 242v34"/>
 <g fill="#fff"><rect x="10" y="276" width="48" height="40" rx="5"/><rect x="86" y="276" width="48" height="40" rx="5"/><rect x="162" y="276" width="48" height="40" rx="5"/></g>
 <g transform="translate(290 182)" fill="#fff">
  <rect width="68" height="134" rx="6"/><circle cx="34" cy="84" r="22"/><circle cx="34" cy="84" r="12" fill="#E8EBFF"/>
  <rect x="78" width="68" height="134" rx="6"/><circle cx="112" cy="84" r="22"/><circle cx="112" cy="84" r="12" fill="#E8EBFF"/>
  <rect x="156" width="68" height="134" rx="6"/><circle cx="190" cy="84" r="22"/><circle cx="190" cy="84" r="12" fill="#E8EBFF"/>
 </g>
 <path d="M290 192h224" stroke-dasharray="5 6"/>
</g>
<g fill="#232ED1" font-size="15" font-weight="700" text-anchor="middle">
 <circle cx="262" cy="30" r="12"/><text x="262" y="35" fill="#fff">1</text>
 <circle cx="62" cy="176" r="12"/><text x="62" y="181" fill="#fff">2</text>
 <circle cx="458" cy="176" r="12"/><text x="458" y="181" fill="#fff">3</text>
 <circle cx="110" cy="322" r="12"/><text x="110" y="327" fill="#fff">4</text>
</g></svg>"""


def page_dose(t, n):
    leg = "".join(f'<li><i>{k + 1}</i><span><b>{a}</b> {b}</span></li>' for k, (a, b) in enumerate(t["dose_legend"]))
    return (f'<section class="pg"><div class="in"><h2 class="h h2 ultra">{t["dose_t"]}</h2><p class="sub">{t["dose_s"]}</p>'
            f'<div class="sec">{items(t["dose"], 2)}</div>'
            f'<div class="diagram">{DOSE_SVG}<ul class="legend">{leg}</ul></div></div>{foot(t["_lang"], n)}</section>')


def page_app(t, n):
    ticks = "".join(f"<li>{esc(x)}</li>" for x in t["remote"])
    return (f'<section class="pg"><div class="photo-band" style="background-image:url({img("owner_app.jpg")})"></div>'
            f'<div class="app-in"><h2 class="h h2 ultra">{t["app_t"]}</h2><p class="sub">{t["app_s"]}</p>'
            f'<div class="two" style="margin-top:7mm"><div>{items(t["app"], 1)}</div>'
            f'<div><h3 class="h h3" style="margin-bottom:3mm">{t["remote_t"]}</h3><ul class="ticks">{ticks}</ul></div></div></div>'
            f'{foot(t["_lang"], n)}</section>')


def qr_svg(url):
    """QR без внешних библиотек: печатаем через JS qrcode-generator в Chrome (см. QR_JS)."""
    return f'<div class="q" data-qr="{esc(url)}"></div>'


def page_back(t, n):
    a, b, c = t["contact_l"]
    return (f'<section class="pg back dark"><div class="bg" style="background-image:url({img("hero_interior.jpg")})"></div>'
            f'<div class="txt">{logo("#fff", 30)}<h2 class="h h1" style="margin-top:10mm;font-size:36pt;max-width:150mm">{t["contact_t"]}</h2>'
            f'<p class="sub">{t["contact_s"]}</p>'
            f'<div class="cl"><div><small>{a}</small><b>{CONTACT["phone"]}</b></div><div><small>{b}</small><b>{CONTACT["email"]}</b></div>'
            f'<div><small>{c}</small><b>{CONTACT["web"]}</b></div></div>'
            f'<div class="qr">{qr_svg("https://lamalux.online/")}<span>{t["qr"]}<br><b style="color:#fff">{CONTACT["web"]}</b></span></div></div></section>')


QR_JS = """<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>
<script>document.querySelectorAll('[data-qr]').forEach(el=>{const q=qrcode(0,'M');q.addData(el.dataset.qr);q.make();
el.innerHTML=q.createSvgTag({cellSize:4,margin:0,scalable:true});});</script>"""


def build(lang):
    t = dict(L[lang]); t["_lang"] = lang
    pages = [page_cover(t)]
    n = 2
    pages.append(page_why(t, n)); n += 1
    pages.append(page_range(t, n)); n += 1
    for c in S.ORDER:
        pages.append(page_benefits(t, c, n)); n += 1
        pages.append(page_specs(t, c, n)); n += 1
    pages.append(page_dose(t, n)); n += 1
    pages.append(page_app(t, n)); n += 1
    pages.append(page_back(t, n))
    css = CSS.replace("FONT", FONT.as_uri())
    doc = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{t["doc"]}</title><style>{css}</style></head>'
           f'<body>{"".join(pages)}{QR_JS}</body></html>')
    assert "—" not in re.sub(r"<[^>]+>", "", doc), "длинное тире в тексте каталога"
    WORK.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    h = WORK / f"catalog_{lang}.html"
    h.write_text(doc, encoding="utf-8")
    pdf = OUT / f"LamaLux-catalogo-{lang.upper()}.pdf"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    "--virtual-time-budget=8000", f"--print-to-pdf={pdf}", h.as_uri()], check=True, capture_output=True)
    print(pdf.name, pdf.stat().st_size // 1024, "KB", len(pages), "páginas")
    return pdf


if __name__ == "__main__":
    for lg in (sys.argv[1:] or ["es", "en"]):
        build(lg)
