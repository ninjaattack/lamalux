"""Сцены с НАШИМИ машинами: Soul рисует пустой интерьер анфас, мы вставляем настоящие фото LamaLux
(tools/compose_scenes.py), Kling 3 оживляет только камерой.

  python3 -I work/gen_scenes.py bg            # цены
  python3 -I work/gen_scenes.py bg --pay      # фоны
  python3 -I work/gen_scenes.py clips --pay   # видео из готовых композиций work/scenes/comp_*.jpg
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hf  # noqa: E402

OUT = Path(__file__).resolve().parent / "scenes"
IMG, VID = "higgsfield-ai/soul/standard", "kling-video/v3.0/pro/image-to-video"

EMPTY = ("Straight-on frontal view of one wall, camera at chest height, perfectly level and parallel to the wall, wide 16:9. "
         "The lower part of the wall and the floor in front of it are completely EMPTY and clear: no furniture, no machines, no appliances, "
         "nothing standing against the wall, so equipment can be placed there later. Realistic interior photography, natural color, sharp, "
         "soft even light. Absolutely no text, letters, logos, signs or numbers anywhere.")

BG = {
    "barrio": "A small modern self-service laundromat in a Spanish city, evening. Wall of white glossy subway tiles up to the ceiling, "
              "pale terrazzo floor, a slim warm LED strip along the ceiling, a narrow light oak shelf high on the wall with two small plants. "
              "Cosy and premium. " + EMPTY,
    "mediana": "A spacious modern laundromat interior in Spain, daytime. Long wall finished in light grey micro-cement, warm white ceiling light, "
               "light terrazzo floor, a large window on the far right edge letting in sunlight. Clean and calm. " + EMPTY,
    "residencia": "Laundry room of a modern student residence or design hostel in Spain. Wall painted soft sage green with light oak wood "
                  "slats on the upper part, light wooden floor, a couple of hanging plants near the ceiling, daylight. Friendly and fresh. " + EMPTY,
    "hotel": "Back-of-house laundry of a boutique hotel in Spain. White ceramic tiled wall, light grey anti-slip floor, bright clean light, "
             "a high wall shelf with neatly folded crisp white towels near the ceiling on the left. Professional and spotless. " + EMPTY,
}

MOTION = ("Very slow, smooth camera push-in toward the wall, steady, no shake, no cuts. The machines stay exactly as they are: "
          "same shape, same logos, same proportions, no morphing. Only gentle natural light shimmer on the stainless steel. Realistic.")


def bg(pay):
    OUT.mkdir(exist_ok=True)
    jobs = []
    for name, p in BG.items():
        for v in (1, 2):  # два варианта: выбираем лучший фон
            dest = OUT / f"bg_{name}_{v}.jpg"
            payload = {"prompt": p + (" Variation with slightly different light." if v == 2 else ""), "aspect_ratio": "16:9", "resolution": "1080p", "num_images": 1}
            if dest.exists():
                continue
            print(dest.name, f"≈ ${hf.estimate(IMG, payload):.3f}")
            if pay:
                jobs.append(hf.submit(IMG, payload, dest))
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda r: _w(r), [j for j in jobs if j]))


def _w(r):
    try:
        return hf.wait(r)
    except hf.Refused as e:
        print("  ✗", e)


def clips(pay, only=None):
    recs = []
    for comp in sorted(OUT.glob("comp_*.jpg")):
        name = comp.stem.replace("comp_", "")
        if only and name not in only:
            continue
        dest = OUT / f"clip_{name}.mp4"
        if dest.exists():
            continue
        payload = {"prompt": MOTION, "image_url": "https://example.com/x.jpg", "duration": 5}
        print(name, "Kling ≈ $0,71")
        if pay:
            payload["image_url"] = hf.upload(comp)
            r = hf.submit(VID, payload, dest)
            with open(hf.SPEND, "a") as fh:
                fh.write('{"model": "%s", "usd": 0.714, "note": "kling price list", "dest": "%s"}\n' % (VID, dest.name))
            if r:
                recs.append(r)
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(_w, recs))


if __name__ == "__main__":
    pay = "--pay" in sys.argv
    cmd = sys.argv[1]
    only = [a for a in sys.argv[2:] if not a.startswith("--")]
    {"bg": lambda: bg(pay), "clips": lambda: clips(pay, only)}[cmd]()
    print(f"потрачено ${hf.spent():.2f}")
