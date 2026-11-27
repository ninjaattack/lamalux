#!/usr/bin/env python3
"""Языковые версии сайта: /en/, /ca/, /eu/, /gl/ из собранного испанского сайта (27.11.2026).

Испанский сайт собирает src/build_site.py. Этот скрипт идёт после него:

  .venv/bin/python -I tools/i18n.py extract   # собрать все испанские строки выбранных страниц в work/i18n/segments.json
  .venv/bin/python -I tools/i18n.py chunks    # нарезать непереведённое на пачки work/i18n/chunks/<lang>/NN.json
  .venv/bin/python -I tools/i18n.py merge     # влить готовые пачки work/i18n/out/<lang>/NN.json в память переводов tm/<lang>.json
  .venv/bin/python -I tools/i18n.py apply     # написать site/<lang>/…, hreflang и переключатель языка во все версии, sitemap

Как устроено:
- Переводятся только страницы из PREFIXES (продающие). Города, ниши и гиды остаются испанскими: сотни машинных
  переводов городских страниц Google считает спамом (тот же довод, что в README про «ниша × город»).
- Строка перевода = текст блока целиком; вложенные теги заменены на <1>…</1>, <2/>, чтобы переводчик видел фразу, а не куски.
- Память переводов: work/i18n/tm/<lang>.json {"испанская строка": "перевод"}. Нет перевода: остаётся испанский, строка
  попадает в отчёт apply. Сообщения в WhatsApp и названия ниш в заявке не переводятся: их читает менеджер-испанец.
- Адреса: /<lang>/ + переведённые части пути из tm/<lang>.json["__slugs__"]; если части нет, остаётся испанская.
"""
import json, re, sys, shutil
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Comment, Tag

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
W = ROOT / "work" / "i18n"
LANGS = {"en": ("English", "en", "en_GB"), "ca": ("Català", "ca-ES", "ca_ES"), "eu": ("Euskara", "eu-ES", "eu_ES"), "gl": ("Galego", "gl-ES", "gl_ES")}
ES_NAME = "Español"
# Что переводим: главная, предложения, машины, о компании, таблица, франшиза
PREFIXES = ["/", "/financiacion/", "/mas-maquinas-en-el-mismo-local/", "/renovar-maquinas-de-lavanderia/", "/servicio-tecnico/",
            "/maquinas/", "/sobre-lamalux/", "/ficha-tecnica/", "/franquicia/"]
SITE_URL = "https://lamalux.online"
INLINE = {"a", "b", "strong", "em", "i", "u", "span", "small", "br", "svg", "sup", "sub", "output", "abbr", "code", "wbr", "img", "use", "path", "circle", "rect", "g"}
VOID = {"br", "svg", "img", "wbr", "input"}
SKIP = {"script", "style", "noscript", "template"}
ATTRS = ["alt", "title", "aria-label", "placeholder", "data-for"]
META = [("name", "description"), ("property", "og:title"), ("property", "og:description"), ("name", "twitter:title"), ("name", "twitter:description")]
LETTER = re.compile(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]{2,}")
KEEP = re.compile(r"^(LamaLux|Flander|WhatsApp|Instagram|Google Maps|Google|LX\d+[-A-Z]*|pazl\.ai|info@\S+|\+?[\d\s]+|[\d\s.,×xX+kgmLGW/%€h]+)$")


def pages():
    out = []
    for f in sorted(SITE.rglob("index.html")):
        rel = "/" + str(f.parent.relative_to(SITE)).replace(".", "") + "/"
        rel = "/" if rel == "//" else rel
        if rel.split("/")[1] in LANGS:
            continue
        if rel == "/" or any(rel.startswith(p) for p in PREFIXES if p != "/"):
            out.append((rel, f))
    return out


def want(s):
    s = s.strip()
    return bool(s) and bool(LETTER.search(s)) and not KEEP.match(s)


def seg_of(el):
    """Содержимое блока с плейсхолдерами вместо вложенных тегов. Возвращает (строка, [теги по номерам])."""
    tags = []

    def ser(node):
        if isinstance(node, Comment):
            return ""
        if isinstance(node, NavigableString):
            return str(node).replace("<", "&lt;")
        n = len(tags) + 1
        tags.append(node)
        if node.name in VOID or not node.contents:
            return f"<{n}/>"
        return f"<{n}>" + "".join(ser(c) for c in node.contents) + f"</{n}>"
    return "".join(ser(c) for c in el.contents), tags


def trim(s):
    """Отделить пробелы и пустые плейсхолдеры по краям: в перевод идёт только фраза."""
    m = re.match(r"^((?:\s|<\d+/>)*)(.*?)((?:\s|<\d+/>)*)$", s, re.S)
    return m.group(1), m.group(2), m.group(3)


def blocks(soup):
    """Обход: (элемент, 'mixed') для блоков с текстом и строчными тегами, (текстовый узел, 'text') для остальных."""
    out = []

    def walk(el):
        if el.name in SKIP or "lang-sw" in (el.get("class") or []):
            return
        kids = [c for c in el.contents if not isinstance(c, Comment)]
        direct = [c for c in kids if isinstance(c, NavigableString) and str(c).strip()]
        tags_ = [c for c in kids if isinstance(c, Tag)]
        if direct and all(t.name in INLINE for t in tags_) and all(d.name in INLINE for t in tags_ for d in t.find_all(True)):
            out.append((el, "mixed"))
            return
        for d in direct:
            out.append((d, "text"))
        for t in tags_:
            walk(t)
    walk(soup.body or soup)
    return out


JS_CODE = {"ArrowDown", "ArrowLeft", "ArrowRight", "ArrowUp", "Content-Type", "Enter", "Escape", "IntersectionObserver", "NotAllowedError", "Email", "WhatsApp", "LamaLux"}
JS_MSG = re.compile(r"^(Hola|Programa de referidos: nueva)|\\n|^(Teléfono|Negocio|Ref|Sector|Ciudad|Local|Necesito|Nombre|Código|Mi código|Equipo|Empezar)\s*:?\s*$|^\W*(código|Código)\b|Quiero información|Mi cálculo")


def t_attrs(el):
    """Переводимые атрибуты тега: обычные и data-t-* (слова для скриптов)."""
    return [a for a in el.attrs if (a in ATTRS or a.startswith("data-t-")) and isinstance(el[a], str)]


def tl_parts(txt):
    """Шаблонные строки JS: (начало, конец, текст) кусков видимого текста между ${…} и тегами."""
    out = []
    for tl in re.finditer(r"`((?:[^`\\]|\\.)*)`", txt, re.S):
        pos = tl.start(1)
        for part in re.finditer(r"((?:[^$<]|\$(?!\{)|<(?![a-zA-Z/!]))+)|\$\{(?:[^{}]|\{[^{}]*\})*\}|<[^>]*>", tl.group(1), re.S):
            if part.group(1) is not None:
                raw = part.group(1)
                core = raw.strip().strip('">').strip()
                if core and re.search(r"[a-záéíóúñ]{3,}", core, re.I) and not re.search(r"[=;{}()\[\]\\*/_]", core) and want(core) and not JS_MSG.search(core) and not re.fullmatch(r"[a-z-]+:?", core):
                    a = pos + part.start(1) + raw.index(core)
                    out.append((a, a + len(core), core))
    return out


def js_strings(txt):
    """Строки интерфейса из JS: литералы в кавычках, одиночные слова с заглавной и текст между тегами в шаблонах."""
    out = set()
    for m in re.finditer(r"'((?:[^'\\\n]|\\.){3,}?)'|\"((?:[^\"\\\n]|\\.){3,}?)\"", txt):
        s = m.group(1) or m.group(2)
        if re.search(r"[<>={};$]|\\n|^\s*[.#\[]|querySelector|function|=>", s) or not want(s) or s in JS_CODE or JS_MSG.search(s):
            continue
        if re.search(r"[a-záéíóúñ] [a-záéíóúñ¿]", s, re.I) or re.fullmatch(r"\s?[A-ZÁÉÍÓÚÑ¿][a-záéíóúñü]{2,}[a-záéíóúñü .,:¿?]*", s):
            out.add(s)
    for _, _, core in tl_parts(txt):
        out.add(core)
    return out


def extract():
    segs, attrs, slugs, meta = {}, {}, set(), {}
    for rel, f in pages():
        soup = BeautifulSoup(f.read_text(encoding="utf-8"), "html.parser")
        for part in rel.strip("/").split("/"):
            if part:
                slugs.add(part)
        if soup.title and want(soup.title.string or ""):
            meta.setdefault(soup.title.string.strip(), rel)
        for k, v in META:
            for m in soup.find_all("meta", attrs={k: v}):
                if want(m.get("content", "")):
                    meta.setdefault(m["content"].strip(), rel)
        for node, kind in blocks(soup):
            if kind == "mixed":
                s, _ = seg_of(node)
                _, core, _ = trim(s)
            else:
                core = str(node).strip()
            if want(re.sub(r"<[^>]+>", "", core)):
                segs.setdefault(core, rel)
        for el in soup.find_all(True):
            if el.name in SKIP:
                continue
            for a in t_attrs(el):
                if want(el[a]) or (a.startswith("data-t-") and el[a].strip()):
                    attrs.setdefault(el[a].strip(), rel)
    js = set()
    for f in [SITE / "js" / "app.js"]:
        js |= js_strings(f.read_text(encoding="utf-8"))
    data = json.loads((SITE / "js" / "data.js").read_text(encoding="utf-8").split("=", 1)[1].rstrip(";\n"))

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k not in ("url", "front", "side", "wa", "email", "endpoint", "id", "model"):
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        elif isinstance(o, str) and want(o):
            js.add(o)
    walk(data)
    W.mkdir(parents=True, exist_ok=True)
    allseg = list(dict.fromkeys(list(meta) + list(segs) + list(attrs) + sorted(js)))
    (W / "segments.json").write_text(json.dumps({"segments": allseg, "slugs": sorted(slugs)}, ensure_ascii=False, indent=0), encoding="utf-8")
    words = sum(len(re.sub(r"<[^>]+>", " ", s).split()) for s in allseg)
    print(f"страниц {len(pages())}, строк {len(allseg)} (meta {len(meta)}, блоки {len(segs)}, атрибуты {len(attrs)}, js {len(js)}), слов {words}, частей адреса {len(slugs)}")


def load_tm(lang):
    p = W / "tm" / f"{lang}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def chunks(size=170):
    src = json.loads((W / "segments.json").read_text(encoding="utf-8"))
    for lang in LANGS:
        tm = load_tm(lang)
        todo = [s for s in src["segments"] if s not in tm]
        d = W / "chunks" / lang
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        for i in range(0, len(todo), size):
            (d / f"{i // size:02d}.json").write_text(json.dumps(todo[i:i + size], ensure_ascii=False, indent=0), encoding="utf-8")
        sl = [s for s in src["slugs"] if s not in tm.get("__slugs__", {})]
        if sl:
            (d / "slugs.json").write_text(json.dumps(sl, ensure_ascii=False, indent=0), encoding="utf-8")
        print(lang, "строк к переводу", len(todo), "пачек", -(-len(todo) // size), "частей адреса", len(sl))


def ph(s):
    return sorted(re.findall(r"<(\d+)/?>", s))


def merge():
    for lang in LANGS:
        tm = load_tm(lang)
        tm.setdefault("__slugs__", {})
        bad = 0
        for f in sorted((W / "out" / lang).glob("*.json")) if (W / "out" / lang).exists() else []:
            src_f = W / "chunks" / lang / f.name
            if not src_f.exists():
                continue
            src, dst = json.loads(src_f.read_text(encoding="utf-8")), json.loads(f.read_text(encoding="utf-8"))
            if f.name == "slugs.json":
                for a, b in zip(src, dst) if isinstance(dst, list) else dst.items():
                    b = re.sub(r"[^a-z0-9-]", "", str(b).lower().replace(" ", "-"))
                    if b:
                        tm["__slugs__"][a] = b
                continue
            if len(src) != len(dst):
                print(lang, f.name, "длины не совпали", len(src), len(dst)); bad += len(src); continue
            for a, b in zip(src, dst):
                if not isinstance(b, str) or not b.strip() or ph(a) != ph(b) or "—" in b:
                    bad += 1; continue
                tm[a] = b.strip()
        (W / "tm").mkdir(parents=True, exist_ok=True)
        (W / "tm" / f"{lang}.json").write_text(json.dumps(tm, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        print(lang, "в памяти", len(tm) - 1, "адресов", len(tm["__slugs__"]), "отброшено", bad)


def rebuild(el, tags, tr):
    """Собрать содержимое блока из перевода с плейсхолдерами и исходных тегов."""
    def open_tag(t):
        attrs = "".join(f' {k}="{(" ".join(v) if isinstance(v, list) else v).replace(chr(34), "&quot;")}"' for k, v in t.attrs.items())
        return f"<{t.name}{attrs}>"

    def sub(m):
        n, close, selfc = int(m.group(2)), m.group(1), m.group(3)
        t = tags[n - 1]
        if selfc:
            return str(t)
        return f"</{t.name}>" if close else open_tag(t)
    html = re.sub(r"<(/?)(\d+)(/?)>", sub, tr)
    el.clear()
    el.append(BeautifulSoup(html, "html.parser"))


def apply():
    src_pages = pages()
    rels = [r for r, _ in src_pages]
    report = {}
    alt_all = {}  # rel -> {lang: url}
    tms = {l: load_tm(l) for l in LANGS}

    def lpath(lang, rel):
        sl = tms[lang].get("__slugs__", {})
        return f"/{lang}/" + "".join(sl.get(p, p) + "/" for p in rel.strip("/").split("/") if p)
    for rel in rels:
        alt_all[rel] = {l: lpath(l, rel) for l in LANGS}
    app_js = (SITE / "js" / "app.js").read_text(encoding="utf-8")
    data_txt = (SITE / "js" / "data.js").read_text(encoding="utf-8")
    ver = re.search(r"app\.js\?v=(\d+)", (SITE / "index.html").read_text(encoding="utf-8"))
    ver = ver.group(1) if ver else "1"

    def head_links(soup, rel, self_url):
        for l in soup.find_all("link", rel="alternate"):
            if l.get("hreflang"):
                l.decompose()
        canon = soup.find("link", rel="canonical")
        items = [("es", SITE_URL + rel)] + [(LANGS[l][1], SITE_URL + alt_all[rel][l]) for l in LANGS] + [("x-default", SITE_URL + rel)]
        for code, url in reversed(items):
            t = soup.new_tag("link", rel="alternate", hreflang=code, href=url)
            (canon or soup.head.contents[-1]).insert_after(t)

    def switcher(soup, rel, cur):
        for old in soup.select(".lang-sw"):
            old.decompose()
        box = soup.select_one(".legal-links")
        if not box:
            return
        sw = soup.new_tag("span", attrs={"class": "lang-sw", "style": "display:inline-flex;flex-wrap:wrap;gap:4px 14px;margin-right:18px"})
        for code, name, url in [("es", ES_NAME, rel)] + [(l, LANGS[l][0], alt_all[rel][l]) for l in LANGS]:
            a = soup.new_tag("a", href=url, hreflang=code, lang=code)
            a.string = name
            if code == cur:
                a["aria-current"] = "true"; a["style"] = "font-weight:700"
            sw.append(a)
        box.insert(0, sw)

    for lang, (lname, hl, ogloc) in LANGS.items():
        tm = tms[lang]
        if len(tm) < 50:
            print(lang, "нет переводов, пропуск"); continue
        miss = set()
        out_root = SITE / lang
        shutil.rmtree(out_root, ignore_errors=True)

        def T(s):
            k = s.strip()
            if k in tm:
                return tm[k]
            if not want(re.sub(r"<[^>]+>", "", k)):
                return None
            miss.add(k)
            return None
        # js и данные своего языка
        js = app_js
        for a, b, core in sorted(tl_parts(js), reverse=True):  # с конца, чтобы позиции не съезжали
            if core in tm:
                js = js[:a] + tm[core].replace("\\", "\\\\").replace("`", "'").replace("${", "$ {") + js[b:]
        for k in sorted((k for k in js_strings(app_js) if k in tm), key=len, reverse=True):
            v = tm[k].replace("\\", "\\\\")
            js = js.replace("'" + k + "'", "'" + v.replace("'", "\\'") + "'").replace('"' + k + '"', '"' + v.replace('"', '\\"') + '"')
        data = json.loads(data_txt.split("=", 1)[1].rstrip(";\n"))

        def walk(o):
            if isinstance(o, dict):
                return {k: (alt_all[v][lang] if k == "url" and v in alt_all else walk(v) if k not in ("url", "front", "side", "wa", "email", "endpoint", "id", "model") else v) for k, v in o.items()}
            if isinstance(o, list):
                return [walk(v) for v in o]
            if isinstance(o, str) and o in tm:
                return tm[o]
            return o
        (out_root / "js").mkdir(parents=True, exist_ok=True)
        (out_root / "js" / "app.js").write_text(js, encoding="utf-8")
        (out_root / "js" / "data.js").write_text("window.LMX=" + json.dumps(walk(data), ensure_ascii=False) + ";\n", encoding="utf-8")
        for rel, f in src_pages:
            soup = BeautifulSoup(f.read_text(encoding="utf-8"), "html.parser")
            self_rel = alt_all[rel][lang]
            soup.html["lang"] = hl.split("-")[0]
            if soup.title and soup.title.string:
                t = T(soup.title.string)
                if t: soup.title.string = t
            for k, v in META:
                for m in soup.find_all("meta", attrs={k: v}):
                    t = T(m.get("content", ""))
                    if t: m["content"] = t
            for node, kind in blocks(soup):
                if kind == "mixed":
                    s, tags = seg_of(node)
                    pre, core, post = trim(s)
                    t = T(core)
                    if t: rebuild(node, tags, pre + t + post)
                else:
                    raw = str(node); t = T(raw)
                    if t: node.replace_with(NavigableString(raw.replace(raw.strip(), t)))
            for el in soup.find_all(True):
                for a in t_attrs(el):
                    t = T(el[a])
                    if t: el[a] = t
                if lang == "en" and el.name == "a" and el.get("href", "").endswith("LamaLux-catalogo-ES.pdf"):
                    el["href"] = el["href"].replace("-ES.pdf", "-EN.pdf")
                if el.name == "a" and el.has_attr("href"):
                    h = el["href"]
                    base, _, frag = h.partition("#")
                    if base in alt_all:
                        el["href"] = alt_all[base][lang] + (("#" + frag) if frag else "")
                if el.name == "script" and el.has_attr("src") and re.match(r"/js/(app|data)\.js", el["src"]):
                    el["src"] = f"/{lang}" + el["src"]
            for sc in soup.find_all("script", type="application/ld+json"):
                try:
                    d = json.loads(sc.string)
                except Exception:
                    continue

                def ld(o):
                    if isinstance(o, dict):
                        return {k: ((SITE_URL + alt_all[v[len(SITE_URL):]][lang]) if isinstance(v, str) and v.startswith(SITE_URL) and v[len(SITE_URL):] in alt_all and k in ("item", "url", "mainEntityOfPage")
                                    else hl if k == "inLanguage" else ld(v)) for k, v in o.items()}
                    if isinstance(o, list):
                        return [ld(v) for v in o]
                    if isinstance(o, str) and o.strip() in tm:
                        return tm[o.strip()]
                    return o
                sc.string = json.dumps(ld(d), ensure_ascii=False)
            canon = soup.find("link", rel="canonical")
            if canon: canon["href"] = SITE_URL + self_rel
            for m in soup.find_all("meta", attrs={"property": "og:url"}): m["content"] = SITE_URL + self_rel
            for m in soup.find_all("meta", attrs={"property": "og:locale"}): m["content"] = ogloc
            head_links(soup, rel, self_rel)
            switcher(soup, rel, lang)
            dst = SITE / self_rel.strip("/") / "index.html"
            dst.parent.mkdir(parents=True, exist_ok=True)
            html = str(soup)
            assert "—" not in re.sub(r"<script.*?</script>", "", html, flags=re.S) or "—" in f.read_text(encoding="utf-8"), (lang, rel, "длинное тире")
            dst.write_text(html, encoding="utf-8")
        report[lang] = sorted(miss)
        print(lang, "страниц", len(src_pages), "без перевода строк", len(miss))
    # испанские страницы: hreflang и переключатель
    done = [l for l in LANGS if (SITE / l).exists()]
    for rel, f in src_pages:
        soup = BeautifulSoup(f.read_text(encoding="utf-8"), "html.parser")
        head_links(soup, rel, rel); switcher(soup, rel, "es")
        f.write_text(str(soup), encoding="utf-8")
    # sitemap
    sm = SITE / "sitemap.xml"
    x = sm.read_text(encoding="utf-8")
    x = re.sub(r"\s*<url><loc>" + re.escape(SITE_URL) + r"/(?:" + "|".join(LANGS) + r")/.*?</url>", "", x, flags=re.S)
    add = "".join(f"\n<url><loc>{SITE_URL}{alt_all[rel][l]}</loc><priority>0.5</priority></url>" for l in done for rel in rels)
    sm.write_text(x.replace("</urlset>", add + "\n</urlset>"), encoding="utf-8")
    (W / "missing.json").write_text(json.dumps(report, ensure_ascii=False, indent=0), encoding="utf-8")
    print("языки:", done, "sitemap +", len(done) * len(rels))


if __name__ == "__main__":
    {"extract": extract, "chunks": chunks, "merge": merge, "apply": apply}[sys.argv[1]]()
