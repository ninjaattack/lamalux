"""Личная страница прачечной: готовая страница сайта на нужном языке + строка «Подготовлено для …»,
запрет индексации, код прачечной в ссылках WhatsApp и отметка «открыл». Сама ничего не выдумывает:
весь текст берётся со страницы сайта."""
import html
import json
import os
import re

from . import rules

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.environ.get("LAMALUX_SITE") or os.path.join(os.path.dirname(HERE), "site")
TM = os.path.join(os.path.dirname(HERE), "work", "i18n", "tm")
TAG = {"es": "Preparado para", "ca": "Preparat per a", "gl": "Preparado para", "eu": "Honentzat prestatua:", "en": "Prepared for"}
_slugs = {}


def _slug(lang, slug):
    if lang == "es":
        return slug
    if lang not in _slugs:
        try:
            with open(os.path.join(TM, lang + ".json"), encoding="utf-8") as f:
                _slugs[lang] = json.load(f).get("__slugs__", {})
        except OSError:
            _slugs[lang] = {}
    return _slugs[lang].get(slug, slug)


def site_path(offer, lang):
    """Адрес страницы сайта под предложение на нужном языке: /ca/financament/."""
    es = rules.OFFER_PAGE.get(offer, rules.OFFER_PAGE["renovar"])
    if lang == "es" or lang not in rules.PAGE_LANGS:
        return es
    return f"/{lang}/" + "/".join(_slug(lang, p) for p in es.strip("/").split("/")) + "/"


TRACK = """<script>(function(){var c=%s,t=0;function s(e,x){try{navigator.sendBeacon('/t',JSON.stringify({c:c,e:e,x:x||0}))}catch(_){}}
s('open');var i=setInterval(function(){if(document.visibilityState!=='visible')return;t+=15;s('read',t);if(t>=300)clearInterval(i)},15000);
document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href]');if(!a)return;
if(a.href.indexOf('wa.me')>-1)s('wa_click');else if(a.href.indexOf('tel:')===0)s('call_click');},true)})();</script>"""
STYLE = ("<style>.para-tag{display:inline-block;margin:0 0 18px;padding:9px 16px;border-radius:18px;"
         "background:rgba(255,255,255,.12);color:#fff;font:600 15px/1.35 var(--display,system-ui);letter-spacing:.01em}"
         ".para-tag b{font-weight:800}.para-tag i{font-style:normal;opacity:.72;margin-left:.35em}</style>")


def render(laundry, lang=None, offer=None):
    """HTML личной страницы или None, если страницы сайта нет (сайт не собран)."""
    lang = lang or laundry["lang"] or "es"
    offer = offer or laundry["offer"] or "renovar"
    path = os.path.join(SITE, site_path(offer, lang).strip("/"), "index.html")
    if not os.path.exists(path):
        path = os.path.join(SITE, site_path(offer, "es").strip("/"), "index.html")
        lang = "es"
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        h = f.read()
    from .texts import nice_name
    name = nice_name(laundry["name"], lang if lang in ("es", "ca", "gl") else "es")
    city = laundry["city"] or rules.clean_province(laundry["province"])
    tag = f'<p class="para-tag">{TAG.get(lang, TAG["es"])} <b>{html.escape(name)}</b>' + (f'<i>· {html.escape(city)}</i>' if city else "") + "</p>"
    h = re.sub(r'<meta content="index,follow" name="robots"/>', '<meta content="noindex,nofollow" name="robots"/>', h, count=1)
    h = re.sub(r'<link href="[^"]*" rel="canonical"/>', "", h, count=1)
    h = re.sub(r'<link href="[^"]*" hreflang="[^"]*" rel="alternate"/>', "", h)
    h2, n = re.subn(r'<nav aria-label="[^"]*"><ol class="crumbs">.*?</ol></nav>', lambda m: tag, h, count=1, flags=re.S)
    if not n:
        h2 = re.sub(r"(<h1\b)", lambda m: tag + m.group(1), h, count=1)
    # превью ссылки в WhatsApp строит телефон отправителя по og:title и og:image: в заголовке будет название прачечной
    h2 = re.sub(r'<meta content="([^"]*)" property="og:title"/>',
                lambda m: f'<meta content="{html.escape(name)}: {m.group(1).split(" | ")[0].split(":")[0]}" property="og:title"/>', h2, count=1)
    h2 = re.sub(r'<meta content="[^"]*" property="og:url"/>', "", h2, count=1)
    code = laundry["code"]
    h2 = re.sub(r'(href="https://wa\.me/\d+\?text=[^"]*)"', lambda m: m.group(1) + "%20%28ref%20" + code + '%29"', h2)
    h2 = h2.replace("</head>", STYLE + "</head>", 1)
    return h2.replace("</body>", TRACK % json.dumps(code) + "</body>", 1)
