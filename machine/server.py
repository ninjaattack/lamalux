"""Сервер машины: админка менеджера, личные страницы прачечных и отметка «открыл».
Запуск: python3 -m machine.server [порт]. Слушает только этот компьютер (127.0.0.1): входа по паролю пока нет,
наружу выставлять нельзя. Сам никому ничего не отправляет."""
import datetime as dt
import json
import mimetypes
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from . import db, flow, guard, mailer, page, rules, sender, texts, wa_cloud

try:
    from zoneinfo import ZoneInfo
    MADRID = ZoneInfo("Europe/Madrid")
except Exception:      # нет базы часовых поясов: берём время компьютера
    MADRID = None

HERE = os.path.dirname(os.path.abspath(__file__))
ADMIN = os.path.join(HERE, "admin")
LOCK = threading.Lock()
CON = None
EV_RU = {"queued": "В очереди", "sent": "Отправлено", "opened": "Открыл страницу", "read": "Читал страницу",
         "wa_click": "Нажал WhatsApp на странице", "call_click": "Нажал «позвонить» на странице", "reply": "Ответил",
         "stop": "Просит не писать", "call_due": "Пора звонить", "call_ok": "Дозвонились", "call_no": "Не дозвонились",
         "won": "Продажа", "lost": "Отказ", "note": "Заметка", "bounce": "Письмо не дошло"}
ST_RU = {"check": "Проверить", "new": "Не писали", "covered": "Тот же владелец", "office": "Офис сети", "queued": "В очереди", "sent": "Отправлено",
         "opened": "Открыл", "replied": "Ответил", "talk": "Разговор", "call": "Звонить", "pause": "Пауза",
         "stop": "Не писать", "won": "Продажа", "lost": "Отказ"}
CH_RU = {"wa": "WhatsApp", "email": "Почта", "call": "Звонок", "none": "Нет контакта"}
LANG_RU = {"es": "испанский", "ca": "каталанский", "gl": "галисийский", "eu": "баскский", "en": "английский"}


def today():
    return dt.date.today().isoformat()


def channels(con):
    """Состояние каналов: сколько можно сегодня, сколько ушло, нет ли паузы."""
    day, now = today(), dt.datetime.now(MADRID) if MADRID else dt.datetime.now()
    out = {}
    for ch in ("wa", "email"):
        h = guard.health(con, ch)
        ok, why = guard.can_send(con, ch, day)
        ramp = guard.RAMP[ch]
        out[ch] = {"name": CH_RU[ch], "cap": guard.cap(con, ch, day), "sent": guard.sent_today(con, ch, day),
                   "ready": con.execute("SELECT COUNT(*) FROM messages WHERE day=? AND channel=? AND status='ready'", (day, ch)).fetchone()[0],
                   "week": min(guard.week_index(con, ch, day), len(ramp) - 1) + 1, "ramp": ramp, "health": h, "ok": ok, "why": why,
                   "manual_cap": db.setting(con, "cap_" + ch, ""),
                   "month_cap": guard.month_cap(con, ch), "month_sent": guard.sent_month(con, ch, day)}
    for ch in ("wa", "email"):
        st, txt = sender.state(con, ch)
        out[ch]["auto"] = {"on": sender.on(con, "auto_" + ch), "state": st, "text": txt,
                           "every": sender.interval_min(con, ch, day)}
    out["wa"]["cold"] = sender.on(con, "wa_cold")
    out["wa"]["api"] = wa_cloud.ready()
    out["wa"]["mode"] = "Через официальный API" if out["wa"]["auto"]["state"] == "on" else "Вручную: менеджер нажимает «отправить» сам"
    out["email"]["mode"] = "Ящик подключён" if mailer.smtp_ready() else "Ящик не подключён: письма складываются в папку"
    out["email"]["connected"] = mailer.smtp_ready()
    out["hours"] = guard.in_hours(now)
    out["now"] = now.strftime("%H:%M")
    out["stoplist"] = con.execute("SELECT COUNT(*) FROM stoplist").fetchone()[0]
    return out


def brief(l):
    return {"id": l["id"], "name": l["name"] or "Без названия", "city": l["city"], "province": l["province"],
            "channel": l["channel"], "channel_ru": CH_RU.get(l["channel"], ""), "status": l["status"],
            "status_ru": ST_RU.get(l["status"], l["status"]), "offer_ru": rules.OFFER_RU.get(l["offer"], ""),
            "score": l["score"], "points": l["points"]}


def last_fact(con, lid):
    """Одна строка «что случилось последним»: для списка тёплых."""
    e = con.execute("SELECT kind, ts, data FROM events WHERE laundry_id=? AND kind NOT IN ('queued','sent') ORDER BY ts DESC, id DESC LIMIT 1", (lid,)).fetchone()
    if not e:
        return "", ""
    txt = EV_RU.get(e["kind"], e["kind"])
    read = con.execute("SELECT MAX(CAST(json_extract(data,'$.sec') AS INTEGER)) m FROM events WHERE laundry_id=? AND kind='read'", (lid,)).fetchone()["m"]
    if e["kind"] in ("opened", "read") and read:
        txt = "Открыл страницу, читал " + (f"{read // 60} мин" if read >= 60 else f"{read} с")
    return txt, e["ts"]


def api_today(con):
    day = today()
    q = con.execute("""SELECT m.id mid, m.step, m.channel mch, m.lang, m.offer moffer, l.*,
                       EXISTS(SELECT 1 FROM signals s WHERE s.laundry_id=l.id) sig
                       FROM messages m JOIN laundries l ON l.id=m.laundry_id WHERE m.day=? AND m.status='ready' ORDER BY m.id""", (day,)).fetchall()
    queue = [dict(brief(l), mid=l["mid"], step=l["step"], channel=l["mch"], channel_ru=CH_RU[l["mch"]],
                  offer_ru=rules.OFFER_RU.get(l["moffer"], ""), sig=bool(l["sig"])) for l in q]
    warm = []
    hot = "status IN ('opened','replied','talk','call')"
    for l in con.execute(f"""SELECT l.*, (SELECT MAX(ts) FROM events e WHERE e.laundry_id=l.id AND e.kind NOT IN ('queued','sent')) last
                             FROM laundries l WHERE {hot} ORDER BY last DESC LIMIT 60"""):
        fact, ts = last_fact(con, l["id"])
        warm.append(dict(brief(l), fact=fact, ts=ts))
    # сверху те, кто ответил (до пяти), дальше остальные по свежести
    top = [w for w in warm if w["status"] in ("replied", "talk")][:5]
    warm = (top + [w for w in warm if w not in top])[:12]
    warm_total = con.execute(f"SELECT COUNT(*) FROM laundries WHERE {hot}").fetchone()[0]
    one = lambda s: con.execute(s).fetchone()[0]
    return {"day": day, "stats": flow.stats(con, day), "queue": queue, "warm": warm, "warm_total": warm_total, "channels": channels(con),
            "test": dict(TEST, mode=flow.test_on(con), can=flow.real_sends(con) == 0),
            "totals": {"points": one("SELECT COUNT(*) FROM laundries"),
                       "owners": one("SELECT COUNT(DISTINCT owner_key) FROM laundries WHERE channel IN ('wa','email') AND status!='office'"),
                       "left": one("SELECT COUNT(DISTINCT owner_key) FROM laundries WHERE channel IN ('wa','email') AND status='new'")},
            "settings": {k: flow.cfg(con, k) for k in flow.DEFAULTS}}


def api_laundry(con, lid):
    l = con.execute("SELECT * FROM laundries WHERE id=?", (lid,)).fetchone()
    if not l:
        return None
    m = con.execute("SELECT * FROM messages WHERE laundry_id=? ORDER BY (status='ready') DESC, id DESC LIMIT 1", (lid,)).fetchone()
    if m:
        msg = {"mid": m["id"], "status": m["status"], "channel": m["channel"], "channel_ru": CH_RU[m["channel"]],
               "lang_ru": LANG_RU.get(m["lang"], m["lang"]), "subject": m["subject"] if m["channel"] == "email" else "", "body": m["body"],
               "wa": texts.wa_link(flow.phone_to(con, l), m["body"]) if m["channel"] == "wa" else "", "draft": False, "step": m["step"],
               "variant_ru": texts.VARIANT_RU.get(m["variant"], ""), "words": texts.words(m["body"].split("\n\n")[0]),
               "preview": f"/api/email?mid={m['id']}" if m["channel"] == "email" else ""}
    else:   # ещё не в очереди: показываем, что ушло бы
        offer = rules.offer_for(l["seg"], l["points"], flow.has_signal(con, lid))
        v = flow.variant_for(con, lid)
        _, body = texts.message(l["lang"], offer, l["name"], flow.link_for(con, l), flow.cfg(con, "firmante"), 1, v)
        ch = l["channel"] if l["channel"] in ("wa", "email") else "wa"
        msg = {"mid": 0, "status": "draft", "channel": ch, "channel_ru": CH_RU[ch], "lang_ru": LANG_RU.get(l["lang"], l["lang"]),
               "subject": "", "body": body, "wa": "", "draft": True, "step": 1, "variant_ru": texts.VARIANT_RU.get(v, ""),
               "words": texts.words(body), "preview": ""}
    ev = [{"ru": EV_RU.get(e["kind"], e["kind"]), "kind": e["kind"], "ts": e["ts"],
           "note": (json.loads(e["data"]).get("note", "") if e["data"] else "")}
          for e in con.execute("SELECT * FROM events WHERE laundry_id=? AND kind!='read' ORDER BY ts DESC, id DESC LIMIT 30", (lid,))]
    sib = con.execute("SELECT COUNT(*) c FROM laundries WHERE owner_key=? AND id!=?", (l["owner_key"], lid)).fetchone()["c"]
    sig = [dict(r) for r in con.execute("SELECT kind, text, day FROM signals WHERE laundry_id=? ORDER BY day DESC", (lid,))]
    d = dict(brief(l), code=l["code"], address=l["address"], mobile=l["mobile"], landline=l["landline"], email=l["email"],
             website=l["website"], owner=l["owner"], rating=l["rating"], reviews=l["reviews"], brands=l["brands"], gmaps=l["gmaps"],
             segment=l["segment"][2:].strip(), dist_km=l["dist_km"], next_touch=l["next_touch"], siblings=sib,
             lang_ru=LANG_RU.get(l["lang"], l["lang"]), page=f"/p/{l['code']}?v=0", message=msg, events=ev, signals=sig)
    if l["status"] in ("replied", "talk", "opened", "call") and rules.first(l["mobile"]):      # готовый ответ со ссылкой
        rt = flow.reply_text(con, l)
        d["reply"] = {"body": rt, "wa": texts.wa_link(flow.phone_to(con, l), rt)}
    return d


def email_preview(con, mid, step=None):
    """Письмо так, как его увидит получатель (HTML-часть, фото подставлено с этого сервера)."""
    m = con.execute("SELECT * FROM messages WHERE id=? AND channel='email'", (mid,)).fetchone()
    if not m:
        return None
    l = con.execute("SELECT * FROM laundries WHERE id=?", (m["laundry_id"],)).fetchone()
    if step == 2 and m["step"] == 1:      # посмотреть, каким будет напоминание
        m = dict(m, step=2)
        m["subject"], body = texts.message(m["lang"], m["offer"], l["name"], flow.link_for(con, l), flow.cfg(con, "firmante"), 2)
        m["body"] = texts.email_body(m["lang"], body, flow.cfg(con, "firmante"), flow.cfg(con, "tel"))
    e = mailer.build(con, m, l)
    h = e.get_body(preferencelist=("html",)).get_content()
    import re
    h = re.sub(r"cid:[^\"]+", "/admin/columna.jpg", h)
    head = (f'<div style="font:14px/1.5 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#6b6862;padding:16px 16px 12px;border-bottom:1px solid #eee">'
            f'<div><b style="color:#151413;font-size:18px">{e["Subject"]}</b></div><div>{e["From"].replace("<", "&lt;")}</div><div>a {e["To"]}</div></div>')
    return h.replace('<body style="margin:0;padding:16px;background:#fff">', '<body style="margin:0;background:#fff">' + head + '<div style="padding:16px">').replace("</body>", "</div></body>")


def api_base(con, qs):
    where, args = ["1=1"], []
    g = lambda k: (qs.get(k) or [""])[0].strip()
    if g("q"):
        where.append("(name LIKE ? OR city LIKE ? OR owner LIKE ? OR mobile LIKE ?)")
        args += ["%" + g("q") + "%"] * 4
    for col in ("status", "channel", "province", "offer"):
        if g(col):
            where.append(f"{col}=?")
            args.append(g(col))
    w = " AND ".join(where)
    total = con.execute(f"SELECT COUNT(*) FROM laundries WHERE {w}", args).fetchone()[0]
    pg = max(0, int(g("page") or 0))
    rows = con.execute(f"SELECT * FROM laundries WHERE {w} ORDER BY score DESC, dist_km ASC LIMIT 50 OFFSET ?", args + [pg * 50]).fetchall()
    facets = {c: [dict(r) for r in con.execute(f"SELECT {c} k, COUNT(*) n FROM laundries GROUP BY {c} ORDER BY n DESC LIMIT 60")] for c in ("status", "channel", "offer")}
    for f in facets["status"]:
        f["ru"] = ST_RU.get(f["k"], f["k"])
    for f in facets["channel"]:
        f["ru"] = CH_RU.get(f["k"], f["k"])
    for f in facets["offer"]:
        f["ru"] = rules.OFFER_RU.get(f["k"], f["k"])
    return {"total": total, "page": pg, "rows": [brief(l) for l in rows], "facets": facets}


def api_summary(con):
    by = {c: flow.breakdown(con, c) for c in ("offer", "variant", "lang", "province", "channel")}
    for r in by["variant"]:
        r["ru"] = texts.VARIANT_RU.get(r["k"], r["k"])
    for r in by["offer"]:
        r["ru"] = rules.OFFER_RU.get(r["k"], r["k"])
    for r in by["lang"]:
        r["ru"] = LANG_RU.get(r["k"], r["k"])
    for r in by["channel"]:
        r["ru"] = CH_RU.get(r["k"], r["k"])
    for r in by["province"]:
        r["ru"] = r["k"]
    return {"funnel": flow.funnel(con), "by": by, "demo": flow.stats(con, today())["demo"]}


BAJA_PAGE = """<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Baja · LamaLux</title>
<body style="margin:0;font:17px/1.5 system-ui,sans-serif;color:#0C1033;background:#F4F5F7;display:grid;place-items:center;min-height:100vh">
<form method="post" action="/baja/%s" style="max-width:420px;padding:32px;text-align:center"><h1 style="font-size:28px;margin:0 0 10px">¿No quieres más mensajes?</h1>
<p style="margin:0 0 22px;color:#575D6B">Pulsa el botón y no volvemos a escribir.</p>
<button style="font:700 17px system-ui;padding:15px 28px;border:0;border-radius:999px;background:#232ED1;color:#fff;cursor:pointer">Darme de baja</button></form></body></html>"""
BAJA_DONE = """<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Baja · LamaLux</title>
<body style="margin:0;font:17px/1.5 system-ui,sans-serif;color:#0C1033;background:#F4F5F7;display:grid;place-items:center;min-height:100vh">
<div style="padding:32px;text-align:center"><h1 style="font-size:28px;margin:0 0 10px">Hecho.</h1><p style="margin:0;color:#575D6B">No volveremos a escribir.</p></div></body></html>"""


class H(BaseHTTPRequestHandler):
    server_version = "LamaLuxMachine"

    def log_message(self, fmt, *a):
        if "/t" != self.path:
            sys.stderr.write("%s %s\n" % (self.command, self.path))

    def send(self, code, body, ctype="application/json; charset=utf-8", cache="no-store"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False)
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def static(self, root, rel):
        rel = rel.lstrip("/") or "index.html"
        full = os.path.realpath(os.path.join(root, rel))
        if os.path.isdir(full):
            full = os.path.join(full, "index.html")
        if not full.startswith(os.path.realpath(root) + os.sep) or not os.path.isfile(full):
            return self.send(404, {"error": "нет такого адреса"})
        with open(full, "rb") as f:
            self.send(200, f.read(), mimetypes.guess_type(full)[0] or "application/octet-stream")

    def do_GET(self):
        u = urlparse(self.path)
        qs = parse_qs(u.query)
        p = u.path
        if p == "/":
            self.send_response(302)
            self.send_header("Location", "/admin/")
            return self.end_headers()
        if p == "/admin/columna.jpg":
            return self.static(os.path.join(HERE, "assets"), "columna.jpg")
        if p.startswith("/admin/"):
            return self.static(ADMIN, p[len("/admin/"):])
        if p.startswith("/baja/"):
            return self.send(200, BAJA_PAGE % p[6:].strip("/")[:12], "text/html; charset=utf-8")
        if p.startswith("/p/"):
            code = p[3:].strip("/")
            with LOCK:
                l = CON.execute("SELECT * FROM laundries WHERE code=?", (code,)).fetchone()
            h = page.render(l, lang=(qs.get("lang") or [None])[0]) if l else None
            if not h:
                return self.send(404, "<h1>404</h1>", "text/html; charset=utf-8")
            if (qs.get("v") or ["1"])[0] == "0":      # просмотр из админки: отметку «открыл» не ставим
                h = h.replace("navigator.sendBeacon", "(function(){})")
            return self.send(200, h, "text/html; charset=utf-8")
        if p.startswith("/api/"):
            with LOCK:
                if p == "/api/today":
                    return self.send(200, api_today(CON))
                if p == "/api/laundry":
                    d = api_laundry(CON, (qs.get("id") or [""])[0])
                    return self.send(200 if d else 404, d or {"error": "нет такой прачечной"})
                if p == "/api/base":
                    return self.send(200, api_base(CON, qs))
                if p == "/api/summary":
                    return self.send(200, api_summary(CON))
                if p == "/api/channels":
                    return self.send(200, dict(channels(CON), settings={k: flow.cfg(CON, k) for k in flow.DEFAULTS},
                                               test=dict(TEST, mode=flow.test_on(CON), can=flow.real_sends(CON) == 0)))
                if p == "/api/email":
                    h = email_preview(CON, (qs.get("mid") or ["0"])[0], 2 if (qs.get("step") or [""])[0] == "2" else None)
                    return self.send(200 if h else 404, h or "<h1>404</h1>", "text/html; charset=utf-8")
            return self.send(404, {"error": "нет такого адреса"})
        return self.static(page.SITE, p)

    def do_POST(self):
        n = min(int(self.headers.get("Content-Length") or 0), 20000)
        raw = self.rfile.read(n)
        p = urlparse(self.path).path
        if p.startswith("/baja/"):      # отписка одним нажатием: с кнопки на странице или из почтовой программы
            with LOCK:
                l = CON.execute("SELECT id FROM laundries WHERE code=?", (p[6:].strip("/")[:12],)).fetchone()
                if l:
                    flow.mark(CON, l["id"], "stop", today(), note="отписался сам")
            return self.send(200, BAJA_DONE, "text/html; charset=utf-8")
        try:
            d = json.loads(raw or b"{}")
        except ValueError:
            return self.send(400, {"error": "не JSON"})
        if p == "/t":       # отметка с личной страницы
            with LOCK:
                flow.track(CON, str(d.get("c", ""))[:12], str(d.get("e", "")), d.get("x", 0))
            return self.send(204, b"")
        if self.headers.get("X-Machine") != "1":      # чужая страница не может нажать кнопку за менеджера
            return self.send(403, {"error": "нет доступа"})
        with LOCK:
            if p == "/api/build":
                return self.send(200, flow.build_day(CON, today(), d.get("limit")))
            if p == "/api/sent":
                m = CON.execute("SELECT channel FROM messages WHERE id=?", (int(d.get("mid", 0)),)).fetchone()
                ok, why = guard.can_send(CON, m["channel"], today()) if m else (False, "нет такого сообщения")
                return self.send(200, {"ok": ok and flow.mark_sent(CON, int(d.get("mid", 0)), today()), "why": why})
            if p == "/api/skip":
                CON.execute("UPDATE messages SET status='skipped' WHERE id=? AND status='ready'", (int(d.get("mid", 0)),))
                CON.commit()
                return self.send(200, {"ok": True})
            if p == "/api/send_email":
                res, why = mailer.send(CON, int(d.get("mid", 0)), today())
                return self.send(200, {"result": res, "why": why})
            if p in ("/api/test_run", "/api/test_reset"):
                if flow.real_sends(CON) or TEST["running"]:
                    return self.send(200, {"ok": False, "why": "В базе уже есть настоящие отправки или тест ещё идёт."})
                if p == "/api/test_reset":
                    from . import demo
                    demo.clear(CON)
                    flow.build_day(CON, today())
                    TEST.update(sent=0, total=0, opened=0, replied=0)
                    return self.send(200, {"ok": True})
                threading.Thread(target=test_run, daemon=True).start()
                return self.send(200, {"ok": True})
            if p == "/api/resume" and d.get("channel") in guard.RAMP:
                guard.resume(CON, d["channel"], dt.datetime.now().isoformat(timespec="seconds"))
                return self.send(200, {"ok": True})
            if p == "/api/mark":
                return self.send(200, {"ok": flow.mark(CON, str(d.get("id", "")), str(d.get("kind", "")), today(), str(d.get("note", ""))[:500])})
            if p == "/api/settings":
                for k in list(flow.DEFAULTS) + ["cap_wa", "cap_email", "month_cap_wa", "auto_wa", "auto_email", "wa_cold"]:
                    if k in d:
                        db.set_setting(CON, k, str(d[k])[:120])
                return self.send(200, {"ok": True})
        return self.send(404, {"error": "нет такого адреса"})


TEST = {"running": False, "sent": 0, "total": 0, "opened": 0, "replied": 0}


def test_run(gap=1.0):
    """Тестовый прогон: машина сама проходит очередь на сегодня, как при автоотправке, только быстро и НИКОМУ НЕ ШЛЁТ.
    Письма складываются файлами в machine/data/outbox, WhatsApp только отмечается. Потом условные открытия и ответ,
    чтобы было видно, как наполняются «Тёплые». Все события помечены как пример."""
    import random
    import time
    day = today()
    with LOCK:
        ms = CON.execute("SELECT m.id, m.channel, l.id lid, l.code FROM messages m JOIN laundries l ON l.id=m.laundry_id WHERE m.day=? AND m.status='ready' ORDER BY m.id", (day,)).fetchall()
        TEST.update(running=True, sent=0, total=len(ms), opened=0, replied=0)
    try:
        for m in ms:
            time.sleep(gap)
            with LOCK:
                if m["channel"] == "email":
                    row = CON.execute("SELECT * FROM messages WHERE id=?", (m["id"],)).fetchone()
                    l = CON.execute("SELECT * FROM laundries WHERE id=?", (m["lid"],)).fetchone()
                    os.makedirs(mailer.OUTBOX, exist_ok=True)
                    with open(os.path.join(mailer.OUTBOX, f"test-{day}-{m['code']}.eml"), "wb") as f:
                        f.write(bytes(mailer.build(CON, row, l)))
                flow.mark_sent(CON, m["id"], day, force=True)
                flow.tag_demo(CON, m["lid"])
                CON.commit()
                TEST["sent"] += 1
        rnd = random.Random(day)
        for m in rnd.sample(list(ms), k=max(1, len(ms) // 3)):
            time.sleep(gap)
            with LOCK:
                flow.track(CON, m["code"], "open", demo=True)
                flow.track(CON, m["code"], "read", rnd.choice([20, 45, 70, 130]), demo=True)
                TEST["opened"] += 1
                if TEST["opened"] == 2:
                    flow.mark(CON, m["lid"], "reply", day, demo=True)
                    TEST["replied"] += 1
    finally:
        TEST["running"] = False


def auto_loop(stop):
    """Раз в минуту: один шаг автоотправки. Ничего не делает, пока автоотправка не включена и канал не подключён."""
    while not stop.wait(60):
        try:
            now = dt.datetime.now(MADRID).replace(tzinfo=None) if MADRID else dt.datetime.now()
            with LOCK:
                for ch, mid, res, why in sender.tick(CON, now):
                    sys.stderr.write(f"авто {ch} #{mid}: {res} {why}\n")
        except Exception as e:      # сбой одного шага не должен ронять сервер
            sys.stderr.write(f"авто: ошибка {e.__class__.__name__}\n")


def main():
    global CON
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8813
    CON = db.connect()
    srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    stop = threading.Event()
    threading.Thread(target=auto_loop, args=(stop,), daemon=True).start()
    print(f"машина: http://127.0.0.1:{port}/admin/  (база {db.DB_PATH})", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
