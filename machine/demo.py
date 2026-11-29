"""Пример для показа экрана: условные события на настоящих прачечных, помечены demo.
python3 -m machine.demo          добавить пример (очередь на сегодня + прошлые дни с открытиями и ответами)
python3 -m machine.demo clear    убрать всё: сообщения, события, статусы (база прачечных остаётся)
Ничего никому не отправляет. Пока в базе есть такие события, админка показывает метку «Пример»."""
import datetime as dt
import random
import sys

from . import db, flow


def clear(con):
    con.executescript("DELETE FROM events; DELETE FROM messages; DELETE FROM stoplist; DELETE FROM settings WHERE k LIKE 'health_from_%'; UPDATE laundries SET status='new', step=0, next_touch=NULL, score=0 WHERE status!='check';")
    flow.mark_offices(con)
    con.commit()


def seed(con, seed=7):
    rnd = random.Random(seed)
    today = dt.date.today()
    for back in (6, 5, 4, 2, 1):                       # прошлые дни: отправили, часть открыла, часть ответила
        day = (today - dt.timedelta(days=back)).isoformat()
        flow.build_day(con, day, limit=40)
        ms = con.execute("SELECT m.id, l.code, l.id lid FROM messages m JOIN laundries l ON l.id=m.laundry_id WHERE m.day=? AND m.status='ready'", (day,)).fetchall()
        for m in ms:
            flow.mark_sent(con, m["id"], day, ts=f"{day}T09:{rnd.randint(10, 59)}:00", force=True)
            con.execute("UPDATE events SET data=json_set(COALESCE(NULLIF(data,''),'{}'),'$.demo',1) WHERE laundry_id=?", (m["lid"],))
            if rnd.random() < 0.30:
                t = f"{day}T{rnd.randint(10, 21)}:{rnd.randint(10, 59)}:00"
                flow.track(con, m["code"], "open", ts=t, demo=True)
                flow.track(con, m["code"], "read", rnd.choice([10, 20, 45, 70, 130, 240]), ts=t, demo=True)
                r = rnd.random()
                if r < 0.18:
                    flow.mark(con, m["lid"], "reply", day, ts=f"{t[:11]}{min(23, int(t[11:13]) + 1):02d}:{rnd.randint(10, 59)}:00", demo=True)
                elif r < 0.30:
                    flow.track(con, m["code"], "wa_click", ts=t, demo=True)
    flow.build_day(con, today.isoformat())          # сегодня: по настоящему дневному потолку
    con.execute("UPDATE events SET data=json_set(COALESCE(NULLIF(data,''),'{}'),'$.demo',1) WHERE json_extract(COALESCE(NULLIF(data,''),'{}'),'$.demo') IS NULL")
    con.commit()


if __name__ == "__main__":
    con = db.connect()
    clear(con)
    if len(sys.argv) < 2 or sys.argv[1] != "clear":
        seed(con)
    print(flow.stats(con, dt.date.today().isoformat()), flow.funnel(con))
