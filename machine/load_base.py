"""Загрузка базы прачечных в машину. Запуск: python3 -m machine.load_base
Берёт work/baza-ispaniya/es/prachechnye-ispaniya.csv, оставляет цели (группы 1-6, не закрытые).
Повторный запуск обновляет данные, но не трогает статус, шаг и события."""
import csv
import hashlib
import os
import re
import sys

from . import db, rules

SRC = os.path.join(os.path.dirname(db.HERE), "work", "baza-ispaniya", "es", "prachechnye-ispaniya.csv")
OWN = re.compile(r"lamalux|flander", re.I)   # свои точки клиента в машину не берём
LAUNDRY = re.compile(r"lavand|lavad|bugader|laundr|colada|wash|lavat|lavomat|autoserv|self.?serv|tintorer|garbi|ikuzt|limpieza|clean|netej", re.I)


def looks_like_laundry(name, chain, category):
    """Сеть, слово «прачечная» в названии или в рубрике Google. Иначе в очередь не ставим, а отдаём человеку на проверку."""
    return bool((chain or "").strip() or LAUNDRY.search(name or "") or LAUNDRY.search(category or ""))
ABC = "abcdefghjkmnpqrstuvwxyz23456789"   # без похожих знаков (0/o, 1/l/i)


def code_for(lid, taken, n=6):
    h = hashlib.sha256(lid.encode()).digest()
    for salt in range(50):
        num = int.from_bytes(hashlib.sha256(h + bytes([salt])).digest()[:8], "big")
        c = ""
        for _ in range(n):
            num, r = divmod(num, len(ABC))
            c += ABC[r]
        if c not in taken:
            taken.add(c)
            return c
    raise RuntimeError("нет свободного кода")


def num(s, kind=float):
    try:
        return kind(str(s).replace(",", ".").replace("\xa0", "").strip())
    except ValueError:
        return None


def load(con, src=SRC):
    with open(src, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    taken = {r["code"] for r in con.execute("SELECT code FROM laundries")}
    known = {r["id"] for r in con.execute("SELECT id FROM laundries")}
    add = upd = skip = 0
    for r in rows:
        seg = rules.seg_num(r["segment"])
        own = OWN.search(r["name"] + " " + r["chain"] + " " + r["owner"] + " " + r["website"])
        if seg not in rules.TARGET_SEGS or (r.get("closed") or "").strip() or own:
            skip += 1
            continue
        lid = r["id"]
        points = int(num(r.get("points_same_owner"), float) or 1)
        f = dict(
            name=r["name"].strip(), chain=r["chain"], seg=seg, segment=r["segment"],
            offer=rules.offer_for(seg, points), province=rules.clean_province(r["province"]),
            city=rules.city_from(r["address"], r["postcode"]), postcode=r["postcode"], address=r["address"],
            rating=num(r["rating"]), reviews=int(num(r["reviews"], float) or 0),
            mobile=r["mobile"].strip(), landline=r["landline"].strip(), email=r["emails"].strip(), website=r["website"],
            owner=r["owner"], points=points, brands=r["brands"], gmaps=r["gmaps"],
            lat=num(r["lat"]), lon=num(r["lon"]), lang=rules.lang_for(r["province"]),
            channel=rules.channel_for(r["mobile"], r["emails"], r["landline"]),
            owner_key=rules.owner_key(r["mobile"], r["emails"], r["landline"], lid),
            dist_km=rules.dist_km(r["lat"].replace(",", "."), r["lon"].replace(",", ".")),
        )
        if lid in known:
            con.execute("UPDATE laundries SET " + ",".join(k + "=?" for k in f) + " WHERE id=?", (*f.values(), lid))
            upd += 1
        else:
            f.update(id=lid, code=code_for(lid, taken))
            if not looks_like_laundry(r["name"], r["chain"], r["category"]):
                f["status"] = "check"
            con.execute(f"INSERT INTO laundries({','.join(f)}) VALUES({','.join('?' * len(f))})", tuple(f.values()))
            add += 1
    con.commit()
    from . import flow
    flow.mark_offices(con)
    return add, upd, skip


if __name__ == "__main__":
    con = db.connect()
    a, u, s = load(con, sys.argv[1] if len(sys.argv) > 1 else SRC)
    tot = con.execute("SELECT COUNT(*) c FROM laundries").fetchone()["c"]
    print(f"добавлено {a}, обновлено {u}, пропущено (не цель или закрыта) {s}; в машине {tot}")
    for r in con.execute("SELECT channel, COUNT(*) c, COUNT(DISTINCT owner_key) o FROM laundries GROUP BY channel ORDER BY c DESC"):
        print(f"  {r['channel']}: {r['c']} точек, {r['o']} владельцев")
