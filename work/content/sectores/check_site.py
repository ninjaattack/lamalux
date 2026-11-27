"""Проверка собранных страниц раздела: внутренние ссылки и файлы существуют, нет длинного тире,
один H1, title/description в пределах, JSON-LD парсится.

  python3 -I work/content/sectores/check_site.py
"""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "site"


def exists(url):
    p = unquote(urlparse(url).path)
    if not p.startswith("/"):
        return True
    f = SITE / p.lstrip("/")
    if p.endswith("/"):
        f = f / "index.html"
    return f.exists()


def main():
    pages = sorted((SITE / "sectores").rglob("index.html")) + sorted((SITE / "soluciones").rglob("index.html"))
    bad, notes = [], []
    for f in pages:
        s = f.read_text(encoding="utf-8")
        rel = "/" + str(f.parent.relative_to(SITE)) + "/"
        for u in set(re.findall(r'(?:href|src|data-src|poster)="(/[^"#?]*)', s)) | set(re.findall(r'srcset="([^"]+)"', s)):
            for part in u.split(","):
                url = part.strip().split(" ")[0]
                if url.startswith("/") and not exists(url):
                    bad.append(f"{rel}: no existe {url}")
        txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", s, flags=re.S)
        if "—" in re.sub(r"<[^>]+>", "", txt):
            bad.append(f"{rel}: raya larga")
        if "/soluciones/" in rel:
            continue
        h1 = re.findall(r"<h1\b", s)
        if len(h1) != 1:
            bad.append(f"{rel}: {len(h1)} h1")
        t = re.search(r"<title>(.*?)</title>", s).group(1)
        d = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
        if len(t) > 70 or len(d) > 160:
            notes.append(f"{rel}: title {len(t)}, desc {len(d)}")
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S):
            json.loads(m)
    titles = {}
    for f in pages:
        t = re.search(r"<title>(.*?)</title>", f.read_text(encoding="utf-8")).group(1)
        titles.setdefault(t, []).append(str(f.parent.relative_to(SITE)))
    dup = [f"{t}: {v}" for t, v in titles.items() if len(v) > 1 and "movida" not in t]
    print(f"{len(pages)} páginas")
    print("\n".join(bad + dup) or "enlaces, rayas, h1, JSON-LD: OK")
    if notes:
        print("avisos:\n" + "\n".join(notes))


if __name__ == "__main__":
    main()
