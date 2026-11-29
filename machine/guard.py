"""Защита номера и ящика. Не маскировка: машина просто не даёт вести себя как рассыльщик.
Номер блокируют, когда получатели жмут «пожаловаться» и «заблокировать», а ящик, когда письма летят в спам
и на несуществующие адреса. Поэтому: мало в день, плавный разгон, рабочие часы, стоп по первой просьбе
и автопауза, если отказов стало много."""
import datetime as dt

from . import db

# сколько первых сообщений в день: по неделям с первой отправки, последнее число это потолок
RAMP = {"wa": [10, 15, 20, 25], "email": [5, 10, 20, 30]}   # почта: потолок 30 на ящик (work/research/mashina-2026-11/email.md)
# WhatsApp проверяет месячный потолок на сообщения тем, кто не ответил (TechCrunch, 17.10.2025). Числа Meta не назвала;
# 300 это осторожная прикидка, не подтверждено (work/research/mashina-2026-11/whatsapp.md). Меняется настройкой month_cap_wa.
MONTH_CAP = {"wa": 300}
HOURS = ((10, 0, 13, 30), (16, 30, 19, 30))     # пн-пт, время Испании
WINDOW = 50            # смотрим последние столько отправленных
MIN_SENT = 20          # раньше этого выводов не делаем
WARN, PAUSE = 0.04, 0.08    # доля отказов («не писать», письмо не дошло): предупреждение и пауза
BOUNCE_PAUSE = 0.02         # почта: недошедших писем 2% и больше: пауза
CH_RU = {"wa": "WhatsApp", "email": "Почта"}


def week_index(con, channel, day):
    first = con.execute("SELECT MIN(ts) FROM events WHERE kind='sent' AND channel=?", (channel,)).fetchone()[0]
    if not first:
        return 0
    days = (dt.date.fromisoformat(day) - dt.date.fromisoformat(first[:10])).days
    return max(0, days // 7)


def cap(con, channel, day):
    manual = db.setting(con, "cap_" + channel)
    ramp = RAMP[channel]
    auto = ramp[min(week_index(con, channel, day), len(ramp) - 1)]
    try:
        return max(0, min(int(manual), ramp[-1] * 2)) if manual not in (None, "") else auto
    except ValueError:
        return auto


def sent_today(con, channel, day):
    return con.execute("SELECT COUNT(*) FROM events WHERE kind='sent' AND channel=? AND substr(ts,1,10)=?", (channel, day)).fetchone()[0]


def month_cap(con, channel):
    try:
        return int(db.setting(con, "month_cap_" + channel, MONTH_CAP.get(channel, 0)) or 0)
    except ValueError:
        return MONTH_CAP.get(channel, 0)


def sent_month(con, channel, day):
    """Сколько новых разговоров начато в этом месяце (первые сообщения)."""
    return con.execute("""SELECT COUNT(*) FROM events WHERE kind='sent' AND channel=? AND substr(ts,1,7)=?
                          AND json_extract(data,'$.step')=1""", (channel, day[:7])).fetchone()[0]


def in_hours(now):
    """now: время Испании. Пишем только в рабочие часы в будни."""
    if now.weekday() >= 5:
        return False
    m = now.hour * 60 + now.minute
    return any(a * 60 + b <= m < c * 60 + d for a, b, c, d in HOURS)


def health(con, channel):
    since = db.setting(con, "health_from_" + channel, "")
    rows = con.execute("""SELECT laundry_id, ts FROM events WHERE kind='sent' AND channel=? AND ts>=?
                          AND json_extract(data,'$.step')=1 ORDER BY ts DESC LIMIT ?""", (channel, since, WINDOW)).fetchall()
    sent = len(rows)
    neg = bounced = 0
    for r in rows:
        kinds = {e["kind"] for e in con.execute("SELECT kind FROM events WHERE laundry_id=? AND kind IN ('stop','bounce') AND ts>=?", (r["laundry_id"], r["ts"]))}
        neg += bool(kinds)
        bounced += "bounce" in kinds
    rate = neg / sent if sent else 0.0
    status, why = "ok", ""
    if sent >= MIN_SENT and rate >= PAUSE:
        status, why = "pause", f"{neg} отказов из последних {sent}"
    elif channel == "email" and sent >= MIN_SENT and bounced / sent >= BOUNCE_PAUSE:
        status, why = "pause", f"{bounced} писем из последних {sent} не дошли"
    elif sent >= MIN_SENT and rate >= WARN:
        status = "warn"
    return {"status": status, "sent": sent, "neg": neg, "bounced": bounced, "rate": round(rate, 3), "why": why}


def can_send(con, channel, day):
    """Можно ли отправить ещё одно сообщение сегодня. Возвращает (да/нет, причина по-русски)."""
    if channel not in RAMP:
        return True, ""
    h = health(con, channel)
    if h["status"] == "pause":
        return False, f"{CH_RU[channel]} на паузе: {h['why']}"
    mc = month_cap(con, channel)
    if mc and sent_month(con, channel, day) >= mc:
        return False, f"{CH_RU[channel]}: месячный потолок новых разговоров, {mc}"
    c, s = cap(con, channel, day), sent_today(con, channel, day)
    if s >= c:
        return False, f"{CH_RU[channel]}: на сегодня всё, {s} из {c}"
    return True, ""


def resume(con, channel, now):
    """Снять паузу: считать отказы заново с этого момента. Делает человек, когда разобрался в причине."""
    db.set_setting(con, "health_from_" + channel, now)
