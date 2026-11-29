import unittest

from machine import db, flow, guard, mailer, page, rules, sender, texts, wa_cloud

ROW = dict(name="Lavandería Sol", chain="", seg=5, segment="5 независимый, только мобильный", offer="mas", province="Alicante",
           city="Alicante", postcode="03001", address="C/ Mayor 1, 03001 Alicante, Alicante, España", rating=4.5, reviews=30,
           mobile="600111222", landline="", email="", website="", owner="", points=1, brands="", gmaps="", lat=38.34, lon=-0.48,
           lang="es", channel="wa", owner_key="600111222", dist_km=125.0)


def add(con, lid, **kw):
    r = dict(ROW, **kw)
    r.setdefault("owner_key", r["mobile"] or r["email"] or lid)
    r.update(id=lid, code="c" + lid)
    con.execute(f"INSERT INTO laundries({','.join(r)}) VALUES({','.join('?' * len(r))})", tuple(r.values()))
    con.commit()


class Rules(unittest.TestCase):
    def test_language_by_region(self):
        self.assertEqual(rules.lang_for("Barcelona"), "ca")
        self.assertEqual(rules.lang_for("≈ Pontevedra"), "gl")
        self.assertEqual(rules.lang_for("Bizkaia"), "es")      # баскский первым сообщением не шлём
        self.assertEqual(rules.lang_for("Valencia"), "es")

    def test_signal_beats_group(self):
        self.assertEqual(rules.offer_for(5), "mas")
        self.assertEqual(rules.offer_for(5, has_signal=True), "averia")
        self.assertEqual(rules.offer_for(1), "colada")
        self.assertEqual(rules.offer_for(6), "renovar")
        self.assertEqual(rules.offer_for(4, points=3), "multi")

    def test_channel_and_city(self):
        self.assertEqual(rules.channel_for("600 700", "a@b.es", ""), "wa")
        self.assertEqual(rules.channel_for("", "a@b.es", "96"), "email")
        self.assertEqual(rules.channel_for("", "", ""), "none")
        self.assertEqual(rules.city_from("Ctra. X, 34, 15110 Ponteceso, A Coruña, España", "15110"), "Ponteceso")

    def test_after_wait(self):
        self.assertEqual(rules.after_wait(1, False, True), "followup")
        self.assertEqual(rules.after_wait(1, True, False), "call")
        self.assertEqual(rules.after_wait(2, False, False), "pause")


class Texts(unittest.TestCase):
    def test_generic_name_replaced(self):
        self.assertEqual(texts.nice_name("Lavandería autoservicio.", "es"), "vuestra lavandería")
        self.assertEqual(texts.nice_name("Lavandería Sol", "es"), "Lavandería Sol")
        self.assertEqual(texts.nice_name("", "ca"), "la vostra bugaderia")

    def test_messages_short_and_end_with_question(self):
        for lang in texts.WA:
            for offer in ("mas", "renovar", "averia", "colada", "red", "multi"):
                for v in texts.VARIANTS:
                    subj, b = texts.message(lang, offer, "Lavandería Sol", "https://x/p/abc", "Carlos", 1, v)
                    self.assertTrue(b.rstrip().endswith("?"), b)                # заканчивается вопросом
                    self.assertLessEqual(texts.words(b), 36, b)                   # коротко
                    self.assertEqual("https://x/p/abc" in b, v == "l", b)         # ссылка только в варианте l
                    self.assertNotIn("{", b + subj)
                    self.assertNotIn("—", b + subj)
                    self.assertLessEqual(len(subj), 60)
            for kind in ("again", "yes"):
                _, b = texts.message(lang, "mas", "Lavandería Sol", "https://x/p/abc", "Carlos", 2, kind=kind)
                self.assertIn("https://x/p/abc", b)

    def test_wa_link(self):
        self.assertTrue(texts.wa_link("600111222 611", "Hola").startswith("https://wa.me/34600111222?text=Hola"))
        self.assertEqual(texts.wa_link("", "Hola"), "")


class Flow(unittest.TestCase):
    def setUp(self):
        self.con = db.connect(":memory:")
        self.addCleanup(self.con.close)

    def test_one_message_per_owner_and_nearest_first(self):
        add(self.con, "far", mobile="600000001", owner_key="600000001", dist_km=600)
        add(self.con, "near", mobile="600000002", owner_key="600000002", dist_km=10)
        add(self.con, "near2", mobile="600000002", owner_key="600000002", dist_km=11)
        out = flow.build_day(self.con, "2026-12-01", limit=5)
        self.assertEqual(out["new"], 2)
        order = [r["laundry_id"] for r in self.con.execute("SELECT laundry_id FROM messages ORDER BY id")]
        self.assertEqual(order, ["near", "far"])
        self.assertEqual(self.con.execute("SELECT status FROM laundries WHERE id='near2'").fetchone()[0], "covered")
        self.assertEqual(flow.build_day(self.con, "2026-12-01", limit=5)["new"], 0)   # повтор не дублирует

    def test_signal_goes_first_with_breakdown_offer(self):
        add(self.con, "near", mobile="600000002", owner_key="600000002", dist_km=10)
        add(self.con, "broken", mobile="600000003", owner_key="600000003", dist_km=900)
        self.con.execute("INSERT INTO signals(laundry_id,kind,text,day,source) VALUES('broken','averia','secadora no funciona','2026-11-30','reviews')")
        flow.build_day(self.con, "2026-12-01", limit=1)
        m = self.con.execute("SELECT laundry_id, offer, body FROM messages").fetchone()
        self.assertEqual((m["laundry_id"], m["offer"]), ("broken", "averia"))
        self.assertNotIn("secadora no funciona", m["body"])     # отзыв в сообщение не попадает
        self.assertIn(self.con.execute("SELECT variant FROM messages").fetchone()[0], texts.VARIANTS)

    def test_limit_and_no_channel(self):
        for i in range(5):
            add(self.con, f"l{i}", mobile=f"60000001{i}", owner_key=f"60000001{i}")
        add(self.con, "noway", mobile="", channel="none", owner_key="id:noway")
        self.assertEqual(flow.build_day(self.con, "2026-12-01", limit=3)["new"], 3)
        self.assertEqual(self.con.execute("SELECT status FROM laundries WHERE id='noway'").fetchone()[0], "new")

    def test_daily_cap_ramps_by_week(self):
        for i in range(30):
            add(self.con, f"l{i}", mobile=f"6000001{i:02d}", owner_key=f"6000001{i:02d}")
        self.assertEqual(flow.build_day(self.con, "2026-12-01")["new"], guard.RAMP["wa"][0])      # первая неделя: 10
        ids = [r["id"] for r in self.con.execute("SELECT id FROM messages")]
        for mid in ids:
            self.assertTrue(flow.mark_sent(self.con, mid, "2026-12-01"))
        self.assertFalse(guard.can_send(self.con, "wa", "2026-12-01")[0])                          # на сегодня всё
        self.assertEqual(guard.cap(self.con, "wa", "2026-12-08"), guard.RAMP["wa"][1])            # вторая неделя: 15
        self.assertEqual(guard.cap(self.con, "wa", "2027-06-01"), guard.RAMP["wa"][-1])           # потолок

    def test_auto_pause_on_many_refusals_and_resume(self):
        for i in range(25):
            add(self.con, f"l{i}", mobile=f"6000002{i:02d}", owner_key=f"6000002{i:02d}")
        flow.build_day(self.con, "2026-12-01", limit=25)
        for r in self.con.execute("SELECT id, laundry_id FROM messages").fetchall():
            flow.mark_sent(self.con, r["id"], "2026-12-01", ts="2026-12-01T10:00:00", force=True)
        self.assertEqual(guard.health(self.con, "wa")["status"], "ok")
        for i in range(3):
            flow.mark(self.con, f"l{i}", "stop", "2026-12-01", ts="2026-12-01T12:00:00")
        self.assertEqual(guard.health(self.con, "wa")["status"], "pause")                          # 3 из 25 = 12%
        self.assertFalse(guard.can_send(self.con, "wa", "2026-12-02")[0])
        add(self.con, "fresh", mobile="600999999", owner_key="600999999")
        self.assertEqual(flow.build_day(self.con, "2026-12-02")["new"], 0)                         # на паузе новых не готовим
        guard.resume(self.con, "wa", "2026-12-02T09:00:00")
        self.assertEqual(guard.health(self.con, "wa")["status"], "ok")

    def test_stop_goes_to_stoplist_for_all_points(self):
        add(self.con, "a", mobile="600000001", email="a@sol.es", owner_key="600000001")
        add(self.con, "a2", mobile="600000001", owner_key="600000001")
        add(self.con, "b", mobile="", email="a@sol.es", channel="email", owner_key="a@sol.es")
        flow.build_day(self.con, "2026-12-01", limit=1)
        flow.mark(self.con, "a", "stop", "2026-12-01")
        self.assertEqual(self.con.execute("SELECT status FROM laundries WHERE id='a2'").fetchone()[0], "stop")
        self.assertEqual(flow.build_day(self.con, "2026-12-02", limit=5)["new"], 0)               # и по почте тоже не пишем

    def test_month_cap_on_new_chats(self):
        db.set_setting(self.con, "month_cap_wa", 3)
        for i in range(8):
            add(self.con, f"l{i}", mobile=f"6000003{i:02d}", owner_key=f"6000003{i:02d}")
        self.assertEqual(flow.build_day(self.con, "2026-12-01")["new"], 3)
        for r in self.con.execute("SELECT id FROM messages").fetchall():
            self.assertTrue(flow.mark_sent(self.con, r["id"], "2026-12-01"))
        self.assertIn("месячный", guard.can_send(self.con, "wa", "2026-12-02")[1])
        self.assertEqual(flow.build_day(self.con, "2026-12-02")["new"], 0)
        self.assertEqual(flow.build_day(self.con, "2027-01-04")["new"], 3)      # новый месяц: снова можно

    def test_working_hours(self):
        import datetime as dt
        self.assertTrue(guard.in_hours(dt.datetime(2026, 12, 1, 11, 0)))      # вторник утро
        self.assertFalse(guard.in_hours(dt.datetime(2026, 12, 1, 14, 30)))    # сиеста
        self.assertFalse(guard.in_hours(dt.datetime(2026, 12, 5, 11, 0)))     # суббота

    def test_open_then_call_or_pause(self):
        add(self.con, "a", mobile="600000001", owner_key="600000001")
        add(self.con, "b", mobile="600000002", owner_key="600000002")
        flow.build_day(self.con, "2026-12-01")
        for m in self.con.execute("SELECT id FROM messages").fetchall():
            self.assertTrue(flow.mark_sent(self.con, m["id"], "2026-12-01"))
        self.assertTrue(flow.track(self.con, "ca", "open", ts="2026-12-01T10:00:00"))
        flow.track(self.con, "ca", "read", 45, ts="2026-12-01T10:01:00")
        self.assertFalse(flow.track(self.con, "nope", "open"))
        self.assertEqual(flow.build_day(self.con, "2026-12-03")["call"], 0)           # срок ещё не вышел
        out = flow.build_day(self.con, "2026-12-04")
        self.assertEqual((out["call"], out["pause"]), (1, 1))
        st = {r["id"]: (r["status"], r["score"]) for r in self.con.execute("SELECT id,status,score FROM laundries")}
        self.assertEqual(st["a"][0], "call")
        self.assertEqual(st["a"][1], rules.WARM["opened"] + rules.WARM["read"])
        self.assertEqual(st["b"][0], "pause")
        back = flow.plus("2026-12-04", rules.PAUSE_DAYS)
        flow.build_day(self.con, back, limit=0)
        self.assertEqual(self.con.execute("SELECT status FROM laundries WHERE id='b'").fetchone()[0], "new")   # вернулся в очередь

    def test_followup_goes_by_email(self):
        add(self.con, "a", mobile="600000001", email="a@sol.es", owner_key="600000001")
        flow.build_day(self.con, "2026-12-01")
        flow.mark_sent(self.con, 1, "2026-12-01")
        self.assertEqual(flow.build_day(self.con, "2026-12-04")["followup"], 1)
        m = self.con.execute("SELECT channel, step, body FROM messages WHERE step=2").fetchone()
        self.assertEqual(m["channel"], "email")
        self.assertIn("BAJA", m["body"])

    def test_reply_stops_sequence(self):
        add(self.con, "a", mobile="600000001", owner_key="600000001")
        flow.build_day(self.con, "2026-12-01")
        flow.mark(self.con, "a", "reply", "2026-12-01")
        self.assertEqual(self.con.execute("SELECT status FROM messages").fetchone()[0], "skipped")
        self.assertEqual(flow.build_day(self.con, "2026-12-10")["new"], 0)
        self.assertEqual(flow.stats(self.con, "2026-12-10")["replied"], 1)

    def test_office_numbers_out_of_queue(self):
        for i in range(rules.OFFICE_FROM):
            add(self.con, f"o{i}", mobile="900000000", owner_key="900000000")
        flow.mark_offices(self.con)
        self.assertEqual(flow.build_day(self.con, "2026-12-01")["new"], 0)


class Mail(unittest.TestCase):
    def setUp(self):
        self.con = db.connect(":memory:")
        self.addCleanup(self.con.close)
        add(self.con, "a", mobile="", email="info@sol.es", channel="email", owner_key="info@sol.es")
        flow.build_day(self.con, "2026-12-01", limit=1)
        self.m = self.con.execute("SELECT * FROM messages").fetchone()
        self.l = self.con.execute("SELECT * FROM laundries").fetchone()

    def test_headers_and_parts(self):
        e = mailer.build(self.con, self.m, self.l)
        self.assertEqual(e["To"], "info@sol.es")
        self.assertIn("/baja/ca>", e["List-Unsubscribe"])
        self.assertEqual(e["List-Unsubscribe-Post"], "List-Unsubscribe=One-Click")
        text = e.get_body(preferencelist=("plain",)).get_content()
        htmlp = e.get_body(preferencelist=("html",)).get_content()
        self.assertIn("BAJA", text)
        self.assertIn("/baja/ca", htmlp)
        self.assertNotIn("<img", htmlp)                    # в первом письме фото нет
        import re
        hosts = set(re.findall(r"https?://([^/\"\s<]+)", htmlp))
        self.assertEqual(hosts, {"lamalux.online"})        # ни счётчиков открытий, ни чужих ссылок

    def test_photo_from_second_step(self):
        self.con.execute("UPDATE messages SET step=2")
        m = self.con.execute("SELECT * FROM messages").fetchone()
        e = mailer.build(self.con, m, self.l)
        self.assertIn('<img src="cid:', e.get_body(preferencelist=("html",)).get_content())
        self.assertTrue(any(p.get_content_type() == "image/jpeg" for p in e.walk()))

    def test_send_with_fake_smtp_and_bounce(self):
        import smtplib
        sent = []

        class Fake:
            def __enter__(s): return s
            def __exit__(s, *a): return False
            def send_message(s, e): sent.append(e["To"])

        self.assertEqual(mailer.send(self.con, self.m["id"], "2026-12-01", smtp_factory=Fake)[0], "sent")
        self.assertEqual(sent, ["info@sol.es"])
        self.assertEqual(self.con.execute("SELECT status FROM laundries").fetchone()[0], "sent")
        add(self.con, "b", mobile="", email="no@x.es", channel="email", owner_key="no@x.es")
        flow.build_day(self.con, "2026-12-01", limit=2)
        mid = self.con.execute("SELECT id FROM messages WHERE laundry_id='b'").fetchone()[0]

        class Refuse(Fake):
            def send_message(s, e): raise smtplib.SMTPRecipientsRefused({})

        self.assertEqual(mailer.send(self.con, mid, "2026-12-01", smtp_factory=Refuse)[0], "no")
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM stoplist WHERE key='no@x.es'").fetchone()[0], 1)


class Auto(unittest.TestCase):
    def setUp(self):
        import datetime as dt
        self.dt = dt
        self.con = db.connect(":memory:")
        self.addCleanup(self.con.close)
        for i in range(4):
            add(self.con, f"w{i}", mobile=f"6000004{i:02d}", owner_key=f"6000004{i:02d}")
        add(self.con, "e0", mobile="", email="info@e0.es", channel="email", owner_key="info@e0.es")
        flow.build_day(self.con, "2026-12-01")
        self.sent = []
        self.ok = lambda con, mid, day: (self.sent.append(mid), flow.mark_sent(con, mid, day), ("sent", ""))[2]

    def tick(self, hh, mm, day=1):
        return sender.tick(self.con, self.dt.datetime(2026, 12, day, hh, mm), mail_send=self.ok, wa_send=self.ok)

    def test_off_by_default(self):
        self.assertEqual(self.tick(11, 0), [])
        self.assertEqual(sender.state(self.con, "wa")[0], "off")
        self.assertEqual(sender.state(self.con, "email")[0], "off")

    def test_waits_for_connection_and_cold_switch(self):
        import os
        from unittest import mock
        db.set_setting(self.con, "auto_wa", 1)
        db.set_setting(self.con, "auto_email", 1)
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(sender.state(self.con, "wa")[0], "wait")          # нет ключей API
            self.assertEqual(sender.state(self.con, "email")[0], "wait")       # нет ящика
            self.assertEqual(self.tick(11, 0), [])
        with mock.patch.dict(os.environ, {"WA_TOKEN": "t", "WA_PHONE_ID": "1"}):
            self.assertEqual(sender.state(self.con, "wa")[0], "wait")          # незнакомым нельзя, пока не включили
            self.assertEqual(self.tick(11, 0), [])
            db.set_setting(self.con, "wa_cold", 1)
            self.assertEqual(sender.state(self.con, "wa")[0], "on")

    def test_sends_one_at_a_time_in_hours_only(self):
        import os
        from unittest import mock
        for k in ("auto_wa", "wa_cold"):
            db.set_setting(self.con, k, 1)
        with mock.patch.dict(os.environ, {"WA_TOKEN": "t", "WA_PHONE_ID": "1"}):
            self.assertEqual(self.tick(8, 0), [])                              # рано
            self.assertEqual(self.tick(14, 30), [])                            # сиеста
            self.assertEqual(self.tick(11, 0, day=5), [])                      # суббота
            self.assertEqual(len(self.tick(10, 0)), 1)                         # одно сообщение
            self.assertEqual(self.tick(10, 5), [])                             # следующее не сразу
            gap = sender.interval_min(self.con, "wa", "2026-12-01")
            self.assertEqual(gap, sender.WORK_MIN // guard.RAMP["wa"][0])
            self.assertEqual(len(self.tick(10, gap)), 1)
            self.assertEqual(len(self.sent), 2)

    def test_stops_on_pause(self):
        import os
        from unittest import mock
        for k in ("auto_wa", "wa_cold"):
            db.set_setting(self.con, k, 1)
        db.set_setting(self.con, "month_cap_wa", 1)
        with mock.patch.dict(os.environ, {"WA_TOKEN": "t", "WA_PHONE_ID": "1"}):
            self.assertEqual(len(self.tick(10, 0)), 1)
            self.assertEqual(self.tick(17, 0), [])                             # месячный потолок: дальше не шлёт

    def test_cloud_payload_and_send(self):
        import io
        import json
        m = self.con.execute("SELECT * FROM messages WHERE channel='wa' ORDER BY id LIMIT 1").fetchone()
        l = self.con.execute("SELECT * FROM laundries WHERE id=?", (m["laundry_id"],)).fetchone()
        p = wa_cloud.payload(self.con, m, l)
        self.assertEqual(p["to"], "34" + l["mobile"])
        self.assertEqual(p["type"], "template")
        self.assertEqual(p["template"]["name"], "lamalux_mas")
        self.assertEqual(p["template"]["components"][-1]["parameters"][0]["text"], l["code"])
        self.assertEqual([x["text"] for x in p["template"]["components"][0]["parameters"]], ["Carlos", "Lavandería Sol"])
        seen = []

        def opener(req, timeout=0):
            seen.append(json.loads(req.data))
            return io.BytesIO(b'{"messages":[{"id":"wamid.1"}]}')

        self.assertEqual(wa_cloud.send(self.con, m["id"], "2026-12-01", opener=opener)[0], "sent")
        self.assertEqual(seen[0]["template"]["language"]["code"], "es_ES")
        self.assertEqual(self.con.execute("SELECT status FROM messages WHERE id=?", (m["id"],)).fetchone()[0], "sent")

    def test_test_mode_redirects_everything_to_own_contacts(self):
        for k, v in (("test_mode", 1), ("test_phone", "600 123 123"), ("test_email", "yo@mio.es")):
            db.set_setting(self.con, k, v)
        m = self.con.execute("SELECT * FROM messages WHERE channel='wa' ORDER BY id LIMIT 1").fetchone()
        l = self.con.execute("SELECT * FROM laundries WHERE id=?", (m["laundry_id"],)).fetchone()
        self.assertEqual(wa_cloud.payload(self.con, m, l)["to"], "34600123123")       # владельцу прачечной не уходит
        me = self.con.execute("SELECT * FROM messages WHERE channel='email' LIMIT 1").fetchone()
        le = self.con.execute("SELECT * FROM laundries WHERE id=?", (me["laundry_id"],)).fetchone()
        self.assertEqual(mailer.build(self.con, me, le)["To"], "yo@mio.es")
        self.assertEqual(flow.real_sends(self.con), 0)

    def test_templates_for_meta(self):
        ts = wa_cloud.templates()
        self.assertEqual(len(ts), 3 * 7)
        for t in ts:
            self.assertNotIn("{link}", t["body"])
            self.assertNotIn("{f}", t["body"])
            self.assertIn("{{1}}", t["body"])


class Page(unittest.TestCase):
    def test_site_path(self):
        self.assertEqual(page.site_path("mas", "es"), "/mas-maquinas-en-el-mismo-local/")
        self.assertEqual(page.site_path("red", "ca"), "/ca/financament/")

    def test_render_personal(self):
        l = dict(ROW, id="x", code="k7q2md")
        h = page.render(l)
        if h is None:
            self.skipTest("сайт не собран")
        self.assertIn("Preparado para <b>Lavandería Sol</b>", h)
        self.assertIn("noindex,nofollow", h)
        self.assertNotIn('rel="canonical"', h)
        self.assertIn("%28ref%20k7q2md%29", h)
        self.assertIn("sendBeacon", h)
        self.assertIn('content="Lavandería Sol: ', h)        # превью ссылки с названием прачечной


if __name__ == "__main__":
    unittest.main()
