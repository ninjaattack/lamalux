"""Почты, Instagram и WhatsApp с сайтов прачечных: главная + до 2 страниц «контакты».

Только чтение публичных страниц, вежливо: таймаут 12 с, не больше 3 страниц на сайт, 8 сайтов параллельно.
Результат кэшируется в data/sites.json — повторный прогон не ходит на те же сайты.
"""
from __future__ import annotations

import html
import json
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,24}")
BAD_EMAIL = re.compile(r"(?i)\.(png|jpe?g|gif|svg|webp|css|js)$|example\.|sentry|wixpress|@2x|domain\.|"
                       r"tu-?email|your-?email|correo@|email@email|nombre@|"
                       # конструкторы сайтов и хостинги — их поддержка, не владелец (27.11: soporte@webador.es ×5)
                       r"@(?:[a-z0-9-]+\.)?(?:webador|wix|jimdo|webnode|godaddy|squarespace|strikingly|hostinger|"
                       r"ionos|1and1|wordpress|site123|weebly|dinahosting|raiolanetworks|cdmon)\.")
CONTACT_HINT = re.compile(r"(?i)contact|contacto|contacta|aviso-legal|legal|sobre|about|donde|ubicaci")
INSTA = re.compile(r"https?://(?:www\.)?instagram\.com/([A-Za-z0-9_.]{2,30})/?")
WA = re.compile(r"(?:wa\.me/|api\.whatsapp\.com/send\?phone=)\+?(\d{9,15})")
SOCIAL_HOSTS = ("facebook.com", "instagram.com", "google.com", "goo.gl", "linktr.ee", "tiktok.com")
MAX_BYTES = 600_000


def _get(url: str, timeout: int = 12) -> tuple[str, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "es-ES,es;q=0.9"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        if "html" not in (r.headers.get("Content-Type") or "html"):
            return r.geturl(), ""
        raw = r.read(MAX_BYTES)
        cs = r.headers.get_content_charset() or "utf-8"
        return r.geturl(), raw.decode(cs, errors="replace")


def extract(page: str, base_url: str) -> dict:
    """{emails, instagram, whatsapp, contact_links} из HTML страницы."""
    text = html.unescape(urllib.parse.unquote(page))
    emails = []
    for m in EMAIL.findall(text):
        e = m.lower().strip(".")
        if not BAD_EMAIL.search(e) and e not in emails:
            emails.append(e)
    insta = [u for u in INSTA.findall(text) if u.lower() not in ("p", "explore", "accounts", "reel", "stories")]
    links = []
    host = urllib.parse.urlparse(base_url).netloc
    for href in re.findall(r"""href=["']([^"'#]+)""", page):
        u = urllib.parse.urljoin(base_url, href)
        if urllib.parse.urlparse(u).netloc == host and CONTACT_HINT.search(u) and u not in links:
            links.append(u)
    return {"emails": emails, "instagram": insta[:1], "whatsapp": WA.findall(text)[:1], "contact_links": links[:2]}


def pick_email(emails: list[str], site: str) -> str:
    """Предпочитаем адрес на домене сайта, потом info@/contacto@, потом первый."""
    dom = urllib.parse.urlparse(site if "//" in site else "http://" + site).netloc.lower().removeprefix("www.")
    if not emails:
        return ""
    own = [e for e in emails if dom and e.endswith("@" + dom)]
    pool = own or emails
    for pref in ("info@", "contacto@", "hola@", "lavanderia"):
        for e in pool:
            if e.startswith(pref) or pref in e:
                return e
    return pool[0]


def scan(site: str) -> dict:
    out = {"site": site, "emails": [], "instagram": "", "whatsapp": "", "error": ""}
    url = site if site.startswith("http") else "http://" + site
    if any(h in urllib.parse.urlparse(url).netloc for h in SOCIAL_HOSTS):
        m = INSTA.match(url)
        out["instagram"] = f"https://www.instagram.com/{m.group(1)}/" if m else ""
        out["error"] = "соцсеть вместо сайта"
        return out
    try:
        final, page = _get(url)
        found = extract(page, final)
        for link in found["contact_links"]:
            try:
                sub = extract(_get(link)[1], link)
                for k in ("emails", "instagram", "whatsapp"):
                    found[k] += [x for x in sub[k] if x not in found[k]]
            except Exception:       # noqa: BLE001 — подстраница не открылась, главной хватит
                pass
        out["emails"] = found["emails"][:5]
        out["instagram"] = f"https://www.instagram.com/{found['instagram'][0]}/" if found["instagram"] else ""
        out["whatsapp"] = found["whatsapp"][0] if found["whatsapp"] else ""
    except Exception as ex:          # noqa: BLE001 — сайт мёртв/закрыт: так и пишем
        out["error"] = f"{type(ex).__name__}: {str(ex)[:120]}"
    return out


def enrich(rows: list[dict], cache_path: Path, workers: int = 8, log=print) -> dict:
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
    todo = sorted({r["website"] for r in rows if r["website"] and r["website"] not in cache})
    log(f"сайтов к обходу: {len(todo)} (в кэше {len(cache)})")
    with ThreadPoolExecutor(workers) as ex:
        for i, res in enumerate(ex.map(scan, todo), 1):
            cache[res["site"]] = res
            if i % 50 == 0:
                log(f"  {i}/{len(todo)}")
                cache_path.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    return cache


def clean_emails(rows: list[dict]) -> None:
    """Убирает почты конструкторов/заглушки и у строк из источников (Overture тоже их приносит)."""
    for r in rows:
        if r["email"] and BAD_EMAIL.search(r["email"]):
            r["email"] = ""


def apply(rows: list[dict], cache: dict) -> None:
    for r in rows:
        c = cache.get(r["website"])
        if not c:
            continue
        if not r["email"]:
            r["email"] = pick_email([e for e in c["emails"] if not BAD_EMAIL.search(e)], r["website"])
        if not r["instagram"] and c["instagram"]:
            r["instagram"] = c["instagram"]
