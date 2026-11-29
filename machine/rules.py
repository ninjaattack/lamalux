"""Правила машины: язык, канал, предложение, расстояние, шаги касаний. Без сети и без базы."""
import math
import re

# Валенсия: отсюда идут волны (свой склад и бригада LamaLux)
HOME = (39.4699, -0.3763)

# Язык первого сообщения. Баскский не ставим по умолчанию: в Стране Басков на нём говорит меньшинство,
# письмо незнакомцу на языке, которого он не знает, хуже испанского. Страница доступна на всех языках.
LANG_BY_PROVINCE = {
    "Barcelona": "ca", "Girona": "ca", "Lleida": "ca", "Tarragona": "ca", "Baleares": "ca",
    "A Coruña": "gl", "Lugo": "gl", "Ourense": "gl", "Pontevedra": "gl",
}
PAGE_LANGS = ("es", "en", "ca", "eu", "gl")

# предложение -> адрес страницы сайта (испанский); переводы адресов берутся из памяти переводов сайта
OFFER_PAGE = {
    "averia": "/servicio-tecnico/",
    "mas": "/mas-maquinas-en-el-mismo-local/",
    "renovar": "/renovar-maquinas-de-lavanderia/",
    "colada": "/renovar-maquinas-de-lavanderia/",
    "red": "/financiacion/",
    "multi": "/servicio-tecnico/",
}
OFFER_RU = {
    "averia": "Машина стоит: замена со склада",
    "mas": "Больше машин на той же стене",
    "renovar": "Обновить парк",
    "colada": "Замена с тем же видом зала",
    "red": "Сравнить с машинами сети",
    "multi": "Пакет на несколько точек",
}
TARGET_SEGS = (1, 2, 3, 4, 5, 6)


def clean_province(p):
    return (p or "").replace("≈", "").strip()


def lang_for(province):
    return LANG_BY_PROVINCE.get(clean_province(province), "es")


def seg_num(segment):
    m = re.match(r"\s*(\d)", segment or "")
    return int(m.group(1)) if m else 0


def offer_for(seg, points=1, has_signal=False):
    """Какое предложение слать. Сигнал о поломке важнее группы."""
    if has_signal:
        return "averia"
    if seg == 1:
        return "colada"
    if seg == 2:
        return "red"
    if seg == 3 or (points or 1) >= 2:
        return "multi"
    if seg in (4, 5):
        return "mas"
    return "renovar"


def first(s):
    return (s or "").split()[0] if (s or "").split() else ""


def channel_for(mobile, email, landline):
    if first(mobile):
        return "wa"
    if first(email):
        return "email"
    if first(landline):
        return "call"
    return "none"


def owner_key(mobile, email, landline, lid):
    """Один владелец = один первый контакт. Двум точкам с одним номером пишем один раз."""
    return first(mobile) or first(email).lower() or first(landline) or ("id:" + lid)


def dist_km(lat, lon, home=HOME):
    try:
        la1, lo1, la2, lo2 = map(math.radians, (home[0], home[1], float(lat), float(lon)))
    except (TypeError, ValueError):
        return 9999.0
    a = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return round(6371 * 2 * math.asin(math.sqrt(a)), 1)


def city_from(address, postcode):
    """«Ctra. X, 34, 15110 Ponteceso, A Coruña, España» -> «Ponteceso»."""
    a = address or ""
    if postcode:
        m = re.search(re.escape(postcode) + r"\s+([^,]+)", a)
        if m:
            return m.group(1).strip()
    parts = [p.strip() for p in a.split(",") if p.strip()]
    return parts[-3] if len(parts) >= 3 else (parts[0] if parts else "")


# Касания: шаг -> через сколько дней следующий и что это
PAUSE_DAYS = 75        # «вернуться с новым поводом раз в 2-3 месяца»
FOLLOWUP_DAYS = 3      # напоминание по другому каналу
CALL_DAYS = 4          # звонок тем, кто открывал страницу


def after_wait(step, opened, has_second_channel):
    """Что делать, когда вышел срок после шага step: напомнить, позвонить или взять паузу."""
    if step == 1 and has_second_channel:
        return "followup"
    return "call" if opened else "pause"


OFFICE_FROM = 6        # один номер на 6+ точек: это офис сети, в общую очередь не ставим

WARM = {"opened": 3, "read": 2, "wa_click": 3, "reply": 5, "signal": 2}
READ_SECONDS = 30   # дольше этого на странице: «читал»
