"""Google Places API (New), Text Search — официальный API, не парсинг страниц Google Maps.

Покрытие Испании «деревом квадратов»: Text Search отдаёт не больше 60 мест (3 страницы по 20), поэтому
прямоугольник, где выдача упёрлась в 60, делим на 4 и ищем в каждом. Пустые/редкие места — 1 запрос.

Деньги: каждая страница — платный запрос (Text Search Enterprise ≈ 35 $ за 1000 сверх 1000 бесплатных
в месяц, телефон — ещё доплата Contact Data; сверить с developers.google.com/maps/billing-and-pricing/pricing).
Защита: лимит запросов (max_requests) и кэш ответов на диске — повторный прогон не платит второй раз.
Ключ — только из переменной GOOGLE_MAPS_KEY или файла .env проекта (в git не идёт), в логи не пишем.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Callable

from .common import norm_phone, row
from .segments import classify

URL = "https://places.googleapis.com/v1/places:searchText"
FIELD_MASK = ",".join([
    "places.id", "places.displayName", "places.formattedAddress", "places.addressComponents",
    "places.location", "places.nationalPhoneNumber", "places.internationalPhoneNumber", "places.websiteUri",
    "places.rating", "places.userRatingCount", "places.businessStatus", "places.googleMapsUri",
    "places.primaryType", "nextPageToken",
])
QUERY = "lavandería autoservicio"
PAGE_MAX, RESULT_CAP = 20, 60

# (юг, запад, север, восток). Материк + Балеары одной сеткой 4×4, Канары отдельно, Сеута, Мелилья.
SPAIN = [(35.9, -9.4, 43.9, 4.4)]
CANARIAS = [(27.6, -18.2, 29.5, -13.3)]
CEUTA_MELILLA = [(35.86, -5.39, 35.92, -5.27), (35.26, -2.97, 35.32, -2.92)]


def grid(rect, n: int):
    s, w, nn, e = rect
    dy, dx = (nn - s) / n, (e - w) / n
    return [(s + i * dy, w + j * dx, s + (i + 1) * dy, w + (j + 1) * dx) for i in range(n) for j in range(n)]


def start_rects(region: str = "all"):
    rects = []
    if region in ("all", "mainland"):
        rects += grid(SPAIN[0], 4)
    if region in ("all", "canarias"):
        rects += CANARIAS
    if region in ("all", "mainland"):
        rects += CEUTA_MELILLA
    return rects


def load_key(project_dir: Path) -> str:
    k = os.environ.get("GOOGLE_MAPS_KEY", "").strip()
    env = project_dir / ".env"
    if not k and env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("GOOGLE_MAPS_KEY="):
                k = line.split("=", 1)[1].strip().strip('"')
    return k


class Budget(Exception):
    pass


class Searcher:
    """Кэш + лимит вокруг transport(body) -> dict. transport по умолчанию — HTTP в Google; в тестах подменяется."""

    def __init__(self, key: str = "", cache_dir: Path | None = None, max_requests: int = 300,
                 transport: Callable[[dict], dict] | None = None, min_side: float = 0.01, log=print):
        self.key, self.cache_dir, self.max_requests = key, cache_dir, max_requests
        self.paid = 0          # реальные запросы в Google (без кэша)
        self.calls = 0         # все страницы, включая кэш
        self.min_side, self.log = min_side, log
        self._transport = transport or self._post

    def _post(self, body: dict) -> dict:
        req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST", headers={
            "Content-Type": "application/json", "X-Goog-Api-Key": self.key, "X-Goog-FieldMask": FIELD_MASK})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
        time.sleep(0.2)
        return data

    def _cache_path(self, body: dict) -> Path | None:
        h = hashlib.sha1(json.dumps(body, sort_keys=True).encode()).hexdigest()[:20]
        return self.cache_dir / f"{h}.json" if self.cache_dir else None

    def _fetch(self, body: dict) -> dict:
        cp = self._cache_path(body)
        if cp and cp.exists():
            return json.loads(cp.read_text(encoding="utf-8"))
        if self.paid >= self.max_requests:
            raise Budget(f"лимит {self.max_requests} платных запросов исчерпан")
        self.paid += 1
        data = self._transport(body)
        if cp:
            cp.parent.mkdir(parents=True, exist_ok=True)
            cp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return data

    def search_rect(self, rect) -> list[dict]:
        """До 60 мест в прямоугольнике (все страницы)."""
        s, w, n, e = rect
        body = {"textQuery": QUERY, "languageCode": "es", "regionCode": "ES", "pageSize": PAGE_MAX,
                "includedType": "laundry", "strictTypeFiltering": True,
                "locationRestriction": {"rectangle": {"low": {"latitude": s, "longitude": w},
                                                      "high": {"latitude": n, "longitude": e}}}}
        for attempt in (1, 2):
            places, token, bodies = [], None, []
            try:
                while True:
                    b = dict(body, pageToken=token) if token else body
                    bodies.append(b)
                    self.calls += 1
                    d = self._fetch(b)
                    places += d.get("places", [])
                    token = d.get("nextPageToken")
                    if not token or len(places) >= RESULT_CAP:
                        return places
            except urllib.error.HTTPError as ex:
                # просроченный nextPageToken из кэша (лимит кончился между страницами) → HTTP 400.
                # Сбрасываем кэш страниц этого прямоугольника и пробуем ещё раз с первой (ревью 27.11)
                if not token or attempt == 2:
                    raise
                self.log(f"  страница {len(bodies)} не открылась ({ex.code}), прямоугольник заново")
                for cb in bodies[:-1]:
                    cp = self._cache_path(cb)
                    if cp and cp.exists():
                        cp.unlink()
        return []

    def cover(self, rects) -> dict[str, dict]:
        """Обход дерева квадратов. Возвращает {place_id: place}. При исчерпании лимита — что успели."""
        found: dict[str, dict] = {}
        stack = list(rects)
        try:
            while stack:
                r = stack.pop()
                got = self.search_rect(r)
                for p in got:
                    found[p["id"]] = p
                side = min(r[2] - r[0], r[3] - r[1])
                if len(got) >= RESULT_CAP and side / 2 >= self.min_side:
                    stack += grid(r, 2)
        except (Budget, urllib.error.URLError, TimeoutError) as ex:     # HTTPError — подкласс URLError
            # что нашли — возвращаем (вызывающий сохранит), повторный запуск продолжит с кэша
            self.log(f"! остановка: {ex}; осталось необойдённых прямоугольников: {len(stack) + 1}. "
                     "Повторный запуск продолжит с кэша.")
        return found


def _component(p: dict, kind: str) -> str:
    for c in p.get("addressComponents", []):
        if kind in c.get("types", []):
            return c.get("longText", "")
    return ""


def in_spain(p: dict) -> bool:
    """Прямоугольник Испании захватывает Лиссабон, Порту, Тулузу — их не берём (ревью 27.11)."""
    for c in p.get("addressComponents", []):
        if "country" in c.get("types", []):
            return c.get("shortText", "") == "ES"
    return True                      # страну Google не вернул — не выкидываем вслепую


def to_row(p: dict) -> dict:
    name = p.get("displayName", {}).get("text", "")
    chain, seg, kind = classify(name)
    if kind == "unknown":
        kind = "self"          # искали «lavandería autoservicio» с типом laundry
    loc = p.get("location", {})
    return row(
        key=f"g:{p['id']}", sources="google", name=name, chain=chain, segment=seg, kind=kind,
        city=_component(p, "locality"), postcode=_component(p, "postal_code"),
        address=p.get("formattedAddress", ""),
        phone=norm_phone(p.get("internationalPhoneNumber") or p.get("nationalPhoneNumber") or ""),
        website=p.get("websiteUri", ""), rating=p.get("rating", ""), reviews=p.get("userRatingCount", ""),
        status=p.get("businessStatus", ""), lat=loc.get("latitude"), lon=loc.get("longitude"),
        maps_url=p.get("googleMapsUri", ""), google_id=p["id"],
    )
