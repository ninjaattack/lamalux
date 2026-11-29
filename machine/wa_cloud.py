"""Автоотправка в WhatsApp через официальный API Meta (WhatsApp Business Platform, Cloud API).
Другого способа слать без человека машина не знает и знать не должна: обходные программы и есть то, за что банят.

Что нужно от LamaLux: номер, подключённый к платформе, ключи WA_TOKEN и WA_PHONE_ID в окружении (в git и логи не идут)
и шаблоны, одобренные Meta. Список шаблонов на подачу: python3 -m machine.wa_cloud templates

Правило Meta: первое сообщение можно слать тому, кто дал согласие. Поэтому автоотправка незнакомым выключена
настройкой wa_cold: включает её владелец номера, риск номера на нём. Цена для Испании на 29.11.2026: 0,0585 € за сообщение
(work/research/mashina-2026-11/whatsapp.md). На живом номере не проверено: ключей нет."""
import json
import os
import re
import sys
import urllib.error
import urllib.request

from . import flow, rules, texts

GRAPH = "https://graph.facebook.com/" + os.environ.get("WA_API_VERSION", "v21.0")
LANG_CODE = {"es": "es_ES", "ca": "ca", "gl": "gl"}
BUTTON = {"es": "Ver el resumen", "ca": "Veure el resum", "gl": "Ver o resumo"}


def ready():
    return bool(os.environ.get("WA_TOKEN") and os.environ.get("WA_PHONE_ID"))


def template_name(offer, step):
    return "lamalux_again" if step >= 2 else f"lamalux_{offer}"


def template_body(lang, offer, step=1):
    """Текст шаблона с местами {{1}} (имя менеджера) и {{2}} (название прачечной), без ссылки: ссылка уходит кнопкой."""
    raw = texts.WA[lang]["again"] if step >= 2 else texts.WA[lang]["q"][offer]
    raw = re.sub(r"\s*\{link\}\s*", " ", raw)
    order, out = [], raw
    for key in ("f", "name"):
        if "{" + key + "}" in out:
            order.append(key)
            out = out.replace("{" + key + "}", "{{%d}}" % len(order))
    return out.strip(), order


def payload(con, m, l):
    """Тело запроса: шаблон, параметры текста и кнопка со ссылкой на личную страницу."""
    lang = m["lang"] if m["lang"] in LANG_CODE else "es"
    _, order = template_body(lang, m["offer"], m["step"])
    vals = {"f": flow.cfg(con, "firmante"), "name": texts.nice_name(l["name"], lang)}
    num = re.sub(r"\D", "", rules.first(l["mobile"]))
    comps = [{"type": "body", "parameters": [{"type": "text", "text": vals[k]} for k in order]},
             {"type": "button", "sub_type": "url", "index": "0", "parameters": [{"type": "text", "text": l["code"]}]}]
    img = flow.cfg(con, "wa_image")
    if img:
        comps.insert(0, {"type": "header", "parameters": [{"type": "image", "image": {"link": img}}]})
    return {"messaging_product": "whatsapp", "to": ("34" + num) if len(num) == 9 else num, "type": "template",
            "template": {"name": template_name(m["offer"], m["step"]), "language": {"code": LANG_CODE[lang]}, "components": comps}}


def send(con, mid, day, opener=urllib.request.urlopen):
    """Отправить одно сообщение WhatsApp через API. Возвращает (итог, пояснение): sent или no."""
    m = con.execute("SELECT * FROM messages WHERE id=? AND channel='wa' AND status='ready'", (mid,)).fetchone()
    if not m:
        return "no", "нет такого сообщения в очереди"
    l = con.execute("SELECT * FROM laundries WHERE id=?", (m["laundry_id"],)).fetchone()
    if flow.stopped(con, l):
        return "no", "номер в стоп-листе"
    ok, why = flow.guard.can_send(con, "wa", day)
    if not ok:
        return "no", why
    if not (ready() or opener is not urllib.request.urlopen):
        return "no", "WhatsApp API не подключён"
    req = urllib.request.Request(f"{GRAPH}/{os.environ.get('WA_PHONE_ID', 'test')}/messages", data=json.dumps(payload(con, m, l)).encode(),
                                 method="POST", headers={"Authorization": "Bearer " + os.environ.get("WA_TOKEN", ""), "Content-Type": "application/json"})
    try:
        with opener(req, timeout=30) as r:
            json.load(r)
    except urllib.error.HTTPError as e:
        try:
            err = json.load(e).get("error", {})
        except ValueError:
            err = {}
        code = err.get("code")
        if code in (131026, 131030):       # номер без WhatsApp или недоступен: больше не пробуем
            flow.mark(con, l["id"], "bounce", day, note=f"WhatsApp не доставил, код {code}")
            return "no", "номер не принимает сообщения, занесён в стоп-лист"
        return "no", f"WhatsApp отказал: код {code or e.code}"
    except OSError as e:
        return "no", f"нет связи с WhatsApp: {e.__class__.__name__}"
    flow.mark_sent(con, mid, day)
    return "sent", ""


def templates():
    """Шаблоны, которые надо подать на одобрение в Meta (категория Marketing)."""
    rows = []
    for lang in ("es", "ca", "gl"):
        for offer in list(texts.WA[lang]["q"]) + ["again"]:
            step = 2 if offer == "again" else 1
            body, order = template_body(lang, offer if step == 1 else "mas", step)
            rows.append({"name": template_name(offer, step), "language": LANG_CODE[lang], "body": body,
                         "vars": ["имя менеджера" if k == "f" else "название прачечной" for k in order],
                         "button": BUTTON[lang], "url": "https://lamalux.online/p/{{1}}"})
    return rows


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "templates":
    for t in templates():
        print(f"{t['name']} · {t['language']}\n  {t['body']}\n  места: {', '.join(t['vars'])}\n  кнопка: {t['button']} → {t['url']}\n")
