import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from base import google, merge, osm  # noqa: E402
from base.common import is_mobile, norm_phone  # noqa: E402
from base.segments import SEG_CHAIN, SEG_COLADA, SEG_INDEP, classify  # noqa: E402


class Phones(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(norm_phone("+34 613 85 66 75"), "+34613856675")
        self.assertEqual(norm_phone("0034 963 123 456"), "+34963123456")
        self.assertEqual(norm_phone("963123456"), "+34963123456")
        self.assertEqual(norm_phone("34613856675"), "+34613856675")
        self.assertEqual(norm_phone("963 12 34 56; 613 85 66 75"), "+34963123456")
        self.assertEqual(norm_phone("+33 1 23 45 67 89"), "+33123456789")
        self.assertEqual(norm_phone("12345"), "")
        self.assertEqual(norm_phone(""), "")

    def test_mobile(self):
        self.assertTrue(is_mobile("+34613856675"))
        self.assertTrue(is_mobile("+34712345678"))
        self.assertFalse(is_mobile("+34963123456"))
        self.assertFalse(is_mobile(""))


class Classify(unittest.TestCase):
    def test_chains(self):
        self.assertEqual(classify("LaColada Ruzafa")[:2], ("La Colada / Colada Express", SEG_COLADA))
        self.assertEqual(classify("CE Colada Exprés")[1], SEG_COLADA)
        self.assertEqual(classify("Lavandería Speed Queen")[:2], ("Speed Queen", SEG_CHAIN))
        self.assertEqual(classify("La Wash Gràcia")[0], "La Wash")

    def test_other_kinds(self):
        self.assertEqual(classify("Tintorería Pressto")[2], "dry")
        self.assertEqual(classify("Lavandería Mari", self_service="no")[2], "dry")
        self.assertEqual(classify("LamaLux Valencia")[2], "own")
        c, seg, kind = classify("Lavandería autoservicio El Barrio")
        self.assertEqual((c, seg, kind), ("", SEG_INDEP, "self"))
        self.assertEqual(classify("Lavandería Mari")[2], "unknown")
        self.assertEqual(classify("Lavomatica Pepe")[0], "")      # целые слова, не «lavomatic»


class Osm(unittest.TestCase):
    def test_row(self):
        r = osm.to_row({"type": "way", "id": 5, "center": {"lat": 39.47, "lon": -0.37}, "tags": {
            "shop": "laundry", "name": "Lavandería Sol", "self_service": "yes", "phone": "+34 600 11 22 33",
            "addr:street": "Calle Mayor", "addr:housenumber": "3", "addr:city": "Valencia",
            "contact:email": "sol@example.es"}})
        self.assertEqual(r["key"], "osm:way/5")
        self.assertEqual(r["phone"], "+34600112233")
        self.assertEqual(r["address"], "Calle Mayor 3, Valencia")
        self.assertEqual(r["email"], "sol@example.es")
        self.assertEqual((r["lat"], r["kind"]), (39.47, "self"))


def place(i, lat, lon, name="Lav", phone=""):
    return {"id": f"p{i}", "displayName": {"text": name}, "location": {"latitude": lat, "longitude": lon},
            "internationalPhoneNumber": phone, "formattedAddress": "x",
            "addressComponents": [{"types": ["locality"], "longText": "Valencia"}]}


class FakeGoogle:
    """Отдаёт места, попавшие в прямоугольник запроса, страницами по 20 (как Google: максимум 60)."""

    def __init__(self, places):
        self.places, self.bodies = places, []

    def __call__(self, body):
        self.bodies.append(body)
        r = body["locationRestriction"]["rectangle"]
        s, w = r["low"]["latitude"], r["low"]["longitude"]
        n, e = r["high"]["latitude"], r["high"]["longitude"]
        inside = [p for p in self.places if s <= p["location"]["latitude"] < n and w <= p["location"]["longitude"] < e]
        start = int(body.get("pageToken") or 0)
        page = inside[start:start + 20]
        nxt = start + 20
        return {"places": page, **({"nextPageToken": str(nxt)} if nxt < min(len(inside), 60) else {})}


class Cover(unittest.TestCase):
    def test_splits_dense_area_and_finds_all(self):
        # 150 мест в «городе» 0,1°×0,1° + 5 разбросанных: одним запросом больше 60 не взять
        dense = [place(i, 39.40 + (i % 15) * 0.006, -0.40 + (i // 15) * 0.009) for i in range(150)]
        sparse = [place(1000 + i, 37.0 + i, -5.0 + i * 0.5) for i in range(5)]
        fake = FakeGoogle(dense + sparse)
        s = google.Searcher(transport=fake, max_requests=10_000, min_side=0.001)
        found = s.cover(google.start_rects("mainland"))
        self.assertEqual(len(found), 155)
        self.assertTrue(all(b["includedType"] == "laundry" for b in fake.bodies))

    def test_budget_stops_and_cache_resumes(self):
        dense = [place(i, 39.40 + (i % 15) * 0.006, -0.40 + (i // 15) * 0.009) for i in range(150)]
        fake = FakeGoogle(dense)
        with tempfile.TemporaryDirectory() as d:
            quiet = lambda *_: None   # noqa: E731
            s = google.Searcher(cache_dir=Path(d), max_requests=5, transport=fake, log=quiet)
            first = s.cover(google.start_rects("mainland"))
            self.assertEqual((s.paid, len(fake.bodies)), (5, 5))
            s2 = google.Searcher(cache_dir=Path(d), max_requests=10_000, transport=fake, log=quiet)
            full = s2.cover(google.start_rects("mainland"))
            self.assertLess(len(first), 150)
            self.assertEqual(len(full), 150)
            self.assertEqual(len(fake.bodies), 5 + s2.paid)      # оплаченное в 1-м прогоне не повторяли
            s3 = google.Searcher(cache_dir=Path(d), max_requests=0, transport=fake, log=quiet)
            self.assertEqual(len(s3.cover(google.start_rects("mainland"))), 150)   # всё из кэша, 0 запросов
            self.assertEqual(s3.paid, 0)


class Merge(unittest.TestCase):
    def test_merge_by_phone_and_distance(self):
        g = [google.to_row(place(1, 39.47, -0.37, "Lavandería Sol", "+34 600 11 22 33")),
             google.to_row(place(2, 39.48, -0.36, "Speed Queen Ruzafa"))]
        o = [osm.to_row({"type": "node", "id": 1, "lat": 39.474, "lon": -0.372,
                         "tags": {"name": "Sun", "phone": "600112233", "email": "a@b.es"}}),     # тот же телефон, ~400 м
             osm.to_row({"type": "node", "id": 2, "lat": 39.4802, "lon": -0.3601,
                         "tags": {"name": "Lavandería Speed Queen"}}),                           # рядом, то же слово
             osm.to_row({"type": "node", "id": 3, "lat": 39.4803, "lon": -0.3602,
                         "tags": {"name": "Tintorería Pepe"}}),                                  # рядом, другое
             osm.to_row({"type": "node", "id": 4, "lat": 41.0, "lon": 2.0,
                         "tags": {"name": "Lav. autoservicio Nova", "self_service": "yes"}})]
        rows = merge.merge(g, o)
        self.assertEqual(len(rows), 4)
        sol = next(r for r in rows if r["google_id"] == "p1")
        self.assertEqual((sol["sources"], sol["email"], sol["mobile"]), ("google+osm", "a@b.es", "да"))
        sq = next(r for r in rows if r["google_id"] == "p2")
        self.assertEqual(sq["osm_id"], "node/2")
        t = merge.targets(rows)
        self.assertNotIn("Tintorería Pepe", [r["name"] for r in t])

    def test_province(self):
        from base import province
        rows = [osm.to_row({"type": "node", "id": 1, "lat": 39.47, "lon": -0.37,
                            "tags": {"name": "A", "addr:postcode": "46004"}}),
                osm.to_row({"type": "node", "id": 2, "lat": 39.50, "lon": -0.40, "tags": {"name": "B"}}),
                osm.to_row({"type": "node", "id": 3, "lat": 42.36, "lon": 1.69,
                            "tags": {"name": "C", "addr:city": "25724"}}),
                osm.to_row({"type": "node", "id": 4, "lat": 43.0, "lon": -6.0, "tags": {"name": "D"}})]
        province.fill(rows)
        self.assertEqual([r["province"] for r in rows], ["Valencia", "Valencia", "Lleida", ""])
        self.assertEqual((rows[2]["city"], rows[2]["postcode"]), ("", "25724"))

    def test_shared_phone_is_chain(self):
        g = [google.to_row(place(i, 39.4 + i * 0.1, -0.4, f"Lavandería Punto {i}", "+34 666 24 24 60")) for i in range(3)]
        g.append(google.to_row(place(9, 41.0, 2.0, "Lavandería Sola", "+34 600 00 00 01")))
        rows = merge.merge(g)
        shared = [r for r in rows if r["note"]]
        self.assertEqual(len(shared), 3)
        self.assertTrue(all(r["segment"] == SEG_CHAIN and r["chain"] for r in shared))
        self.assertEqual(next(r for r in rows if r["google_id"] == "p9")["note"], "")

    def test_review_merge_regressions(self):
        # 1) один номер сети в разных городах не склеивает точки и не переносит почту
        g = [google.to_row(place(1, 40.41, -3.70, "La Wash Centro", "+34 666 24 24 60"))]
        ov = [dict(google.to_row(place(10 + i, 41.0 + i, 2.0, f"La Wash {i}", "+34 666 24 24 60")),
                   key=f"ov:{i}", sources="overture", google_id="", email=f"e{i}@x.es") for i in range(5)]
        rows = merge.merge(g, ov)
        self.assertEqual(len(rows), 6)
        self.assertEqual(rows[0]["email"], "")
        # 2) сеть пришла из второго источника → и сегмент сети
        g2 = [google.to_row(place(2, 39.47, -0.37, "Lavandería Ruzafa"))]
        o2 = [osm.to_row({"type": "node", "id": 5, "lat": 39.4701, "lon": -0.3701,
                          "tags": {"name": "LaColada Ruzafa", "self_service": "yes"}})]
        r2 = merge.merge(g2, o2)
        self.assertEqual((len(r2), r2[0]["chain"], r2[0]["segment"]), (1, "La Colada / Colada Express", SEG_COLADA))
        # 3) почта в нижнем регистре
        o3 = [osm.to_row({"type": "node", "id": 6, "lat": 40, "lon": -4, "tags": {"name": "Lav", "email": "Info@Lav.ES"}})]
        self.assertEqual(merge.merge(o3)[0]["email"], "info@lav.es")

    def test_google_outside_spain_dropped(self):
        p = place(1, 43.6, 1.44, "Laverie Toulouse")
        p["addressComponents"].append({"types": ["country", "political"], "shortText": "FR", "longText": "France"})
        self.assertFalse(google.in_spain(p))
        self.assertTrue(google.in_spain(place(2, 40, -3)))

    def test_stale_page_token_retried(self):
        import urllib.error
        dense = [place(i, 39.40 + (i % 15) * 0.006, -0.40 + (i // 15) * 0.009) for i in range(150)]
        fake = FakeGoogle(dense)
        state = {"fail_once": True}

        def flaky(body):
            if body.get("pageToken") and state["fail_once"]:
                state["fail_once"] = False
                raise urllib.error.HTTPError("u", 400, "INVALID_ARGUMENT", {}, None)
            return fake(body)
        with tempfile.TemporaryDirectory() as d:
            s = google.Searcher(cache_dir=Path(d), max_requests=10_000, transport=flaky, log=lambda *_: None)
            self.assertEqual(len(s.cover(google.start_rects("mainland"))), 150)

    def test_not_laundry(self):
        self.assertEqual(classify("Día y Noche Lavandería Autoservicio")[2], "self")
        self.assertEqual(classify("Lavandería Autoservicio y Tintorería Ana")[2], "self")
        self.assertEqual(classify("Tintorería Ana", self_service="yes")[2], "self")
        self.assertEqual(classify("DIA Manises")[2], "other")
        self.assertEqual(classify("Supermercados Dia")[2], "other")
        self.assertEqual(classify("Lavandería Buen Día")[2], "unknown")
        self.assertEqual(classify("HappyLaundry Oviedo")[0], "Happy Laundry")
        self.assertEqual(classify("Tucolada Almazora")[1], SEG_COLADA)

    def test_csv_excel_friendly(self):
        rows = [google.to_row(place(1, 39.47, -0.37, "Lavandería; Sol"))]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.csv"
            merge.write_csv(rows, p)
            self.assertTrue(p.read_bytes().startswith(b"\xef\xbb\xbf"))
            back = list(csv.DictReader(p.open(encoding="utf-8-sig"), delimiter=";"))
            self.assertEqual(back[0]["name"], "Lavandería; Sol")


class Overture(unittest.TestCase):
    P = {"id": "ov1", "name": "Lavandería Ola", "brand": None, "cat": "laundromat", "basic_category": "laundromat",
         "operating_status": "open", "websites": ["https://ola.es"], "emails": ["Hola@Ola.es"],
         "socials": ["https://www.facebook.com/ola", "https://www.instagram.com/ola_lav"],
         "phones": ["+34 963 00 00 00"], "lat": 39.47, "lon": -0.37,
         "addresses": [{"freeform": "C/ Sol 1", "locality": "Valencia", "postcode": "46001", "country": "ES"}]}

    def test_row(self):
        from base import overture
        r = overture.to_row(self.P)
        self.assertEqual((r["kind"], r["phone"], r["email"], r["city"]), ("self", "+34963000000", "hola@ola.es", "Valencia"))
        self.assertEqual(r["instagram"], "https://www.instagram.com/ola_lav")
        dry = overture.to_row(dict(self.P, name="Tinte Rápido", cat="dry_cleaning", basic_category="dry_cleaning"))
        self.assertEqual(dry["kind"], "dry")
        closed = overture.to_row(dict(self.P, operating_status="permanently_closed"))
        self.assertEqual(merge.targets([closed]), [])

    def test_tiles_cover_boxes(self):
        from base import overture
        t = overture.tiles(2.0)
        self.assertEqual(len(t), len(set(t)))
        for a, b, c, d in overture.BOXES:
            area = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in t if x1 >= a and x2 <= c and y1 >= b and y2 <= d)
            self.assertAlmostEqual(area, (c - a) * (d - b), places=6)

    def test_three_sources(self):
        from base import overture
        g = [google.to_row(place(1, 39.47, -0.37, "Lavandería Ola"))]                  # без телефона
        ov = [overture.to_row(self.P)]                                                    # тот же, с телефоном
        om = [osm.to_row({"type": "node", "id": 9, "lat": 39.4701, "lon": -0.3701,
                          "tags": {"name": "Ola", "phone": "963000000"}})]                # тот же по телефону
        rows = merge.merge(g, ov, om)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["sources"], "google+overture+osm")
        self.assertEqual((rows[0]["phone"], rows[0]["osm_id"], rows[0]["province"]), ("+34963000000", "node/9", "Valencia"))


class Sites(unittest.TestCase):
    PAGE = """<html><a href="/contacto">Contacto</a><a href="https://other.com/contact">x</a>
      <a href="mailto:info%40lavaola.es">mail</a> logo@2x.png  juan.perez@gmail.com
      <a href="https://www.instagram.com/lavaola/">ig</a> <a href="https://wa.me/34613000000">wa</a></html>"""

    def test_extract(self):
        from base import sites
        d = sites.extract(self.PAGE, "https://lavaola.es/")
        self.assertEqual(d["emails"], ["info@lavaola.es", "juan.perez@gmail.com"])
        self.assertEqual(d["contact_links"], ["https://lavaola.es/contacto"])
        self.assertEqual((d["instagram"], d["whatsapp"]), (["lavaola"], ["34613000000"]))

    def test_pick_email(self):
        from base import sites
        self.assertEqual(sites.pick_email(["juan@gmail.com", "ventas@lavaola.es"], "https://www.lavaola.es"),
                         "ventas@lavaola.es")
        self.assertEqual(sites.pick_email(["x@gmail.com", "info@gmail.com"], "lavaola.es"), "info@gmail.com")
        self.assertEqual(sites.pick_email([], "lavaola.es"), "")

    def test_social_as_site(self):
        from base import sites
        r = sites.scan("https://www.instagram.com/lavaola/")
        self.assertEqual((r["instagram"], r["error"]), ("https://www.instagram.com/lavaola/", "соцсеть вместо сайта"))


if __name__ == "__main__":
    unittest.main()
