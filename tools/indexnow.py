"""Отправка адресов сайта в IndexNow (Bing, Yandex, Seznam, Naver): поисковики узнают о страницах сразу, без ожидания обхода.
  python3 -I tools/indexnow.py            # все адреса из site/sitemap.xml
  python3 -I tools/indexnow.py /maquinas/ /guias/   # только эти пути
Ключ в CONFIG["INDEXNOW_KEY"], файл с ключом лежит в корне сайта. Запускать после выкладки, когда сайт уже отвечает по https.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "src" / "build_site.py").read_text(encoding="utf-8")
SITE = re.search(r'"SITE_URL":\s*"([^"]+)"', src).group(1)
KEY = re.search(r'"INDEXNOW_KEY":\s*"([0-9a-f]+)"', src).group(1)
HOST = urlparse(SITE).netloc

if len(sys.argv) > 1:
    urls = [SITE + p if p.startswith("/") else p for p in sys.argv[1:]]
else:
    urls = re.findall(r"<loc>([^<]+)</loc>", (ROOT / "site" / "sitemap.xml").read_text(encoding="utf-8"))

# ключ должен открываться на живом сайте, иначе IndexNow отклонит отправку
with urllib.request.urlopen(f"{SITE}/{KEY}.txt", timeout=15) as r:
    assert r.read().decode().strip() == KEY, "файл ключа на сайте не совпадает"

body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow: {r.status}, отправлено адресов: {len(urls)}")
except urllib.error.HTTPError as e:
    print(f"IndexNow: ошибка {e.code} {e.read().decode()[:300]}")
    sys.exit(1)
