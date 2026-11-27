#!/usr/bin/env python3
"""Сборка сайта LamaLux: главная + страницы моделей, семейств, решений, гидов, регионов и городов.

  python3 -I src/build_site.py

Источники: src/specs.py (цифры машин), work/content/guides/*.json (гиды), work/geo/geo.json (население INE
через Wikidata). Всё рендерится в статичный HTML (видно поисковикам и без JS), JS только оживляет.
Контакты, домен и вебхук заявок меняются в CONFIG.
"""
import html
import json
import re
import shutil
import sys
import time
import traceback
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import specs as S  # noqa: E402
from PIL import Image  # noqa: E402

SRC, OUT = ROOT / "src" / "site", ROOT / "site"

CONFIG = {
    "SITE_URL": "https://lamalux.online",  # 14.11.2026: домен lamalux.online (GoDaddy), сервер 135.181.109.80. Старый lamalux.es остаётся на WordPress
    "PHONE": "+34 613 856 675",
    "PHONE_TEL": "+34613856675",
    "WHATSAPP": "34613856675",
    "EMAIL": "info@lamalux.com",
    "CATALOG_PDF": "/catalogo/LamaLux-catalogo-ES.pdf",
    "LEAD_ENDPOINT": "/api/lead",        # заявки со всех форм: сервер сохраняет и шлёт письмо (deploy/lead_server.py)
    "INDEX_CITIES": True,
    # 14.11.2026 владелец открыл в индекс все города и «ниша × город». 19.11.2026 SEO по формуле (карт-бланш владельца,
    # отчёт second brain/research/lamalux-seo-2026-11): спроса на «lavadoras industriales {город}» почти нет (8 из 306 запросов,
    # по 10 в месяц), по общим запросам в городах в топ-10 0% адресов с городом, страницы /zonas перебивали /maquinas.
    # Поэтому в индексе из /zonas только хаб и города с реальным присутствием; «ниша × город» вне индекса (остаются посадочными для Ads).
    # Вернуть всё в индекс: INDEX_ALL = True.
    "INDEX_ALL": False,
    "ZONAS_INDEX_CITIES": {"valencia"},  # sede LamaLux и 16 из 17 лавандерий Flander
    "ZONAS_INDEX_REGIONS": set(),
    "GTM_ID": "",                        # Google Tag Manager (GA4 + Ads). Пусто = ни аналитики, ни баннера cookies.
                                         # Как впишем ID, включится баннер согласия (AEPD) и Consent Mode v2 (Basic)
    "BING_VERIFY": "07FAB3075F04B9269FA027FB122AFE6F",  # Bing Webmaster Tools, meta msvalidate.01 на главной
    "INDEXNOW_KEY": "38126d4ccf458e2e48c264416183be34",  # ключ IndexNow (Bing, Yandex): файл /<ключ>.txt, отправка tools/indexnow.py
}
# Реквизиты (от владельца 13.11.2026): нужны для Aviso legal (LSSI) и schema.org
LEGAL = {"name": "Lavanderías Industriales Flander S.L.", "cif": "B44968501", "vat": "ESB44968501",
         "street": "Avenida Burjassot 114-BJ", "zip": "46015", "city": "Valencia", "province": "Valencia",
         "coord": (39.4887, -0.3893)}  # Avda. Burjassot (Valencia), для расстояний «до нашей сede»
WA = f"https://wa.me/{CONFIG['WHATSAPP']}?text="
V = str(int(time.time()))
TODAY = time.strftime("%Y-%m-%d")
_MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
HOY_ES = f'{int(time.strftime("%d"))} de {_MESES[int(time.strftime("%m")) - 1]} de {time.strftime("%Y")}'


def wa(t):
    return WA + quote(t, safe="")


def esc(s):
    return html.escape(str(s), quote=True)


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def fmtn(n):
    return f"{int(n):,}".replace(",", ".")


def logo_svg():
    s = (ROOT / "lamalux-site" / "assets" / "logo.svg").read_text(encoding="utf-8")
    s = re.sub(r"<\?xml.*?\?>", "", s).strip()
    return s.replace("<svg ", '<svg role="img" aria-label="LamaLux" ', 1)


LOGO = logo_svg()

# ------------------------------------------------------------------ машины
FAM = {  # slug семейства, имя модели в URL, короткое описание для карточки, описание детали
    "w": ("lavadoras-industriales", "lavadora-industrial", "Lavadoras industriales soft mount",
          "Centrifugan hasta 1000 rpm sin bancada ni anclajes.",
          "Lavadora con suspensión propia: centrifuga hasta 1000 rpm sin bancada ni anclajes."),
    "ds": ("secadoras-industriales", "secadora-industrial", "Secadoras industriales",
           "Gas, electricidad o vapor, con giro inverso.",
           "Tambor con giro inverso, puerta que abre 180°. Gas, electricidad o vapor."),
    "dd": ("secadoras-dobles", "secadora-doble", "Secadoras dobles",
           "Dos secadoras independientes en el suelo de una.",
           "Dos secadoras independientes, una sobre otra. Cada tambor con su pago."),
    "wd": ("columnas-lavadora-secadora", "columna-lavadora-secadora", "Columnas lavadora y secadora",
           "Lava abajo, seca arriba. Para hostels y residencias.",
           "Lavadora soft mount abajo y secadora arriba, cada una con su control."),
}
SHORT = {"w": "lavadora", "ds": "secadora", "dd": "secadora doble", "wd": "columna"}
CARD_NAME = {"w": "Lavadoras", "ds": "Secadoras", "dd": "Secadoras dobles", "wd": "Columnas"}
BIZ = {"w": "Lavandería autoservicio", "ds": "Lavandería autoservicio", "dd": "Lavandería autoservicio", "wd": "Hostel o apartahotel"}

# Наборы для квиза и «паков» (ориентировочно; сверить с продажами — вопрос клиенту №5)
PLANS = {
    "autoservicio": {"Menos de 40 m²": [[3, "LX13-W"], [2, "LX13-DD"]], "De 40 a 80 m²": [[4, "LX13-W"], [1, "LX22-W"], [3, "LX16-DD"]],
                     "De 80 a 150 m²": [[6, "LX13-W"], [2, "LX22-W"], [4, "LX16-DD"]], "Más de 150 m²": [[8, "LX13-W"], [2, "LX22-W"], [2, "LX35-W"], [6, "LX16-DD"]]},
    "alojamiento": {"Menos de 40 m²": [[2, "LX13-WD"]], "De 40 a 80 m²": [[3, "LX13-WD"]], "De 80 a 150 m²": [[4, "LX16-WD"], [1, "LX22-W"]],
                    "Más de 150 m²": [[4, "LX16-WD"], [2, "LX22-W"], [2, "LX16-DD"]]},
    "hotel": {"Menos de 40 m²": [[1, "LX22-W"], [1, "LX22-DS"]], "De 40 a 80 m²": [[2, "LX22-W"], [2, "LX27-DS"]],
              "De 80 a 150 m²": [[1, "LX27-W"], [1, "LX35-W"], [2, "LX33-DS"]], "Más de 150 m²": [[1, "LX27-W"], [2, "LX45-W"], [3, "LX33-DS"]]},
    "tintoreria": {"Menos de 40 m²": [[1, "LX16-W"], [1, "LX16-DS"]], "De 40 a 80 m²": [[1, "LX16-W"], [1, "LX22-W"], [1, "LX22-DS"]],
                   "De 80 a 150 m²": [[2, "LX22-W"], [1, "LX27-W"], [2, "LX22-DS"]], "Más de 150 m²": [[2, "LX27-W"], [1, "LX35-W"], [2, "LX27-DS"]]},
}
PACKS = [  # главная: «что купить» одним взглядом
    ("Lavandería pequeña", "Local de hasta 40 m²", PLANS["autoservicio"]["Menos de 40 m²"], "pack_pequena", "Lavandería autoservicio"),
    ("Lavandería mediana", "Local de 40 a 80 m²", PLANS["autoservicio"]["De 40 a 80 m²"], "pack_mediana", "Lavandería autoservicio"),
    ("Hostel o residencia", "Lavandería para huéspedes", PLANS["alojamiento"]["De 40 a 80 m²"], "pack_alojamiento", "Hostel o apartahotel"),
    ("Hotel o restaurante", "Lavandería propia", PLANS["hotel"]["De 40 a 80 m²"], "pack_hotel", "Hotel o restaurante"),
]


def load_label(c, kg):
    return {"dd": f"2 × {kg} kg", "wd": f"{kg} + {kg} kg"}.get(c, f"{kg} kg")


def model_slug(c, i):
    kg = S.SRC[c.upper()]["kg"][i]
    k = f"2x{kg}" if c == "dd" else str(kg)
    return f"{FAM[c][1]}-{k}-kg-{S.models(c)[i].lower()}"


def cats_data():
    out = []
    for c in S.ORDER:
        name, single, rng = S.T["es"]["cat"][c]
        fr, sd = S.PHOTO[c]
        im = Image.open(ROOT / "assets" / "machines" / f"{fr}.png")
        ms = []
        for i, model in enumerate(S.models(c)):
            w, d, h = S.dims(c, i)
            kg = S.SRC[c.upper()]["kg"][i]
            rpm = (S.SRC[c.upper()].get("spin_rpm") or [None] * 99)[i]
            ms.append({"model": model, "kg": kg, "load": load_label(c, kg), "w": w, "d": d, "h": h, "isNew": model in S.NEW, "rpm": rpm,
                       "url": f"/maquinas/{model_slug(c, i)}/", "rows": S.key_rows(c, i, "es")})
        out.append({"id": c, "name": name, "card": CARD_NAME[c], "single": single, "range": rng, "short": FAM[c][4], "biz": BIZ[c],
                    "url": f"/maquinas/{FAM[c][0]}/", "front": f"/assets/img/m/{fr}.webp", "side": f"/assets/img/m/{sd}@2x.webp",
                    "ar": round(im.width / im.height, 4), "models": ms})
    return out


CATS = cats_data()
CAT = {c["id"]: c for c in CATS}
MODEL = {m["model"]: (c, m) for c in CATS for m in c["models"]}


def xs(c):
    return c["front"].replace(".webp", "-xs.webp")


# ------------------------------------------------------------------ гиды и гео
GUIDES = {}
for f in sorted((ROOT / "work" / "content" / "guides").glob("*.json")):
    g = json.loads(f.read_text(encoding="utf-8"))
    GUIDES[g["slug"]] = g
GCATS = ["Montar tu lavandería", "Elegir máquinas", "Instalación y uso", "Pago y gestión", "Por tipo de negocio"]
FAM_GUIDES = {
    "w": ["lavadora-soft-mount-o-hard-mount", "que-capacidad-de-lavadora-industrial-elegir", "que-es-el-factor-g", "requisitos-de-instalacion-lavadora-industrial",
          "potencia-electrica-para-una-lavanderia", "distribucion-de-una-lavanderia-autoservicio"],
    "ds": ["secadora-industrial-de-gas-o-electrica", "requisitos-de-instalacion-secadora-industrial", "consumo-electrico-lavadora-y-secadora-industrial",
           "potencia-electrica-para-una-lavanderia"],
    "dd": ["secadora-doble-cuando-conviene", "secadora-industrial-de-gas-o-electrica", "requisitos-de-instalacion-secadora-industrial",
           "potencia-electrica-para-una-lavanderia"],
    "wd": ["columna-lavadora-secadora-cuando-conviene", "lavanderia-para-hostels-y-apartamentos-turisticos", "lavanderia-para-residencias-de-estudiantes"],
}

GEO = json.loads((ROOT / "work" / "geo" / "geo.json").read_text(encoding="utf-8"))
# Города с данными: площадь, высота, сайт ayuntamiento, море, университеты, расстояния (Wikidata, см. README)
GEO["cities"] = json.loads((ROOT / "work" / "geo" / "city_facts.json").read_text(encoding="utf-8"))
_CA = {}
for _r in json.loads((ROOT / "work" / "geo" / "ccaa_area.json").read_text(encoding="utf-8"))["results"]["bindings"]:
    if "area" in _r:
        a = float(_r["area"]["value"]); _CA[_r["cLabel"]["value"]] = a / 1e6 if a > 200000 else a
for _n, _r in GEO["regions"].items():
    _r["area"] = _CA.get(_n)
REGION_ALIAS = {"Comunidad Foral de Navarra": "Navarra"}
for ct in GEO["cities"]:
    ct["ccaa"] = REGION_ALIAS.get(ct["ccaa"], ct["ccaa"])
REGIONS = {}
for name, r in GEO["regions"].items():
    REGIONS[name] = {**r, "slug": slug(name), "cities": []}
for ct in GEO["cities"]:
    REGIONS[ct["ccaa"]]["cities"].append(ct)
REGIONS = {k: v for k, v in REGIONS.items() if v["cities"]}
for r in REGIONS.values():
    r["cities"].sort(key=lambda c: -c["pop"])
    for ct in r["cities"]:
        ct["url"] = f"/zonas/{r['slug']}/{ct['slug']}/"
    r["url"] = f"/zonas/{r['slug']}/"
ISLANDS = {"Canarias", "Islas Baleares", "Ceuta", "Melilla"}

# ------------------------------------------------------------------ решения
SOLUTIONS = [
    {"slug": "lavanderia-autoservicio", "name": "Lavandería autoservicio", "biz": "Lavandería autoservicio", "plan": "autoservicio", "img": "pack_mediana",
     "h1": "Maquinaria para lavandería autoservicio",
     "answer": "Para una lavandería autoservicio necesitas lavadoras soft mount de 13 a 27 kg, secadoras dobles y un sistema de pago sin personal. LamaLux te propone el equipo según los metros de tu local y te envía el precio por WhatsApp.",
     "points": ["Lavadoras de 13 y 16 kg para el día a día, de 22 a 45 kg para edredones y alfombras.", "Secadoras dobles: dos tambores en el suelo de una.", "Pago con monedas, fichas, QR, tarjeta o app.", "Control de precios y programas desde el móvil."],
     "guides": ["como-montar-una-lavanderia-autoservicio", "cuantas-lavadoras-y-secadoras-necesita-una-lavanderia", "licencias-para-abrir-una-lavanderia-autoservicio", "cuanto-factura-una-lavanderia-autoservicio", "como-elegir-local-para-una-lavanderia-autoservicio"]},
    {"slug": "hostels-y-apartamentos-turisticos", "name": "Hostels y apartamentos turísticos", "biz": "Hostel o apartahotel", "plan": "alojamiento", "img": "pack_alojamiento",
     "h1": "Lavandería para hostels y apartamentos turísticos",
     "answer": "En un hostel o un edificio de apartamentos turísticos lo habitual son columnas lavadora y secadora: dos máquinas en el suelo de una, con pago por QR o tarjeta para tus huéspedes.",
     "points": ["Columnas LX13-WD y LX16-WD: lavadora abajo, secadora arriba.", "Pago sin recepción: QR, tarjeta, monedas o app.", "Desinfección UV en la lavadora durante todo el ciclo.", "Pantalla en 16 idiomas para huéspedes de cualquier país."],
     "guides": ["lavanderia-para-hostels-y-apartamentos-turisticos", "columna-lavadora-secadora-cuando-conviene", "sistemas-de-pago-lavanderia-autoservicio"]},
    {"slug": "residencias-de-estudiantes", "name": "Residencias de estudiantes", "biz": "Residencia de estudiantes", "plan": "alojamiento", "img": "pack_alojamiento",
     "h1": "Lavandería para residencias de estudiantes",
     "answer": "En una residencia funcionan bien las columnas lavadora y secadora o las lavadoras de 13 kg con secadoras dobles, con reservas y pago desde el móvil para que nadie espere turno.",
     "points": ["Reservas por app: el residente ve qué máquina está libre.", "Columnas o lavadoras de 13 kg con secadoras dobles.", "Pago con app, QR o tarjeta, sin efectivo.", "Avisos de fin de ciclo para que nadie olvide la ropa."],
     "guides": ["lavanderia-para-residencias-de-estudiantes", "app-de-reservas-para-lavanderias", "columna-lavadora-secadora-cuando-conviene"]},
    {"slug": "hoteles-y-restaurantes", "name": "Hoteles y restaurantes", "biz": "Hotel o restaurante", "plan": "hotel", "img": "pack_hotel",
     "h1": "Lavandería propia para hoteles y restaurantes",
     "answer": "Para lencería y mantelería en casa (OPL) se usan lavadoras de 22 a 45 kg y secadoras de 27 o 33 kg, con calefacción eléctrica, por vapor o agua caliente.",
     "points": ["Lavadoras de 22 a 45 kg, centrifugado hasta 900 rpm.", "Secadoras de 27 y 33 kg, a gas, eléctricas o de vapor.", "Programas que creas y editas para cada tipo de prenda.", "Dosificación automática del detergente que ya usas."],
     "guides": ["lavanderia-propia-para-hoteles-y-restaurantes", "que-es-una-lavanderia-opl", "dosificacion-automatica-de-detergente"]},
    {"slug": "tintorerias", "name": "Tintorerías", "biz": "Tintorería", "plan": "tintoreria", "img": "pack_tintoreria",
     "h1": "Lavadoras y secadoras para tintorerías",
     "answer": "Una tintorería suele empezar con una lavadora de 16 kg, otra de 22 kg y una secadora, con programas de lavado en húmedo (wet cleaning) que creas y editas en la pantalla.",
     "points": ["Lavado en húmedo con programas propios.", "Lavadoras de 16 a 27 kg para encargos de distinto tamaño.", "Secadoras con giro inverso: menos arrugas y enredos.", "Desinfección UV durante todo el ciclo."],
     "guides": ["lavado-en-humedo-wet-cleaning-tintorerias", "programas-de-lavado-industrial", "desinfeccion-uv-en-lavadoras-industriales"]},
]

SOL_URL = {"lavanderia-autoservicio": "lavanderia-autoservicio", "hostels-y-apartamentos-turisticos": "hostels-y-albergues",
           "residencias-de-estudiantes": "residencias-de-estudiantes", "hoteles-y-restaurantes": "hoteles", "tintorerias": "tintorerias"}
for _s in SOLUTIONS:  # старые «soluciones» живут в /sectores/ (раздел sectores); s["url"] для ссылок из других разделов
    _s["url"] = f'/sectores/{SOL_URL[_s["slug"]]}/'

# ------------------------------------------------------------------ рендер общих блоков


def jsonld(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in objs if o)


ORG = {"@type": "Organization", "@id": CONFIG["SITE_URL"] + "/#org", "name": "LamaLux", "url": CONFIG["SITE_URL"] + "/",
       "logo": CONFIG["SITE_URL"] + "/assets/favicon.svg", "email": CONFIG["EMAIL"], "telephone": CONFIG["PHONE_TEL"],
       # одно описание бренда во всех профилях (research, GEO): ИИ-поиск берёт его отсюда, из Instagram и GBP
       "description": "LamaLux es la marca de maquinaria de Lavanderías Industriales Flander S.L. (Valencia): lavadoras industriales soft mount de 13 a 45 kg, "
                      "secadoras de 13 a 33 kg, secadoras dobles y columnas, 21 modelos, con 3 años de garantía. Venta en toda España.",
       # 19.11.2026: есть ещё https://www.facebook.com/Lamaluxoficial/ и https://www.tiktok.com/@lamalux_oficial, но TikTok
       # ведёт на lamalux.com (русскоязычный сайт марки, stary-domen.md). Добавить, когда клиент сменит ссылки в профилях на lamalux.online
       "sameAs": ["https://www.instagram.com/lamalux_oficial/"],
       "parentOrganization": {"@type": "Organization", "name": "Lavanderías Industriales Flander S.L.", "url": "https://flander.es/",
                              "sameAs": ["https://www.instagram.com/lavanderias_flander/"]},
       "contactPoint": {"@type": "ContactPoint", "telephone": CONFIG["PHONE_TEL"], "contactType": "sales", "availableLanguage": ["es", "en"]},
       "legalName": LEGAL["name"], "vatID": LEGAL["vat"], "taxID": LEGAL["cif"],
       "address": {"@type": "PostalAddress", "streetAddress": LEGAL["street"], "postalCode": LEGAL["zip"], "addressLocality": LEGAL["city"],
                   "addressRegion": LEGAL["province"], "addressCountry": "ES"}}


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "name": n, "item": CONFIG["SITE_URL"] + u} for k, (n, u) in enumerate(items)]}


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]} if faq else None


def crumbs_html(items):
    return '<nav aria-label="Ruta"><ol class="crumbs">' + "".join(
        f'<li><a href="{u}">{esc(n)}</a></li>' if k < len(items) - 1 else f'<li aria-current="page">{esc(n)}</li>' for k, (n, u) in enumerate(items)) + "</ol></nav>"


def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def cta_box(msg="Hola, quiero precio de maquinaria LamaLux.", biz="", title="¿Precio para tu local?", text="Escríbenos y te respondemos con el equipo y el precio."):
    return (f'<div class="cta-box"><b>{title}</b><p>{text}</p>'
            f'<a class="btn btn-wa" href="{wa(msg)}" target="_blank" rel="noopener" data-ev="wa_aside"><svg class="ico"><use href="#i-wa"/></svg>Pedir precio por WhatsApp</a>'
            f'<a class="btn btn-line" href="/#contacto" data-quiz="{esc(biz)}" data-ev="quiz_aside">Presupuesto en 3 preguntas</a>'
            f'<a class="btn btn-line" href="tel:{CONFIG["PHONE_TEL"]}" data-ev="call_aside"><svg class="ico"><use href="#i-phone"/></svg>{CONFIG["PHONE"]}</a></div>')


def wa_btn(msg, label="Pedir precio por WhatsApp", ev="wa_page", lg=False):
    return f'<a class="btn btn-wa{" btn-lg" if lg else ""}" href="{wa(msg)}" target="_blank" rel="noopener" data-ev="{ev}"><svg class="ico"><use href="#i-wa"/></svg>{label}</a>'


def quiz_btn(label="Pedir precio", biz="", msg="", equip=None, lg=False, ev="quiz_page", cls="btn-primary", note="", skip_local=False):
    """Кнопка квиза. note: подпись над рекомендованным набором («Según tu cálculo de kilos al día.»);
    skip_local: не спрашивать метры (оборудование уже посчитано на странице)."""
    eq = f" data-equip='{json.dumps(equip)}'" if equip else ""
    extra = (f' data-for="{esc(note)}"' if note else "") + (' data-skip="local"' if skip_local else "")
    return (f'<a class="btn {cls}{" btn-lg" if lg else ""}" href="/#contacto" data-quiz="{esc(biz)}" data-msg="{esc(msg)}"{eq}{extra} data-ev="{ev}">{label}</a>')


def line_wa(msg, label, ev="wa_page", lg=False):
    """Вторичная ссылка на WhatsApp без зелёной заливки: зелёная кнопка одна на экран."""
    return f'<a class="btn btn-line{" btn-lg" if lg else ""}" href="{wa(msg)}" target="_blank" rel="noopener" data-ev="{ev}">{label}</a>'


def model_card(c, m, img=True):
    return (f'<a class="card{" new" if m["isNew"] else ""}" href="{m["url"]}">' + (f'<img src="{xs(c)}" alt="" loading="lazy">' if img else "")
            + f'<b>{c["single"]} {m["load"]}</b><span>{m["model"]}</span></a>')


def guide_card(g):
    return f'<a class="card" href="/guias/{g["slug"]}/"><b>{esc(g["title"])}</b><span>{esc(g["category"])}</span></a>'


def plan_list(items):
    out = ""
    for n, mid in items:
        c, m = MODEL[mid]
        load = m["load"].replace(" kg", "\u00a0kg").replace(" × ", "\u00a0×\u00a0")
        out += f'<li><img src="{xs(c)}" alt="" loading="lazy" width="40" height="60"><span><b>{n}\u00a0×</b> {SHORT[c["id"]]} {load}<br><small class="src">{mid}</small></span></li>'
    return out


def plan_text(items):
    return ", ".join(f"{n} × {mid}" for n, mid in items)


DATA_JS = json.dumps({"wa": WA, "email": CONFIG["EMAIL"], "endpoint": CONFIG["LEAD_ENDPOINT"], "plans": PLANS,
                      "cats": [{k: v for k, v in c.items()} for c in CATS]}, ensure_ascii=False)
HOME_PRELOAD = '<link rel="preload" href="/assets/video/hero_storefront-poster.webp" as="image" fetchpriority="high">'  # LCP главной
HEAD = (SRC / "_head.html").read_text(encoding="utf-8")
FOOT = (SRC / "_foot.html").read_text(encoding="utf-8")
FOOT_SOL = '<a href="/sectores/">Todos los sectores</a>'  # колонку заполняет раздел sectores через FOOTER
COMMON = {
    "{{LOGO}}": LOGO, "{{V}}": V, "{{PHONE}}": CONFIG["PHONE"], "{{PHONE_TEL}}": CONFIG["PHONE_TEL"], "{{EMAIL}}": CONFIG["EMAIL"],
    "{{CATALOG_PDF}}": CONFIG["CATALOG_PDF"], "{{FOOT_SOL}}": FOOT_SOL,
    "{{LEGAL_NAME}}": LEGAL["name"], "{{LEGAL_CIF}}": LEGAL["cif"], "{{LEGAL_ADDR}}": f'{LEGAL["street"]}, {LEGAL["zip"]} {LEGAL["city"]}',
    "{{WA}}": wa("Hola, quiero información sobre las máquinas LamaLux."),
    "{{WA_PRICE}}": wa("Hola, quiero precio de lavadoras y secadoras LamaLux. Mi negocio es:"),
    "{{WA_APP}}": wa("Hola, quiero ver una demo de la app de reservas y pago de LamaLux."),
    "{{WA_T1}}": wa("Hola, quiero el precio de una máquina LamaLux. Modelo o capacidad que busco:"),
    "{{WA_T2}}": wa("Hola, quiero montar una lavandería autoservicio. ¿Me ayudáis a elegir el equipo?"),
    "{{WA_T3}}": wa("Hola, ¿qué máquinas tenéis ahora en almacén?"),
    "{{WA_T4}}": wa("Hola, ¿me mandáis un vídeo de una máquina LamaLux funcionando? Modelo:"),
    "{{WA_T5}}": wa("Hola, ¿me enviáis el catálogo LamaLux y los precios por WhatsApp?"),
}
PAGES = []  # (path, priority, lastmod) для sitemap
_GTM = CONFIG["GTM_ID"]
# Consent Mode v2, режим Basic: до выбора всё запрещено, GTM грузится, но не ставит cookies. Выбор хранится в localStorage.
COMMON["{{CONSENT_HEAD}}"] = ("" if not _GTM else
    "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
    "var c=null;try{c=JSON.parse(localStorage.getItem('lmx_consent'))}catch(e){}"
    "window.lmxConsent=c||{ads:false,analytics:false};"
    "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});"
    "if(c)gtag('consent','update',{ad_storage:c.ads?'granted':'denied',ad_user_data:c.ads?'granted':'denied',ad_personalization:c.ads?'granted':'denied',analytics_storage:c.analytics?'granted':'denied'});"
    "</script><script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
    "var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;"
    f"f.parentNode.insertBefore(j,f)}})(window,document,'script','dataLayer','{_GTM}');</script>")
COMMON["{{CONSENT_FOOT}}"] = ("" if not _GTM else
    '<div class="ckb" id="ckb" role="dialog" aria-labelledby="ckbT" hidden><p id="ckbT"><b>Cookies.</b> Usamos cookies de analítica y de publicidad '
    'de Google solo si las aceptas. <a href="/politica-de-cookies/">Más información</a></p>'
    '<div class="ckb-opts" id="ckbOpts" hidden><label><input type="checkbox" id="ckbA"> Analítica</label><label><input type="checkbox" id="ckbP"> Publicidad</label></div>'
    '<div class="ckb-acts"><button class="btn btn-primary" type="button" id="ckbNo">Rechazar</button>'
    '<button class="btn btn-line" type="button" id="ckbCfg">Configurar</button>'
    '<button class="btn btn-primary" type="button" id="ckbYes">Aceptar</button></div></div>')
COMMON["{{CONSENT_LINK}}"] = '<a href="#" id="ckbOpen">Configurar cookies</a>' if _GTM else ""
CURRENT = {"sec": None}  # какой раздел сейчас пишет страницы: его CSS подключается только на его страницах
COMMON["{{NPOINTS}}"] = str(json.loads((ROOT / "work" / "content" / "points.json").read_text(encoding="utf-8"))["network"]["points"])


def write_page(path, title, desc, body, ld=(), og="/assets/img/pack_mediana-1600.webp", home=False, index=True, data_extra=None, priority="0.6",
               head_extra="", canon=None, lastmod=None):
    """Единственный способ записать страницу. data_extra попадает в window.LMX_PAGE (общие данные в /js/data.js)."""
    data = f'<script>window.LMX_PAGE={json.dumps(data_extra, ensure_ascii=False)};</script>' if data_extra else ""
    # SEO 19.11.2026: приписка бренда только если Title с ней не длиннее 70 знаков
    if len(title) > 70 and title.endswith(" | LamaLux"):
        title = title[:-len(" | LamaLux")]
    rep = {**COMMON, "{{TITLE}}": esc(title), "{{DESC}}": esc(desc), "{{CANON}}": CONFIG["SITE_URL"] + (canon or path),
           "{{ROBOTS}}": "index,follow" if index else "noindex,follow", "{{OGTYPE}}": "website" if home else "article",
           "{{OGIMG}}": CONFIG["SITE_URL"] + og, "{{BODY}}": "home" if home else "sub", "{{DATA}}": data,
           "{{PRELOAD}}": (HOME_PRELOAD + (f'\n<meta name="msvalidate.01" content="{CONFIG["BING_VERIFY"]}">' if CONFIG.get("BING_VERIFY") else "") if home else "") + head_extra,
           "{{JSONLD}}": jsonld(*ld),
           "{{SECCSS}}": f'<link rel="stylesheet" href="/css/{CURRENT["sec"]}.css?v={V}">' if CURRENT["sec"] and (SRC / "css" / f'{CURRENT["sec"]}.css').exists() else ""}
    doc = HEAD + body + FOOT
    for k, v in rep.items():
        doc = doc.replace(k, v)
    left = re.findall(r"\{\{[^}]+\}\}", doc)
    assert not left, f"{path}: незаменённые {left[:4]}"
    txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", doc, flags=re.S)
    assert "—" not in re.sub(r"<[^>]+>", "", txt), f"{path}: длинное тире в тексте"
    dst = OUT / path.strip("/") / "index.html" if path != "/" else OUT / "index.html"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(doc, encoding="utf-8")
    if index:
        PAGES.append((path, priority, lastmod or TODAY))


def main_wrap(inner):
    return f'<main class="page"><div class="wrap">{inner}</div></main>'


# ------------------------------------------------------------------ главная
# ------------------------------------------------------------------ доверие: реальные точки, видео, отзывы
# Сеть Flander (Google Maps, 14.11.2026): work/content/points.json. Общие блоки для всех разделов.
NET = json.loads((ROOT / "work" / "content" / "points.json").read_text(encoding="utf-8"))
NETWORK, POINTS, GREVIEWS = NET["network"], NET["points"], NET["reviews"]
for _p in POINTS:
    _p["slug"] = slug(_p["address"])
    for ext in ("mp4", "webp", "jpg"):  # положи файл в site/assets/points/<slug>.<ext>, и он появится на сайте сам
        if (OUT / "assets" / "points" / f'{_p["slug"]}.{ext}').exists():
            _p["video" if ext == "mp4" else "photo"] = f'/assets/points/{_p["slug"]}.{ext}'
NET_TXT = {"points": str(NETWORK["points"]), "reviews": fmtn(NETWORK["reviews"]), "rating": str(NETWORK["rating"]).replace(".", ",")}


def stars_svg(r):
    """5 звёзд с дробным заполнением, как в Google."""
    pct = max(0, min(100, r / 5 * 100))
    return (f'<span class="gstars" role="img" aria-label="{str(r).replace(".", ",")} de 5"><span style="width:{pct:.0f}%"></span></span>')


def net_badge(dark=False):
    """Короткая плашка доверия: «4,5 ★ en Google · 515 reseñas · 17 lavanderías Flander»."""
    return (f'<a class="netb{" on-dark" if dark else ""}" href="/#red-flander"><b>{NET_TXT["rating"]}</b>{stars_svg(NETWORK["rating"])}'
            f'<span>{NET_TXT["reviews"]} reseñas en Google</span><span class="nb-x">{NET_TXT["points"]} lavanderías Flander en Valencia</span></a>')


COMMON["{{NETBADGE_LIGHT}}"] = net_badge()


def reviews_html(limit=6, point=None, head=True):
    """Настоящие отзывы Google с карточек лавандерий Flander. point = адрес, чтобы показать отзывы одной точки."""
    rv = [r for r in GREVIEWS if not point or r["point"] == point][:limit]
    if not rv:
        return ""
    by = {p["address"]: p for p in POINTS}
    cards = "".join(
        f'<figure class="grev">{stars_svg(r["rating"])}<blockquote>{esc(r["text"])}</blockquote>'
        f'<figcaption><b>{esc(r["author"])}</b><span>Lavandería Flander, {esc(r["point"])}</span>'
        + (f'<a href="{esc(by[r["point"]]["maps_url"])}" target="_blank" rel="noopener">Ver en Google</a>' if r["point"] in by else "")
        + "</figcaption></figure>" for r in rv)
    top = (f'<div class="grev-head"><span class="g-logo" aria-hidden="true">G</span><b>{NET_TXT["rating"]}</b>{stars_svg(NETWORK["rating"])}'
           f'<span>{NET_TXT["reviews"]} reseñas en Google</span></div>') if head else ""
    return f'<div class="grevs">{top}<div class="grev-row">{cards}</div></div>'


def _proj(lat, lon):
    """Точки Валенсии в SVG 1000×640 (равнопромежуточная проекция с поправкой cos φ)."""
    lat0, lon0, k = 39.4708, -0.3615, 12500
    import math
    return 500 + (lon - lon0) * k * math.cos(math.radians(lat0)), 330 - (lat - lat0) * k


def points_map_html(title=True):
    """Схема сети Flander: точки по координатам, список с рейтингами, Google Maps по клику (без загрузки до клика)."""
    dots, items = [], []
    for k, p in enumerate(sorted(POINTS, key=lambda p: -p["reviews"])):
        x, y = _proj(p["lat"], p["lon"])
        far = x < 40
        if far:  # Torrent: за краем схемы, стрелка у края
            x = 34
        r = 9 + min(p["reviews"], 120) ** .5 * 1.1  # размер точки по числу отзывов
        dots.append(f'<a class="pm-dot{" far" if far else ""}" href="{esc(p["maps_url"])}" target="_blank" rel="noopener" data-i="{k}" '
                    f'style="--x:{x / 10:.2f}%;--y:{y / 6.4:.2f}%;--r:{r:.0f}px" aria-label="{esc(p["address"])}, {p["city"]}: {str(p["rating"]).replace(".", ",")} estrellas, {p["reviews"]} reseñas"><span></span></a>')
        items.append(f'<li data-i="{k}"><a href="{esc(p["maps_url"])}" target="_blank" rel="noopener"><b>{esc(p["address"])}</b>'
                     f'<span>{esc(p["city"])}</span><span class="r">{str(p["rating"]).replace(".", ",")} ★ <small>({p["reviews"]})</small></span></a></li>')
    # ориентиры схемы: старое русло Турии (сад), центр, порт (координаты приблизительные, это схема, не карта)
    turia = [(39.4836, -0.4040), (39.4800, -0.3900), (39.4790, -0.3800), (39.4775, -0.3720), (39.4720, -0.3640), (39.4630, -0.3560), (39.4560, -0.3505), (39.4500, -0.3420)]
    tp = " ".join(f"{_proj(a, b)[0]:.0f},{_proj(a, b)[1]:.0f}" for a, b in turia)
    marks = [("Ciutat Vella", 39.4760, -0.3760), ("Jardín del Turia", 39.4712, -0.3615), ("Malva-rosa", 39.4760, -0.3260)]
    lbls = "".join(f'<span class="pm-lbl" style="--x:{_proj(a, b)[0] / 10:.1f}%;--y:{_proj(a, b)[1] / 6.4:.1f}%">{n}</span>' for n, a, b in marks)
    q = quote("Lavandería Autoservicio Flander Valencia")
    head = (f'<div class="pm-head"><h2 class="h2">{NET_TXT["points"]} lavanderías Flander abiertas en Valencia.</h2>'
            f'<p class="lead">La misma empresa que está detrás de LamaLux. Abren a las 8:00. '
            f'{NET_TXT["rating"]} ★ de media con {NET_TXT["reviews"]} reseñas en Google.</p></div>') if title else ""
    return (f'<div class="pmap">{head}<div class="pm-grid"><div class="pm-board" data-maps="https://www.google.com/maps?q={q}&output=embed">'
            f'<svg class="pm-sea" viewBox="0 0 1000 640" preserveAspectRatio="none" aria-hidden="true"><path d="M1000 0H880C868 140 858 280 872 400C884 500 905 580 920 640H1000Z"/>'
            f'<polyline class="pm-turia" points="{tp}"/></svg>{lbls}<span class="pm-lbl sea" style="--x:89%;--y:9%">Mediterráneo</span>'
            + "".join(dots) +
            f'<button type="button" class="pm-load btn btn-ghost" title="Al cargar el mapa, Google puede instalar cookies">Abrir en Google Maps</button>'
            f'<span class="pm-cookie">Al abrir el mapa, Google puede instalar cookies.</span></div>'
            f'<ol class="pm-list">{"".join(items)}</ol></div></div>')


FLANDER_PHOTOS = {m["file"].rsplit("/", 1)[1]: m for m in json.loads((ROOT / "work" / "flander_photos" / "manifest.json").read_text(encoding="utf-8"))}


def flander_img(name, sizes="(max-width:700px) 90vw, 40vw", cls="", eager=False):
    """Настоящее фото точки Flander (Google Maps, фото владельца). srcset с фактическими ширинами."""
    m = FLANDER_PHOTOS[name]
    small, big = m["sizes"]
    sw = small if m["orient"] == "h" else round(small)  # малая версия всегда ровно small px по ширине
    srcset = f'{m["file"]}-{small}.webp {sw}w, {m["file"]}-{big}.webp {m["w"]}w'
    return (f'<img src="{m["file"]}-{small}.webp" srcset="{srcset}" sizes="{sizes}" alt="{esc(m["caption"])}" '
            f'width="{m["w"]}" height="{m["h"]}"{"" if eager else " loading=\"lazy\""} decoding="async"{f" class=\"{cls}\"" if cls else ""}>')


# Видео владельца (14.11.2026): лавандерия Flander в Валенсии с машинами LamaLux (логотип LamaLux виден на панели).
# Смонтировано из work/owner_videos/: без клиентов в кадре, со стабилизацией, без звука.
OWNER_VIDEOS = {
    "flander_sala": ("h", "Lavadoras LamaLux en una lavandería Flander de Valencia"),
    "flander_tour": ("v", "Recorrido por una lavandería Flander equipada con LamaLux"),
}


def owner_video(name, cls="", caption=True):
    """Видео-петля из настоящей лавандерии: грузится только в зоне видимости (app.js, video.lazyv), на мобиле лёгкая версия."""
    o, cap = OWNER_VIDEOS[name]
    return (f'<figure class="ovid ovid-{o}{" " + cls if cls else ""}"><video class="lazyv" muted playsinline loop preload="none" '
            f'poster="/assets/video/{name}-poster.webp" data-src="/assets/video/{name}.mp4" data-src-sm="/assets/video/{name}-sm.mp4" '
            f'aria-label="{esc(cap)}"></video>' + (f"<figcaption>{esc(cap)}</figcaption>" if caption else "") + "</figure>")


def owner_videos_block():
    """Главная: «LamaLux en marcha», два настоящих видео из лавандерии Flander."""
    return ('<section class="sec enmarcha" aria-labelledby="h-marcha"><div class="wrap"><div class="sec-head">'
            '<h2 class="h2" id="h-marcha">LamaLux en marcha.</h2>'
            '<p class="lead">Así trabajan nuestras lavadoras en una lavandería Flander de Valencia. Vídeo real, sin montaje de estudio.</p></div>'
            f'<div class="em-grid">{owner_video("flander_sala", "em-a")}{owner_video("flander_tour", "em-b")}</div>'
            f'<div class="em-cta">{quiz_btn("Quiero este equipo", "Lavandería autoservicio", "Quiero un equipo como el de la lavandería Flander del vídeo.", ev="quiz_video", lg=True)}'
            '<a class="link" href="/franquicia/" data-ev="video_franquicia">O abre tu propia lavandería Flander</a></div>'
            '</div></section>')


def flander_gallery():
    """Мозаика: как выглядят лавандерии Flander изнутри и снаружи. Только реальные фото владельца."""
    tiles = [("fachada-amado-granell", "a", "Av. d'Amado Granell Mesado"), ("pasillo-portugal", "b", "Av. de Portugal"),
             ("interior-valladolid", "c", "Av. de Valladolid"), ("entrada-tamarit", "d", "Pl. Tamarit Olmos"), ("pago-tamarit", "e", "Pago con tarjeta y monedas")]
    return ('<div class="fgal">' + "".join(
        f'<figure class="fg-{k}">{flander_img(n, "(max-width:700px) 80vw, 33vw")}<figcaption>{esc(c)}</figcaption></figure>' for n, k, c in tiles)
        + '</div><p class="fgal-src">Fotos de las propias lavanderías Flander publicadas en Google Maps.</p>')


def point_media_html():
    """Живые видео и фото точек: файл site/assets/points/<slug>.(mp4|webp|jpg) подхватывается сам; нет файлов = блока нет."""
    pts = [p for p in POINTS if p.get("video") or p.get("photo")]
    vids = NET.get("videos", [])  # видео-отзывы владельцев: {"src", "poster", "who", "text"} в points.json
    if not pts and not vids:
        return ""
    cards = "".join(
        f'<article class="real">' + (f'<video muted playsinline loop preload="none" class="lazyv" data-src="{esc(p["video"])}"'
                                     + (f' poster="{esc(p["photo"])}"' if p.get("photo") else "") + "></video>" if p.get("video")
                                     else f'<img src="{esc(p["photo"])}" alt="Lavandería Flander, {esc(p["address"])}" loading="lazy">')
        + f'<div class="cap"><b>{esc(p["address"])}</b><span>{esc(p["city"])} · {str(p["rating"]).replace(".", ",")} ★</span></div></article>' for p in pts)
    cards += "".join(
        f'<article class="real"><video muted playsinline loop preload="none" class="lazyv" data-src="{esc(v["src"])}" poster="{esc(v.get("poster", ""))}"></video>'
        f'<div class="cap"><b>{esc(v["who"])}</b><span>{esc(v.get("text", ""))}</span></div></article>' for v in vids)
    return f'<div class="real-row" style="margin-top:28px">{cards}</div>'


def flander_home():
    """Главная: сеть Flander (карта точек + настоящие отзывы Google). Бренд «крупной компании» на реальных данных."""
    return (f'<section class="sec red" id="red-flander" aria-label="Lavanderías Flander en Valencia"><div class="wrap">{points_map_html()}'
            f'{flander_gallery()}{reviews_html(6)}<p class="red-foot">¿Quieres abrir una lavandería como estas? '
            f'<a class="link" href="/franquicia/" data-ev="home_franquicia">Así funciona la franquicia Flander</a></p></div></section>')


def build_home():
    fams = "".join(
        f'<button type="button" role="tab" class="fam" data-cat="{c["id"]}" aria-selected="{"true" if k == 0 else "false"}">'
        f'<img src="{xs(c)}" alt=""><span class="t"><b>{c["card"]}</b><span>{c["range"].replace("–", " a ")}, {len(c["models"])} modelos</span></span></button>'
        for k, c in enumerate(CATS))
    c0 = CATS[0]
    lineup = "".join(
        f'<button class="mach" type="button" role="radio" aria-checked="{"true" if i == 0 else "false"}" aria-pressed="{"true" if i == 0 else "false"}" data-i="{i}" style="--h:{m["h"]}" aria-label="{m["model"]}, {m["load"]}">'
        + ('<span class="tag">Nueva</span>' if m["isNew"] else "")
        + f'<span class="dim"><span>{m["h"]} mm</span></span><img src="{c0["front"]}" alt="" width="{round(m["h"] * c0["ar"])}" height="{m["h"]}">'
        f'<span class="cap"><b>{m["load"]}</b><span>{m["model"]}</span></span></button>' for i, m in enumerate(c0["models"]))
    m0 = c0["models"][0]
    detail = (f'<div class="detail-photo"><img src="{c0["side"]}" alt="{c0["single"]} LamaLux {m0["model"]}" loading="lazy"></div><div>'
              f'<p class="kicker">{c0["single"]}</p><h3 class="h3">{m0["load"]} · {m0["model"]}</h3><p class="desc">{c0["short"]}</p>'
              + '<dl class="specs">' + "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in m0["rows"][:4]) + "</dl>"
              f'<div class="detail-cta">{wa_btn("Hola, quiero el precio de la lavadora LX13-W (13 kg).", ev="wa_model")}</div>'
              f'<p class="more"><a class="link" href="{m0["url"]}">Ficha completa del {m0["model"]}</a></p></div>')
    packs = ""
    for name, size, items, img, biz in PACKS:
        msg = f"Hola, quiero el precio del pack «{name}» ({size}): {plan_text(items)}."
        packs += (f'<article class="pack"><figure><img src="/assets/img/{img}-960.webp" alt="" loading="lazy" width="960" height="540"></figure>'
                  f'<div class="body"><h3>{name}</h3><p class="size">{size}</p><ul>{plan_list(items)}</ul>'
                  f'<div class="acts">{quiz_btn("Pedir precio", biz, msg, items, ev="quiz_pack")}</div></div></article>')
    faq = [("¿Cuánto cuesta una lavadora industrial?", "Depende del modelo y de cuántas máquinas lleves. Escríbenos por WhatsApp y te enviamos el precio."),
           ("¿Cuánto tarda en llegar?", "Si está en almacén, sale en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses."),
           ("¿Qué garantía tienen?", "3 años. Los dos primeros, garantía completa con reparación por nuestro técnico. El tercero cubre las piezas. El servicio técnico sigue después."),
           ("¿Se puede pagar a plazos?", "Sí. Pagas la mitad al principio y el resto en 6 a 12 meses, directamente con LamaLux y sin banco."),
           ("¿Necesitan bancada o anclajes?", "No. Son soft mount: se colocan con un transpalé y se conectan a luz y agua."),
           ("¿Qué pagos aceptan?", "Monedas y fichas, QR, tarjeta y pago desde la app.")]
    # 27.11: блок «¿Ya tienes lavandería?» ведёт на страницы раздела ofertas (src/sections/ofertas.py)
    ofertas = "".join(f'<a class="card" href="{u}" data-ev="home_oferta"><b>{t}</b><span>{d}</span></a>' for u, t, d in [
        ("/mas-maquinas-en-el-mismo-local/", "Más máquinas en el mismo local", "Lavadora y secadora en el hueco de una."),
        ("/renovar-maquinas-de-lavanderia/", "Renovar tus máquinas", "Cambia las viejas por nuevas, en tu color."),
        ("/financiacion/", "Pago a plazos sin banco", "La mitad al principio y el resto en 6 a 12 meses."),
        ("/servicio-tecnico/", "Servicio técnico propio", "Montaje, repuestos en stock y soporte 24/7.")])
    body = (SRC / "index.html").read_text(encoding="utf-8")
    for k, v in {"{{OFERTAS}}": ofertas, "{{FAMCARDS}}": fams, "{{LINEUP}}": lineup, "{{DETAIL}}": detail, "{{PACKS}}": packs, "{{FAQ}}": faq_html(faq), "{{PROOF}}": flander_home(), "{{NETBADGE}}": net_badge(dark=True), "{{NPOINTS}}": NET_TXT["points"], "{{ENMARCHA}}": owner_videos_block()}.items():
        body = body.replace(k, v)
    ld = [{"@context": "https://schema.org", **ORG},
          {"@context": "https://schema.org", "@type": "WebSite", "name": "LamaLux", "url": CONFIG["SITE_URL"] + "/", "inLanguage": "es-ES"},
          faq_ld(faq)]
    write_page("/", "Lavadoras y secadoras industriales para lavanderías | LamaLux",
               "Lavadoras industriales de 13 a 45 kg, secadoras y columnas para lavanderías autoservicio, hostels y hoteles. 3 años de garantía. Precio por WhatsApp.",
               body, ld, home=True, priority="1.0")


# ------------------------------------------------------------------ ficha, sobre, 404
def render_tables():
    tabs, panels = [], []
    for k, c in enumerate(S.ORDER):
        name = S.T["es"]["cat"][c][0]
        ms = S.models(c)
        body, grp = "", None
        for g, label, vals in S.rows(c, "es"):
            if g != grp:
                body += f'<tr class="grp"><th colspan="{len(ms) + 1}">{esc(g)}</th></tr>'; grp = g
            if label.startswith(("Medidas", "Embalaje")):
                label = label.replace("Medidas (", "Medidas, mm (") if label.startswith("Medidas") else "Embalaje, mm"
                vals = [v.replace(" mm", "") for v in vals]
            if len(set(vals)) == 1 and len(vals[0]) > 18:
                body += f'<tr><th scope="row">{esc(label)}</th><td class="wide" colspan="{len(ms)}">{esc(vals[0])}</td></tr>'
            else:
                body += f'<tr><th scope="row">{esc(label)}</th>' + "".join(f"<td>{esc(v)}</td>" for v in vals) + "</tr>"
        head = '<thead><tr><th scope="col">Modelo</th>' + "".join(f'<th scope="col"><a href="{CAT[c]["models"][i]["url"]}" style="color:#fff">{m}</a></th>' for i, m in enumerate(ms)) + "</tr></thead>"
        tabs.append(f'<button type="button" role="tab" aria-controls="t-{c}" aria-selected="{"true" if k == 0 else "false"}">{name} <small>{len(ms)} modelos</small></button>')
        panels.append(f'<div class="tbl-panel" id="t-{c}" role="tabpanel"{"" if k == 0 else " hidden"}><div class="tbl-wrap"><table class="spec">'
                      f'<caption class="sr">{name}: ficha técnica completa</caption>{head}<tbody>{body}</tbody></table></div></div>')
    return "".join(tabs), "".join(panels)


def build_misc():
    tabs, panels = render_tables()
    cr = [("Inicio", "/"), ("Ficha técnica", "/ficha-tecnica/")]
    write_page("/ficha-tecnica/", "Ficha técnica de lavadoras y secadoras industriales | LamaLux",
               "Todas las cifras de las 21 máquinas LamaLux: carga, tambor, centrifugado, factor G, potencia, gas, medidas y peso. Para tu instalador.",
               main_wrap(crumbs_html(cr) + '<div class="page-head solo"><h1 class="h h1">Ficha técnica</h1><p class="answer">Todas las cifras de las 21 máquinas, para tu instalador. Medidas en milímetros: ancho × fondo × alto.</p>'
                         f'<div class="cta-row"><a class="btn btn-primary" href="{CONFIG["CATALOG_PDF"]}" download data-ev="catalog_download"><svg class="ico"><use href="#i-down"/></svg>Catálogo PDF</a>'
                         f'{line_wa("Hola, necesito medidas de instalación de una máquina LamaLux:", "Pedir medidas de instalación")}</div></div>'
                         f'<div class="tabs" role="tablist" id="tblTabs">{"".join(tabs)}</div><p class="tbl-hint">Desliza la tabla para ver todos los modelos →</p><div style="margin-top:20px">{panels}</div>'), [crumbs_ld(cr)], priority="0.7")
    facts = [("Qué vende LamaLux", "Lavadoras industriales soft mount de 13 a 45 kg, secadoras de 13 a 33 kg, secadoras dobles y columnas lavadora y secadora, con app de pago y dosificación de detergente."),
             ("Para quién", "Lavanderías autoservicio, tintorerías, hostels, apartamentos turísticos, residencias, hoteles y restaurantes en España."),
             ("Garantía", "3 años: 2 completos, con reparación por nuestro técnico, y el tercero en piezas. Servicio técnico también después. Repuestos esenciales en stock. Soporte 24/7."),
             ("Pago", "A plazos y sin banco: la mitad al principio y el resto en 6 a 12 meses."),
             ("Calidad", "Cada máquina pasa 48 horas de prueba de carga tras el montaje. Vida útil de diseño: 35.000 ciclos."),
             ("Entrega", "Desde almacén en 24 horas tras el pago. Bajo pedido, de 3 a 4 meses."),
             ("Experiencia", "Equipo con 15 años de experiencia en equipar lavanderías."),
             ("Contacto", f'Teléfono y WhatsApp {CONFIG["PHONE"]}, email {CONFIG["EMAIL"]}.'),
             ("Empresa", f'LamaLux es una marca de {LEGAL["name"]}, CIF {LEGAL["cif"]}.'),
             ("Sede", f'{LEGAL["street"]}, {LEGAL["zip"]} {LEGAL["city"]}.')]
    cr = [("Inicio", "/"), ("Sobre LamaLux", "/sobre-lamalux/")]
    body = ('<main class="about">'
            f'<section class="about-hero on-dark"><div class="about-media" aria-hidden="true">{flander_img("fachada-amado-granell", "100vw", eager=True)}</div>'
            f'<div class="wrap">{crumbs_html(cr)}<div class="about-head">{net_badge(dark=True)}<h1 class="h h1">Sobre LamaLux</h1>'
            f'<p class="answer">LamaLux es la marca de maquinaria de {esc(LEGAL["name"])}, la empresa de Valencia que está detrás de las lavanderías autoservicio Flander. '
            'Vendemos lavadoras y secadoras industriales en toda España y montamos lavanderías llave en mano.</p></div></div></section>'
            '<div class="wrap"><section class="about-facts"><h2 class="h2">La empresa en cifras y datos.</h2><dl class="kvg">'
            + "".join(f"<div><dt>{a}</dt><dd>{esc(b)}</dd></div>" for a, b in facts) + "</dl></section></div>"
            f'<section class="sec red" id="red-flander"><div class="wrap">{points_map_html()}{flander_gallery()}{reviews_html(6)}</div></section>'
            + owner_videos_block()
            + f'<div class="wrap about-cta">{cta_box(title="¿Hablamos de tu proyecto?", text="Cuéntanos qué negocio tienes y te proponemos el equipo y el precio.")}</div></main>')
    write_page("/sobre-lamalux/", "Sobre LamaLux: maquinaria industrial de lavandería en España", "Quiénes somos, qué vendemos, garantía, plazos de entrega y contacto de LamaLux.",
               body, [crumbs_ld(cr), {"@context": "https://schema.org", "@type": "AboutPage", "about": {"@id": ORG["@id"]}}, {"@context": "https://schema.org", **ORG}], priority="0.5")
    # Aviso legal (art. 10 LSSI) y privacidad (RGPD): plantilla con los datos reales; revisar con el abogado del cliente
    who = f'{LEGAL["name"]}, CIF {LEGAL["cif"]}, con domicilio en {LEGAL["street"]}, {LEGAL["zip"]} {LEGAL["city"]} (España)'
    aviso = [("Titular", f"Este sitio web pertenece a {who}. LamaLux es una marca de {LEGAL['name']}."),
             ("Contacto", f'Email {CONFIG["EMAIL"]}, teléfono {CONFIG["PHONE"]}.'),
             ("Actividad", "Venta de lavadoras, secadoras y equipos para lavanderías y negocios con lavandería propia."),
             ("Uso del sitio", "La información del sitio es orientativa. Precios, plazos y configuraciones se confirman en cada presupuesto."),
             ("Propiedad intelectual", f"Los textos, imágenes y la marca LamaLux pertenecen a {LEGAL['name']} o se usan con permiso. No se pueden reproducir sin autorización."),
             ("Enlaces", "Los enlaces a sitios de terceros, como los ayuntamientos, se ofrecen como ayuda. No respondemos de su contenido."),
             ("Ley aplicable", "Se aplica la legislación española.")]
    priv = [("Responsable", f"{who}. Email {CONFIG['EMAIL']}."),
            ("Qué datos tratamos", "Los que nos envías al pedir presupuesto: nombre, teléfono, tipo de negocio y lo que escribas en el mensaje. El teléfono es obligatorio: sin él no podemos responderte."),
            ("Programa de referidos", "Solo tratamos los datos de quien recomienda: nombre, teléfono y código. No pedimos datos de otras personas: tu contacto nos escribe él mismo con tu código."),
            ("Para qué", "Para responder a tu solicitud y preparar el presupuesto. No enviamos publicidad sin tu permiso."),
            ("Base legal", "Tu consentimiento al enviarnos la solicitud y la aplicación de medidas precontractuales a petición tuya. Puedes retirar tu consentimiento cuando quieras escribiendo al email de arriba."),
            ("Cómo nos llegan", "Al enviar un formulario, los datos se guardan en el servidor de esta web (Unión Europea) y nos llegan por correo electrónico. Además se abre tu WhatsApp o tu correo con el mensaje escrito, si eliges ese canal."),
            ("Cuánto tiempo", "Mientras atendemos tu solicitud y, si eres cliente, mientras dure la relación. Después, solo el tiempo que exigen las obligaciones legales y fiscales."),
            ("Destinatarios", "No cedemos tus datos a terceros salvo obligación legal. Proveedores que tratan datos por nuestra cuenta: el alojamiento de la web (Hetzner, Unión Europea), el correo electrónico (Google) y WhatsApp (Meta), que trata los mensajes según sus propias condiciones."),
            ("Transferencias internacionales", "Algunos proveedores (por ejemplo Meta o Google) pueden tratar datos fuera del Espacio Económico Europeo con las garantías del Marco de Privacidad de Datos UE-EE. UU. o cláusulas contractuales tipo."),
            ("Tus derechos", f"Acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {CONFIG['EMAIL']}. Puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es)."),
            ("Cookies", "Esta web no usa cookies de analítica ni de publicidad. Detalle en la Política de cookies.")]
    cookies = [("Qué usamos", "Esta web no instala cookies propias de analítica ni de publicidad."),
               ("Almacenamiento local técnico", "Guardamos en tu navegador (localStorage) la fecha en que cerraste los avisos «¿Te ayudamos a elegir?» y «Antes de irte», para no repetirlos durante 2 o 3 días. No contiene datos personales y puedes borrarlo desde tu navegador."),
               ("Google Maps", "Los mapas de Google solo se cargan si pulsas «Abrir en Google Maps» o «Ver en Google Maps». Al cargarlos, Google puede instalar sus propias cookies. Más información en policies.google.com/technologies/cookies."),
               ("Enlaces a WhatsApp e Instagram", "Al pulsarlos sales a servicios de Meta, que aplican sus propias políticas de cookies."),
               ("Cambios", "Si en el futuro activamos analítica o publicidad, te pediremos permiso antes con un aviso de cookies y actualizaremos esta página.")]
    for path, title, h1, rows in (("/aviso-legal/", "Aviso legal | LamaLux", "Aviso legal", aviso),
                                   ("/politica-de-privacidad/", "Política de privacidad | LamaLux", "Política de privacidad", priv),
                                   ("/politica-de-cookies/", "Política de cookies | LamaLux", "Política de cookies", cookies)):
        cr = [("Inicio", "/"), (h1, path)]
        write_page(path, title, f"{h1} de LamaLux, marca de {LEGAL['name']} (CIF {LEGAL['cif']}).",
                   main_wrap(crumbs_html(cr) + f'<div class="page-head solo"><h1 class="h h1">{h1}</h1></div><div class="prose">'
                             + "".join(f"<h2>{a}</h2><p>{esc(b)}</p>" for a, b in rows) + f'<p class="src">Actualizado: {HOY_ES}.</p></div>'),
                   [crumbs_ld(cr)], priority="0.2")
    write_page("/404/", "Página no encontrada | LamaLux", "La página no existe.",
               main_wrap('<div class="page-head solo nf"><h1 class="h h1">Esta página no existe.</h1><p class="answer">Vuelve al inicio o escríbenos y te ayudamos.</p>'
                         f'<div class="cta-row"><a class="btn btn-primary btn-lg" href="/">Ir al inicio</a>{line_wa("Hola, busco información sobre:", "Escribir por WhatsApp", lg=True)}</div></div>'), index=False)
    shutil.copy(OUT / "404" / "index.html", OUT / "404.html")


# ------------------------------------------------------------------ sitemap, robots, llms.txt
def build_seo_files():
    url = CONFIG["SITE_URL"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, pr, lm in PAGES:
        sm.append(f"<url><loc>{url}{path}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")
    # ИИ-поисковикам открываем всё: ответы ChatGPT/Perplexity/Gemini/Claude опираются на эти страницы
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Applebot-Extended", "CCBot"]
    robots = "User-agent: *\nAllow: /\nDisallow: /404/\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {url}/sitemap.xml\n"
    (OUT / "robots.txt").write_text(robots, encoding="utf-8")
    lines = ["# LamaLux", "",
             "> LamaLux vende lavadoras y secadoras industriales para lavanderías autoservicio, tintorerías, hostels, residencias y hoteles en España. "
             "Lavadoras soft mount de 13 a 45 kg, secadoras de 13 a 33 kg, secadoras dobles y columnas. 3 años de garantía, 48 horas de prueba de carga por máquina, "
             "envío desde almacén en 24 horas tras el pago (bajo pedido 3 a 4 meses). Precio por WhatsApp +34 613 856 675 o info@lamalux.com.", "",
             "## Máquinas", f"- [Todas las máquinas]({url}/maquinas/): 21 modelos en 4 familias",
             *[f"- [{FAM[c['id']][2]}]({url}{c['url']}): {c['range']}, modelos {', '.join(m['model'] for m in c['models'])}" for c in CATS],
             f"- [Ficha técnica completa]({url}/ficha-tecnica/): carga, tambor, centrifugado, factor G, potencia, gas, medidas y peso",
             f"- [Catálogo PDF]({url}{CONFIG['CATALOG_PDF']})", "",
             "## Guías", *[f"- [{g['title']}]({url}/guias/{g['slug']}/): {g['answer']}" for g in GUIDES.values()], "",
             "## Empresa", f"- [Sobre LamaLux]({url}/sobre-lamalux/)", f"- [Zonas de España]({url}/zonas/)", ""]
    lines += LLMS_EXTRA  # разделы добавляют свои строки через llms()
    (OUT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")
    if CONFIG.get("INDEXNOW_KEY"):  # подтверждение ключа IndexNow
        (OUT / f"{CONFIG['INDEXNOW_KEY']}.txt").write_text(CONFIG["INDEXNOW_KEY"], encoding="utf-8")


# ------------------------------------------------------------------ файлы деплоя: редиректы и заголовки
SOLUCIONES_301 = [("/soluciones/", "/sectores/")] + [(f"/soluciones/{k}/", f"/sectores/{v}/") for k, v in SOL_URL.items()]


def build_deploy_files():
    """site/_redirects и site/_headers (Cloudflare Pages / Netlify) и deploy/nginx-lamalux.conf (свой сервер).
    Карта старого lamalux.es: work/research/redirects.csv (исследование 14.11). 410 умеет только nginx."""
    import csv
    from urllib.parse import urlparse
    rows = list(csv.DictReader((ROOT / "work" / "research" / "redirects.csv").open(encoding="utf-8")))
    rules = [(o, n, "301") for o, n in SOLUCIONES_301]
    gone = []
    for r in rows:
        old = urlparse(r["old_url"]).path or "/"
        if r["code"] in ("301", "302"):
            rules.append((old, urlparse(r["new_url"]).path or "/", r["code"]))
        elif r["code"] == "410":
            gone.append(old)
    exact = [x for x in rules if not x[0].endswith("*")]
    # старые адреса без слэша на конце (Cloudflare сам их не нормализует для несуществующих путей)
    exact += [(o.rstrip("/"), n, c) for o, n, c in list(exact) if o.endswith("/") and len(o) > 1 and "." not in o.rsplit("/", 2)[-2]]
    splat = [x for x in rules if x[0].endswith("*")]
    (OUT / "_redirects").write_text("# 301/302 со старого lamalux.es и /soluciones/ (сгенерировано src/build_site.py)\n"
                                    + "".join(f"{o} {n} {c}\n" for o, n, c in exact + splat), encoding="utf-8")
    (OUT / "_headers").write_text("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Strict-Transport-Security: max-age=300
/css/*
  Cache-Control: public, max-age=31536000, immutable
/js/*
  Cache-Control: public, max-age=31536000, immutable
/assets/*
  Cache-Control: public, max-age=604800
/catalogo/*
  Cache-Control: public, max-age=86400
""", encoding="utf-8")
    dep = ROOT / "deploy"; dep.mkdir(exist_ok=True)
    host = urlparse(CONFIG["SITE_URL"]).netloc
    from urllib.parse import unquote  # nginx сравнивает location с уже раскодированным адресом (кириллица WordPress)
    loc = "".join(f"    location = {unquote(o)} {{ return {c} {n}; }}\n" for o, n, c in exact)
    loc += "".join(f"    location ^~ {unquote(o[:-1])} {{ return {c} {n}; }}\n" for o, n, c in splat)
    loc += "".join(f"    location {'^~ ' + unquote(g[:-1]) if g.endswith('*') else '= ' + unquote(g)} {{ return 410; }}\n" for g in gone)
    # add_header внутри location отменяет заголовки уровня server, поэтому общий набор повторяем в блоках кэша
    sec = ("add_header X-Content-Type-Options nosniff always; add_header Referrer-Policy strict-origin-when-cross-origin always; "
           "add_header X-Frame-Options SAMEORIGIN always; add_header Permissions-Policy \"camera=(), microphone=(), geolocation=()\" always; "
           "add_header Strict-Transport-Security \"max-age=300\" always;")
    cert = f"ssl_certificate /etc/letsencrypt/live/{host}/fullchain.pem; ssl_certificate_key /etc/letsencrypt/live/{host}/privkey.pem;"
    (dep / "nginx-lamalux.conf").write_text(f"""# nginx для статического сайта LamaLux (сгенерировано src/build_site.py). Корень: папка site/.
# Ставит deploy/setup_server.sh. HSTS 300 с: после недели без проблем поднять до 31536000 в build_deploy_files().
limit_req_zone $binary_remote_addr zone=lmxlead:1m rate=6r/m;  # заявки: не больше 6 в минуту с одного адреса
server {{
    listen 80; listen [::]:80;
    server_name {host} www.{host};
    location ^~ /.well-known/acme-challenge/ {{ root /var/www/acme; }}
    location / {{ return 301 https://{host}$request_uri; }}
}}
server {{
    listen 443 ssl; listen [::]:443 ssl; http2 on;
    server_name www.{host};
    {cert}
    return 301 https://{host}$request_uri;
}}
server {{
    listen 443 ssl; listen [::]:443 ssl; http2 on;
    server_name {host};
    {cert}
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_session_cache shared:SSL:10m; ssl_session_timeout 1d; ssl_session_tickets off;
    root /var/www/lamalux/site;
    charset utf-8;
    server_tokens off;
    # свой журнал: заходы из поиска по lamalux.online отдельно от других сайтов сервера (SEO 19.11.2026)
    access_log /var/log/nginx/lamalux.access.log;
    {sec}
    gzip on; gzip_vary on; gzip_min_length 512;
    gzip_types text/css application/javascript application/json image/svg+xml text/plain application/xml;
    error_page 404 /404.html;
    location ~ ^/_(redirects|headers)$ {{ return 404; }}
    # заявки со всех форм: deploy/lead_server.py сохраняет на сервере и шлёт письмо
    location = /api/lead {{ limit_req zone=lmxlead burst=5 nodelay; limit_req_status 429; client_max_body_size 32k;
        limit_except POST {{ deny all; }}
        proxy_pass http://127.0.0.1:8091; proxy_set_header X-Real-IP $remote_addr; proxy_set_header Host $host; }}
{loc}    location ~* ^/(css|js)/ {{ {sec} add_header Cache-Control "public, max-age=31536000, immutable"; }}
    location ^~ /assets/ {{ {sec} add_header Cache-Control "public, max-age=604800"; }}
    location ^~ /catalogo/ {{ {sec} add_header Cache-Control "public, max-age=86400"; }}
    location / {{ try_files $uri $uri/ =404; }}  # /maquinas -> 301 /maquinas/, без дублей
}}
""", encoding="utf-8")
    return len(exact) + len(splat), len(gone)


# ------------------------------------------------------------------ разделы (src/sections/*.py), см. src/sections/README.md
SECTIONS, FAILED, LLMS_EXTRA = {}, [], []


def load_sections():
    """Каждый раздел исполняется в копии глобальных имён ядра: write_page, esc, CATS и т.д. доступны как есть."""
    for f in sorted((ROOT / "src" / "sections").glob("*.py")):
        if f.name.startswith("_"):
            continue
        ns = {k: v for k, v in globals().items() if not k.startswith("__")}
        ns.update(__name__=f"sections.{f.stem}", __file__=str(f))
        try:
            exec(compile(f.read_text(encoding="utf-8"), str(f), "exec"), ns)
            SECTIONS[f.stem] = ns
        except Exception:
            traceback.print_exc(); FAILED.append(f"{f.stem} (загрузка)")


def write_atomic(dst, text):
    tmp = dst.with_name(dst.name + ".tmp")
    tmp.write_text(text, encoding="utf-8"); tmp.replace(dst)


CYR = re.compile(r"[А-Яа-яЁё]")


def strip_ru_comments(text, js=False):
    """Комментарии исходников на русском в выложенные CSS и JS не попадают (правило владельца: ничего русского на сайте).
    Убираются блоки /* ... */ с кириллицей, а в JS ещё и строчные // ... с кириллицей (// после пробела или с начала строки,
    чтобы не задеть https://). После этого кириллицы в файле быть не должно, иначе сборка падает."""
    text = re.sub(r"/\*.*?\*/", lambda m: "" if CYR.search(m.group(0)) else m.group(0), text, flags=re.S)
    if js:
        text = re.sub(r"(^|[ \t])//[^\n]*", lambda m: m.group(1) if CYR.search(m.group(0)) else m.group(0), text, flags=re.M)
    assert not CYR.search(text), "кириллица в CSS/JS вне комментария: " + CYR.search(text).string[max(0, CYR.search(text).start() - 60):CYR.search(text).start() + 20]
    return text


def build_assets():
    """CSS и JS ядра + всех разделов в один файл каждый (меньше запросов). Данные машин отдельно, в кэшируемом /js/data.js."""
    (OUT / "css").mkdir(parents=True, exist_ok=True); (OUT / "js").mkdir(exist_ok=True)
    for f in sorted((SRC / "css").glob("*.css")):  # CSS раздела отдельным файлом: грузится только на страницах раздела
        write_atomic(OUT / "css" / f.name, strip_ru_comments(f.read_text(encoding="utf-8")))
    css = [(SRC / "styles.css").read_text(encoding="utf-8")]
    js = [(SRC / "app.js").read_text(encoding="utf-8")] + [f";/* ---- {f.name} */\n" + f.read_text(encoding="utf-8") for f in sorted((SRC / "js").glob("*.js"))]
    write_atomic(OUT / "css" / "styles.css", strip_ru_comments("\n".join(css)))
    write_atomic(OUT / "js" / "app.js", strip_ru_comments("\n".join(js), js=True))
    write_atomic(OUT / "js" / "data.js", f"window.LMX={DATA_JS};\n")
    fav = LOGO.replace('viewBox="0 0 163 30"', 'viewBox="-1 -2 34 34"').replace('width="163" height="30"', 'width="32" height="32"')
    (OUT / "assets" / "favicon.svg").write_text(fav, encoding="utf-8")


def run_section(name):
    ns = SECTIONS[name]
    for d in ns.get("DIRS", []):
        shutil.rmtree(OUT / d, ignore_errors=True)
    CURRENT["sec"] = name
    try:
        ns["build"]()
    except Exception:
        traceback.print_exc(); FAILED.append(name)
    finally:
        CURRENT["sec"] = None


def build(only=None):
    load_sections()
    for ns in SECTIONS.values():  # колонка футера и строки llms.txt от разделов
        if ns.get("FOOTER"):
            COMMON["{{FOOT_SOL}}"] = "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in ns["FOOTER"])
        if callable(ns.get("llms")):
            try:
                LLMS_EXTRA.extend(ns["llms"]())
            except Exception:
                traceback.print_exc(); FAILED.append(f"llms")
    build_assets()
    if only:  # быстрая сборка одного раздела: остальное не трогаем, sitemap не пишем
        for name in only:
            assert name in SECTIONS or name in ("home", "misc"), f"нет раздела {name}; есть: home, misc, {', '.join(SECTIONS)}"
            build_home() if name == "home" else build_misc() if name == "misc" else run_section(name)
        print(f"собрано: {', '.join(only)}; страниц {len(PAGES)}" + (f"; ОШИБКИ: {', '.join(FAILED)}" if FAILED else ""))
        return not FAILED
    for d in ("ficha-tecnica", "sobre-lamalux", "aviso-legal", "politica-de-privacidad", "politica-de-cookies", "404"):
        shutil.rmtree(OUT / d, ignore_errors=True)
    build_home(); build_misc()
    for name in SECTIONS:
        run_section(name)
    build_seo_files()
    n301, n410 = build_deploy_files()
    print(f"редиректов: {n301}, 410: {n410}")
    print(f"страниц: {len(PAGES)} в sitemap (+404); разделы: {', '.join(SECTIONS)}" + (f"; ОШИБКИ: {', '.join(FAILED)}" if FAILED else ""))
    return not FAILED


if __name__ == "__main__":
    args = sys.argv[1:]
    only = args[args.index("--only") + 1].split(",") if "--only" in args else None
    sys.exit(0 if build(only) else 1)
