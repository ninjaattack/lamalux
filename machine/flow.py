"""Ход машины: очередь на день, отметки «отправлено / открыл / ответил», шаги касаний, цифры.
Сама никому не пишет: готовит сообщения, отправку делает человек или подключённый канал."""
import datetime as dt
import hashlib
import json

from . import db, guard, rules, texts

DEFAULTS = {"firmante": "Carlos", "tel": "+34 613 856 675", "public_base": "https://lamalux.online", "variants": "q,l",
            "from_email": "", "email_photo": "2", "wa_image": "",
            "test_mode": "0", "test_phone": "", "test_email": ""}   # тест: всё уходит на свои номер и почту   # email_photo: с какого шага письма прикладывать фото (0 = никогда)


def cfg(con, k):
    return db.setting(con, k, DEFAULTS[k])


def plus(day, n):
    return (dt.date.fromisoformat(day) + dt.timedelta(days=n)).isoformat()


def log(con, lid, kind, channel="", data=None, ts=None):
    ts = ts or dt.datetime.now().isoformat(timespec="seconds")
    con.execute("INSERT INTO events(laundry_id,ts,kind,channel,data) VALUES(?,?,?,?,?)",
                (lid, ts, kind, channel, json.dumps(data, ensure_ascii=False) if data else ""))


def has_signal(con, lid):
    return con.execute("SELECT 1 FROM signals WHERE laundry_id=? LIMIT 1", (lid,)).fetchone() is not None


def mark_offices(con):
    """Один номер на 6+ точек: офис сети. Таким пишет человек вручную, в очередь не ставим."""
    con.execute("""UPDATE laundries SET status='office' WHERE status='new' AND owner_key IN
                   (SELECT owner_key FROM laundries GROUP BY owner_key HAVING COUNT(*)>=?)""", (rules.OFFICE_FROM,))
    con.commit()


def test_on(con):
    return cfg(con, "test_mode") == "1"


def phone_to(con, l):
    """Кому на самом деле уйдёт WhatsApp: в тесте на свой номер, владельцу прачечной не пишем."""
    return cfg(con, "test_phone") if test_on(con) else rules.first(l["mobile"])


def email_to(con, l):
    return cfg(con, "test_email") if test_on(con) else rules.first(l["email"])


def real_sends(con):
    """Сколько настоящих отправок в базе (не пример и не тест). Пока их нет, тест можно запускать и сбрасывать."""
    return con.execute("SELECT COUNT(*) FROM events WHERE kind='sent' AND (data='' OR json_extract(data,'$.demo') IS NULL)").fetchone()[0]


def tag_demo(con, lid):
    con.execute("UPDATE events SET data=json_set(COALESCE(NULLIF(data,''),'{}'),'$.demo',1) WHERE laundry_id=?", (lid,))


def link_for(con, l):
    return f"{cfg(con, 'public_base')}/p/{l['code']}"


def variant_for(con, lid):
    """Какой вариант первого сообщения получит прачечная. По коду прачечной, поэтому не меняется от запуска к запуску."""
    vs = [v for v in cfg(con, "variants").split(",") if v in texts.VARIANTS] or ["q"]
    return vs[hashlib.sha256(lid.encode()).digest()[0] % len(vs)]


def _make(con, l, day, step, channel, offer):
    variant = variant_for(con, l["id"]) if step == 1 else ""
    subject, body = texts.message(l["lang"], offer, l["name"], link_for(con, l), cfg(con, "firmante"), step, variant or "q")
    if channel == "email":
        body = texts.email_body(l["lang"], body, cfg(con, "firmante"), cfg(con, "tel"))
    con.execute("INSERT INTO messages(laundry_id,day,step,channel,lang,offer,subject,body,variant) VALUES(?,?,?,?,?,?,?,?,?)",
                (l["id"], day, step, channel, l["lang"], offer, subject, body, variant))
    log(con, l["id"], "queued", channel, {"step": step, "offer": offer}, ts=day + "T00:00:00")


def reply_text(con, l):
    """Что ответить тому, кто откликнулся на вопрос: спасибо и личная страница."""
    return texts.message(l["lang"], l["offer"], l["name"], link_for(con, l), cfg(con, "firmante"), kind="yes")[1]


def stopped(con, l):
    keys = [k for k in (l["owner_key"], rules.first(l["mobile"]), rules.first(l["email"]).lower()) if k]
    q = ",".join("?" * len(keys))
    return bool(keys) and con.execute(f"SELECT 1 FROM stoplist WHERE key IN ({q}) LIMIT 1", keys).fetchone() is not None


def build_day(con, day, limit=None):
    """Собрать очередь на день. Повторный вызов в тот же день ничего не дублирует."""
    out = {"followup": 0, "call": 0, "pause": 0, "new": 0}
    con.execute("UPDATE laundries SET status='new', step=0, next_touch=NULL WHERE status='pause' AND next_touch<=?", (day,))
    due = con.execute("SELECT * FROM laundries WHERE status IN ('sent','opened') AND next_touch<=?", (day,)).fetchall()
    for l in due:
        opened = l["status"] == "opened"
        second = "email" if (l["channel"] == "wa" and rules.first(l["email"])) else ""
        kind = rules.after_wait(l["step"], opened, bool(second))
        if kind == "followup":
            _make(con, l, day, 2, second, l["offer"])
            con.execute("UPDATE laundries SET next_touch=NULL WHERE id=?", (l["id"],))
        elif kind == "call":
            con.execute("UPDATE laundries SET status='call', next_touch=NULL WHERE id=?", (l["id"],))
            log(con, l["id"], "call_due", ts=day + "T00:00:00")
        else:
            con.execute("UPDATE laundries SET status='pause', next_touch=? WHERE id=?", (plus(day, rules.PAUSE_DAYS), l["id"]))
        out[kind] += 1
    # сколько новых сегодня: либо явное число (для проверки), либо дневной потолок каждого канала из guard
    room = {}
    for ch in ("wa", "email"):
        made = con.execute("SELECT COUNT(*) c FROM messages WHERE day=? AND channel=?", (day, ch)).fetchone()["c"]
        room[ch] = (guard.cap(con, ch, day) if limit is None and guard.health(con, ch)["status"] != "pause" else 0) - made
        mc = guard.month_cap(con, ch)
        if mc:      # месячный потолок новых разговоров
            room[ch] = min(room[ch], mc - guard.sent_month(con, ch, day))
    have = con.execute("SELECT COUNT(*) c FROM messages WHERE day=? AND step=1", (day,)).fetchone()["c"]
    busy = {r["owner_key"] for r in con.execute("SELECT DISTINCT owner_key FROM laundries WHERE status NOT IN ('new','covered')")}
    cand = con.execute("""SELECT l.*, EXISTS(SELECT 1 FROM signals s WHERE s.laundry_id=l.id) sig FROM laundries l
                          WHERE status='new' AND channel IN ('wa','email')
                          ORDER BY sig DESC, dist_km ASC, reviews DESC""")
    for l in cand:
        if limit is not None:
            if have >= int(limit):
                break
        elif max(room.values()) <= 0:
            break
        elif room[l["channel"]] <= 0:
            continue
        if l["owner_key"] in busy or stopped(con, l):
            continue
        busy.add(l["owner_key"])
        room[l["channel"]] -= 1
        offer = rules.offer_for(l["seg"], l["points"], bool(l["sig"]))
        _make(con, l, day, 1, l["channel"], offer)
        con.execute("UPDATE laundries SET status='queued', offer=? WHERE id=?", (offer, l["id"]))
        con.execute("UPDATE laundries SET status='covered' WHERE owner_key=? AND status='new'", (l["owner_key"],))
        have += 1
        out["new"] += 1
    con.commit()
    return out


def mark_sent(con, mid, day, ts=None, force=False):
    """Отметить сообщение отправленным. Сверх дневного потолка и на паузе не даёт (force: только для примера)."""
    m = con.execute("SELECT * FROM messages WHERE id=?", (mid,)).fetchone()
    if not m or m["status"] != "ready":
        return False
    if not force and not guard.can_send(con, m["channel"], day)[0]:
        return False
    con.execute("UPDATE messages SET status='sent' WHERE id=?", (mid,))
    wait = rules.FOLLOWUP_DAYS if m["step"] == 1 else rules.CALL_DAYS
    con.execute("UPDATE laundries SET status=CASE WHEN status='opened' THEN 'opened' ELSE 'sent' END, step=?, next_touch=? WHERE id=?",
                (m["step"], plus(day, wait), m["laundry_id"]))
    log(con, m["laundry_id"], "sent", m["channel"], {"step": m["step"], "offer": m["offer"], "lang": m["lang"], "variant": m["variant"]},
        ts=ts or f"{day}T{dt.datetime.now().strftime('%H:%M:%S')}")
    con.commit()
    return True


def rescore(con, lid):
    kinds = {r["kind"]: r["data"] for r in con.execute("SELECT kind, data FROM events WHERE laundry_id=?", (lid,))}
    s = sum(v for k, v in rules.WARM.items() if k in kinds and k != "read")
    read = con.execute("SELECT MAX(CAST(json_extract(data,'$.sec') AS INTEGER)) m FROM events WHERE laundry_id=? AND kind='read'", (lid,)).fetchone()["m"]
    if (read or 0) >= rules.READ_SECONDS:
        s += rules.WARM["read"]
    if has_signal(con, lid):
        s += rules.WARM["signal"]
    con.execute("UPDATE laundries SET score=? WHERE id=?", (s, lid))


def track(con, code, e, x=0, ts=None, demo=False):
    """Отметка с личной страницы: open (открыл), read (секунды на странице), wa_click, call_click."""
    l = con.execute("SELECT id, status FROM laundries WHERE code=?", (code,)).fetchone()
    if not l or e not in ("open", "read", "wa_click", "call_click"):
        return False
    now = ts or dt.datetime.now().isoformat(timespec="seconds")
    d = {"demo": 1} if demo else {}
    if e == "open":
        hour = now[:13]
        if not con.execute("SELECT 1 FROM events WHERE laundry_id=? AND kind='opened' AND substr(ts,1,13)=?", (l["id"], hour)).fetchone():
            log(con, l["id"], "opened", "page", d or None, ts=now)
        if l["status"] in ("sent", "queued"):
            con.execute("UPDATE laundries SET status='opened' WHERE id=?", (l["id"],))
    elif e == "read":
        sec = max(0, min(int(x or 0), 3600))
        last = con.execute("SELECT id FROM events WHERE laundry_id=? AND kind='read' AND substr(ts,1,10)=? ORDER BY id DESC LIMIT 1", (l["id"], now[:10])).fetchone()
        if last:
            con.execute("UPDATE events SET data=json_set(data,'$.sec',MAX(CAST(json_extract(data,'$.sec') AS INTEGER),?)) WHERE id=?", (sec, last["id"]))
        else:
            log(con, l["id"], "read", "page", dict(d, sec=sec), ts=now)
    else:
        log(con, l["id"], e, "page", d or None, ts=now)
    rescore(con, l["id"])
    con.commit()
    return True


MARKS = {"reply": "replied", "stop": "stop", "bounce": "stop", "call_ok": "talk", "call_no": "pause", "won": "won", "lost": "lost"}


def mark(con, lid, kind, day, note="", ts=None, demo=False):
    """Отметка менеджера: ответил, просит не писать, дозвонился, не дозвонился, продажа, отказ."""
    if kind not in MARKS and kind != "note":
        return False
    data = {"note": note} if note else {}
    if demo:
        data["demo"] = 1
    log(con, lid, kind, "", data or None, ts=ts)
    if kind in MARKS:
        nt = plus(day, rules.PAUSE_DAYS) if kind == "call_no" else None
        con.execute("UPDATE laundries SET status=?, next_touch=? WHERE id=?", (MARKS[kind], nt, lid))
        if kind in ("reply", "stop", "bounce", "won", "lost"):
            con.execute("UPDATE messages SET status='skipped' WHERE laundry_id=? AND status='ready'", (lid,))
        if kind in ("stop", "bounce"):      # в стоп-лист навсегда: и номер, и почта, и все точки этого владельца
            l = con.execute("SELECT owner_key, mobile, email FROM laundries WHERE id=?", (lid,)).fetchone()
            if l:
                keys = {l["owner_key"], rules.first(l["email"]).lower()} | ({rules.first(l["mobile"])} if kind == "stop" else set())
                for k in keys - {""}:
                    con.execute("INSERT OR IGNORE INTO stoplist(key,why,ts) VALUES(?,?,?)", (k, kind, ts or dt.datetime.now().isoformat(timespec="seconds")))
                con.execute("UPDATE laundries SET status='stop' WHERE owner_key=? AND status IN ('new','covered','queued')", (l["owner_key"],))
    rescore(con, lid)
    con.commit()
    return True


def stats(con, day):
    one = lambda q, *a: con.execute(q, a).fetchone()[0]
    return {
        "ready": one("SELECT COUNT(*) FROM messages WHERE day=? AND status='ready'", day),
        "sent_today": one("SELECT COUNT(*) FROM messages WHERE day=? AND status='sent'", day),
        "opened": one("SELECT COUNT(*) FROM laundries WHERE status='opened'"),
        "replied": one("SELECT COUNT(*) FROM laundries WHERE status IN ('replied','talk')"),
        "calls": one("SELECT COUNT(*) FROM laundries WHERE status='call'"),
        "demo": one("SELECT COUNT(*) FROM events WHERE data!='' AND json_extract(data,'$.demo')=1") > 0,
    }


def funnel(con):
    one = lambda q: con.execute(q).fetchone()[0]
    d = lambda k: one(f"SELECT COUNT(DISTINCT laundry_id) FROM events WHERE kind='{k}'")
    return {"sent": d("sent"), "opened": d("opened"), "replied": d("reply"), "talk": d("call_ok"), "won": d("won")}


def breakdown(con, col):
    """Сколько отправили, открыли и ответили в разрезе предложения, языка или провинции."""
    assert col in ("offer", "lang", "province", "channel", "variant")
    if col == "variant":      # вариант первого сообщения хранится в самом сообщении
        q = """SELECT m.variant k, COUNT(DISTINCT m.laundry_id) sent,
                 COUNT(DISTINCT CASE WHEN EXISTS(SELECT 1 FROM events e WHERE e.laundry_id=m.laundry_id AND e.kind='opened') THEN m.laundry_id END) opened,
                 COUNT(DISTINCT CASE WHEN EXISTS(SELECT 1 FROM events e WHERE e.laundry_id=m.laundry_id AND e.kind='reply') THEN m.laundry_id END) replied
               FROM messages m WHERE m.step=1 AND m.status='sent' AND m.variant!='' GROUP BY m.variant ORDER BY sent DESC"""
        return [dict(r) for r in con.execute(q)]
    q = f"""SELECT l.{col} k,
              COUNT(DISTINCT CASE WHEN e.kind='sent' THEN l.id END) sent,
              COUNT(DISTINCT CASE WHEN e.kind='opened' THEN l.id END) opened,
              COUNT(DISTINCT CASE WHEN e.kind='reply' THEN l.id END) replied
            FROM laundries l JOIN events e ON e.laundry_id=l.id GROUP BY l.{col} HAVING sent>0 ORDER BY sent DESC LIMIT 12"""
    return [dict(r) for r in con.execute(q)]
