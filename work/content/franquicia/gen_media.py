"""Атмосфера для раздела «franquicia»: Higgsfield Soul (фото) + Kling (одно видео). Без наших машин в кадре.

  python3 -I work/content/franquicia/gen_media.py est     # только цены
  python3 -I work/content/franquicia/gen_media.py img     # фото (≈ $0,188 каждое)
  python3 -I work/content/franquicia/gen_media.py clip    # видео из local_vacio (≈ $0,714 за 5 с, пишем вручную)

Лимит раздела: $2,0. Считаем по строкам hf_spend.jsonl с "sec": "franquicia" и по dest из этого списка.
"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "work"))
import hf  # noqa: E402

OUT = Path(__file__).resolve().parent / "hf"
IMG, VID = "higgsfield-ai/soul/standard", "kling-video/v3.0/pro/image-to-video"
LIMIT = 2.0
KLING_USD = 0.714

REAL = ("Realistic documentary photography, natural colors, soft natural light, slight film grain, matte, no gloss, no HDR, "
        "no CGI look. Absolutely no text, letters, numbers, logos or signs anywhere. No washing machines, no dryers, no appliances.")
SHOTS = {
    "local_vacio": "Empty street-level commercial premises for rent in a residential neighbourhood of Valencia, Spain, seen from inside "
                   "toward the wide glass shopfront, morning sun. Bare grey concrete floor, white walls with a few plaster patches, "
                   "an aluminium ladder and a paint bucket in a corner, dust floating in the sunbeams. Through the glass: a quiet Valencian "
                   "street with old apartment buildings, iron balconies and orange trees. No people. " + REAL,
    "plano": "Top-down photo of a light wooden table: a large paper floor plan of a small shop drawn only with blue lines and no words, "
             "a yellow tape measure, a pencil, a phone, a cup of coffee, and the hands of two people pointing at the plan. "
             "Window daylight from the left. " + REAL,
    "obra": "Inside a small shop under renovation in Spain: a plumber kneeling while fitting grey PVC drain pipes and copper water pipes "
            "along a freshly plastered wall, electrical cables coming out of the ceiling, a work lamp on a tripod, dusty concrete floor, "
            "daylight from the shopfront. " + REAL,
    "medir": "A woman seen from behind measuring the width of an empty street-level shop with a long yellow tape measure, bare concrete floor, "
             "white walls, a wide glass shopfront to a quiet Valencian street with balconies, soft morning light. " + REAL,
    "llaves": "Close-up of a hand holding a set of keys in front of the glass door of a small shop at sunrise. A Valencian street with "
              "balconies is softly reflected in the glass. Shallow depth of field, warm low sun. " + REAL,
}
MOTION = ("Very slow, steady camera push-in toward the shopfront. Dust particles float in the sunbeams, the leaves of the trees outside "
          "move slightly. Nothing else changes: no people appear, no objects move, no morphing. Realistic, natural light.")


def my_spend():
    tot = 0.0
    names = {f"{k}.jpg" for k in SHOTS} | {"clip_local_vacio.mp4"}
    for ln in hf.SPEND.read_text().splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        if r.get("sec") == "franquicia" or Path(str(r.get("dest", ""))).name in names:
            tot += float(r.get("usd") or 0)
    return round(tot, 3)


def payload(name):
    return {"prompt": SHOTS[name], "aspect_ratio": "16:9", "resolution": "1080p", "num_images": 1}


def img(pay):
    OUT.mkdir(exist_ok=True)
    jobs = []
    for name in SHOTS:
        dest = OUT / f"{name}.jpg"
        if dest.exists():
            continue
        usd = hf.estimate(IMG, payload(name))
        print(f"{dest.name} ≈ ${usd:.3f}; раздел потратил ${my_spend():.3f} из ${LIMIT}")
        if pay:
            if my_spend() + usd > LIMIT:
                print("  стоп: лимит раздела"); break
            jobs.append(hf.submit(IMG, payload(name), dest))
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(_w, [j for j in jobs if j]))


def _w(r):
    try:
        return hf.wait(r)
    except hf.Refused as e:
        print("  ✗", e)


def clip(pay):
    src, dest = OUT / "local_vacio.jpg", OUT / "clip_local_vacio.mp4"
    if dest.exists() or not src.exists():
        print("нет исходника или клип уже есть"); return
    print(f"{dest.name} ≈ ${KLING_USD} (estimate Kling = 0); раздел ${my_spend():.3f} из ${LIMIT}")
    if not pay or my_spend() + KLING_USD > LIMIT:
        return
    url = hf.upload(src)
    rec = hf.submit(VID, {"prompt": MOTION, "image_url": url, "duration": 5}, dest)
    if rec:
        with open(hf.SPEND, "a") as fh:
            fh.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "model": VID, "usd": KLING_USD,
                                 "note": "kling price list", "dest": dest.name, "sec": "franquicia"}) + "\n")
        hf.wait(rec, timeout_s=1500)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "est"
    if cmd == "est":
        img(False); clip(False)
    elif cmd == "img":
        img(True)
    elif cmd == "clip":
        clip(True)
    print(f"раздел franquicia: ${my_spend():.3f} из ${LIMIT}")
