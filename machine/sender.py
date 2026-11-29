"""Автоотправка: машина сама шлёт то, что стоит в очереди, без нажатия человека.
Почта: через ящик LamaLux. WhatsApp: только через официальный API Meta (wa_cloud.py).
Шлёт по одному, равномерно в рабочие часы Испании, и только пока guard разрешает (потолки, пауза, стоп-лист).
Включается настройками auto_email и auto_wa; незнакомым в WhatsApp ещё и wa_cold (по правилам Meta нужно согласие)."""
import datetime as dt

from . import db, guard, mailer, wa_cloud

WORK_MIN = sum((c * 60 + d) - (a * 60 + b) for a, b, c, d in guard.HOURS)     # рабочих минут в дне


def on(con, key):
    return db.setting(con, key, "0") == "1"


def interval_min(con, channel, day):
    """Пауза между отправками: дневной потолок размазан по рабочим часам, чаще не шлём."""
    return max(5, WORK_MIN // max(1, guard.cap(con, channel, day)))


def state(con, channel):
    """Почему автоотправка шлёт или не шлёт: одной строкой для экрана «Каналы»."""
    if channel == "email":
        if not on(con, "auto_email"):
            return "off", "Выключена"
        return ("on", "Шлёт сама") if mailer.smtp_ready() else ("wait", "Включена, ждёт подключения ящика")
    if not on(con, "auto_wa"):
        return "off", "Выключена"
    if not wa_cloud.ready():
        return "wait", "Включена, ждёт ключей WhatsApp API"
    return ("on", "Шлёт сама") if on(con, "wa_cold") else ("wait", "Включена, но незнакомым писать запрещено настройкой")


def due(con, channel, now):
    last = db.setting(con, "auto_last_" + channel, "")
    if not last:
        return True
    return (now - dt.datetime.fromisoformat(last)).total_seconds() >= interval_min(con, channel, now.date().isoformat()) * 60


def tick(con, now, mail_send=None, wa_send=None):
    """Один шаг: не больше одного сообщения на канал. now: время Испании без пояса. Возвращает, что сделано."""
    done = []
    if not guard.in_hours(now):
        return done
    day = now.date().isoformat()
    for channel, send in (("email", mail_send or mailer.send), ("wa", wa_send or wa_cloud.send)):
        if state(con, channel)[0] != "on" or not due(con, channel, now) or not guard.can_send(con, channel, day)[0]:
            continue
        m = con.execute("SELECT id FROM messages WHERE day<=? AND channel=? AND status='ready' ORDER BY step DESC, id LIMIT 1", (day, channel)).fetchone()
        if not m:
            continue
        res, why = send(con, m["id"], day)
        db.set_setting(con, "auto_last_" + channel, now.isoformat(timespec="seconds"))
        if res != "sent":      # не ушло: это сообщение больше не пробуем, причина в истории
            con.execute("UPDATE messages SET status='skipped' WHERE id=? AND status='ready'", (m["id"],))
            con.commit()
        done.append((channel, m["id"], res, why))
    return done
