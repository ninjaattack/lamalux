"""Проверка собранного сайта: внутренние ссылки, картинки, title/description, h1, JSON-LD, длинные тире.

  python3 -I tools/check_site.py
"""
import json
import re
import sys
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

SITE = Path(__file__).resolve().parent.parent / "site"


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.title, self.desc, self.h1, self.ld, self._t, self._ld, self.canon, self.robots = [], "", None, 0, [], False, False, None, ""
        self.text = []
        self._skip = 0

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ("script", "style"):
            self._skip += 1
            if a.get("type") == "application/ld+json":
                self._ld = True
        if tag == "title":
            self._t = True
        if tag == "h1":
            self.h1 += 1
        if tag == "meta" and a.get("name") == "description":
            self.desc = a.get("content", "")
        if tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canon = a.get("href")
        for k in ("href", "src", "poster", "data-src", "data-src-sm"):
            if a.get(k):
                self.refs.append(a[k])
        if a.get("srcset"):
            self.refs += [x.strip().split(" ")[0] for x in a["srcset"].split(",") if x.strip()]

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._skip -= 1
            self._ld = False
        if tag == "title":
            self._t = False

    def handle_data(self, d):
        if self._t:
            self.title += d
        if self._ld:
            self.ld.append(d)
        elif not self._skip:
            self.text.append(d)


def exists(ref, page):
    u = urlparse(ref)
    if u.scheme or ref.startswith(("mailto:", "tel:", "#", "data:", "//", "javascript:")):
        return True
    path = unquote(u.path)
    if not path:
        return True
    if not path.startswith("/"):
        path = "/" + str((page.parent.relative_to(SITE) / path)).lstrip("./")
    t = SITE / path.lstrip("/")
    return t.is_file() or (t / "index.html").is_file()


def main():
    pages = sorted(SITE.rglob("*.html"))
    broken, titles, problems = defaultdict(set), Counter(), []
    for f in pages:
        p = P(); p.feed(f.read_text(encoding="utf-8"))
        rel = "/" + str(f.relative_to(SITE)).replace("index.html", "")
        for r in p.refs:
            if not exists(r, f):
                broken[r].add(rel)
        noindex = "noindex" in p.robots
        if not noindex:
            titles[p.title.strip()] += 1
            if not p.desc:
                problems.append(f"{rel}: нет description")
            if p.h1 != 1:
                problems.append(f"{rel}: h1 = {p.h1}")
        for blob in p.ld:
            try:
                json.loads(blob)
            except Exception as e:
                problems.append(f"{rel}: JSON-LD не парсится ({e})")
        txt = " ".join(p.text)
        if "—" in txt:
            problems.append(f"{rel}: длинное тире")
        if "{{" in txt:
            problems.append(f"{rel}: незаменённый шаблон")
    dup = {t: n for t, n in titles.items() if n > 1}
    print(f"страниц: {len(pages)}; битых ссылок: {len(broken)}; дублей title: {len(dup)}; прочих проблем: {len(problems)}")
    for r, ps in sorted(broken.items())[:40]:
        print("  битая:", r, "←", ", ".join(sorted(ps)[:3]), f"(+{len(ps) - 3})" if len(ps) > 3 else "")
    for t, n in list(dup.items())[:20]:
        print("  дубль title:", n, t)
    for x in problems[:40]:
        print("  ", x)
    return 1 if broken or dup or problems else 0


if __name__ == "__main__":
    sys.exit(main())
