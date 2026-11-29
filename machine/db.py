"""База машины продаж LamaLux: SQLite, один файл machine/data/machine.db (в git не кладём).

laundries: прачечные из work/baza-ispaniya (цели: группы 1-6, не закрытые).
signals:   поводы написать первым (поломка по отзывам, новая точка, продажа бизнеса).
messages:  готовые сообщения на день (ничего не отправляет сама: отправка подключается отдельно).
events:    всё, что произошло с прачечной (в очереди, отправлено, открыл страницу, ответил, звонок...).
"""
import os
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("MACHINE_DB") or os.path.join(HERE, "data", "machine.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS laundries (
  id TEXT PRIMARY KEY, code TEXT UNIQUE, name TEXT, chain TEXT,
  seg INTEGER, segment TEXT, offer TEXT,
  province TEXT, city TEXT, postcode TEXT, address TEXT,
  rating REAL, reviews INTEGER,
  mobile TEXT, landline TEXT, email TEXT, website TEXT,
  owner TEXT, points INTEGER, brands TEXT, gmaps TEXT, lat REAL, lon REAL,
  lang TEXT, channel TEXT, owner_key TEXT, dist_km REAL,
  status TEXT DEFAULT 'new', step INTEGER DEFAULT 0, next_touch TEXT, score INTEGER DEFAULT 0
);
CREATE INDEX IF NOT EXISTS l_status ON laundries(status, next_touch);
CREATE INDEX IF NOT EXISTS l_owner ON laundries(owner_key);
CREATE TABLE IF NOT EXISTS signals (
  id INTEGER PRIMARY KEY, laundry_id TEXT, kind TEXT, text TEXT, day TEXT, source TEXT
);
CREATE TABLE IF NOT EXISTS messages (
  id INTEGER PRIMARY KEY, laundry_id TEXT, day TEXT, step INTEGER, channel TEXT, lang TEXT,
  offer TEXT, subject TEXT, body TEXT, status TEXT DEFAULT 'ready'
);
CREATE INDEX IF NOT EXISTS m_day ON messages(day, status);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY, laundry_id TEXT, ts TEXT, kind TEXT, channel TEXT, data TEXT
);
CREATE INDEX IF NOT EXISTS e_l ON events(laundry_id, ts);
CREATE INDEX IF NOT EXISTS e_k ON events(kind, ts);
CREATE TABLE IF NOT EXISTS settings (k TEXT PRIMARY KEY, v TEXT);
CREATE TABLE IF NOT EXISTS stoplist (key TEXT PRIMARY KEY, why TEXT, ts TEXT);
"""


def connect(path=None):
    path = path or DB_PATH
    if path != ":memory:":
        os.makedirs(os.path.dirname(path), exist_ok=True)
    con = sqlite3.connect(path, timeout=10, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    cols = {r["name"] for r in con.execute("PRAGMA table_info(messages)")}
    if "variant" not in cols:
        con.execute("ALTER TABLE messages ADD COLUMN variant TEXT DEFAULT ''")
        con.commit()
    return con


def setting(con, k, default=None):
    r = con.execute("SELECT v FROM settings WHERE k=?", (k,)).fetchone()
    return r["v"] if r else default


def set_setting(con, k, v):
    con.execute("INSERT INTO settings(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v", (k, str(v)))
    con.commit()
