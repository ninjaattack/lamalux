"""Картинки и клипы для сайта LamaLux через Higgsfield (Soul + Kling 3).

  python3 -I work/gen_visuals.py stills          # только цены
  python3 -I work/gen_visuals.py stills --pay    # сгенерировать (кэш: повторно не платит)
  python3 -I work/gen_visuals.py clips --pay     # видео из выбранных кадров

Сцены атмосферные: машины в кадре без марок и надписей. Реальные фото машин LamaLux
на сайте свои (manufacturer photos + наш логотип), генератор их не рисует.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hf  # noqa: E402

OUT = Path(__file__).resolve().parent / "hf"
IMG = "higgsfield-ai/soul/standard"
VID = "kling-video/v3.0/pro/image-to-video"

LOOK = ("Shot on a full-frame camera, 35mm lens, natural color, realistic materials, editorial architecture "
        "photography, crisp detail. Commercial front-load washers and tumble dryers are brushed stainless steel "
        "with round glass portholes, plain unbranded fronts. Absolutely no text, no letters, no logos, no signage, "
        "no brand names, no numbers anywhere in the image.")

STILLS = {
    # первый экран: витрина лавандерии вечером, испанская улица
    "hero_storefront": "Blue hour in a narrow street in Madrid, a modern self-service laundromat seen from the sidewalk "
        "through a wide floor-to-ceiling glass storefront. Inside, a long row of stainless steel front-load washers "
        "with glowing blue-lit portholes, stacked dryers on the back wall, warm white light, light terrazzo floor, "
        "white glazed tiles. Wet cobblestones reflect the light. One person inside folding laundry, small in frame. "
        "Calm, premium, inviting. Wide composition, the storefront fills the right two thirds, dark street on the left.",
    "hero_interior": "Interior of a brand new self-service laundromat in Spain at night, symmetrical one-point perspective "
        "down the aisle. Left wall: a row of stainless steel front-load washing machines with round portholes, drums "
        "softly lit blue inside. Right wall: stacked stainless tumble dryers. Pale terrazzo floor, white tiles, "
        "a long light oak folding table in the middle, warm linear ceiling light. Empty, spotless, quiet luxury.",
    "seg_laundromat": "A woman in her thirties loading a bundle of laundry into a stainless steel front-load washer "
        "in a bright modern self-service laundromat, daytime, sunlight from the street window, terrazzo floor, "
        "row of identical washers behind her. Candid moment, she is relaxed.",
    "seg_hostel": "Laundry room of a stylish urban hostel in Barcelona, two young backpackers chatting while one takes "
        "clothes out of a stainless steel tumble dryer stacked on top of a washer, colorful backpacks on a bench, "
        "plants, white tiles, warm daylight.",
    "seg_residence": "Laundry room in a modern student residence in Spain, a university student sitting on a bench "
        "with a laptop waiting next to a row of stainless steel front-load washers with round portholes, bright, "
        "clean, light wood and white surfaces, evening light.",
    "seg_hotel": "Back-of-house laundry of a boutique hotel on the Spanish coast, a housekeeper in a light grey uniform "
        "folding crisp white towels on a steel table, large stainless steel industrial washer and dryer behind her, "
        "stacks of white linen, soft daylight, very clean.",
    "owner_phone": "Close-up over the shoulder of a laundromat owner in his forties holding a smartphone in his hand, "
        "the screen is blank and glowing softly, blurred background of a row of stainless steel washers with blue-lit "
        "portholes in a modern laundromat at night. Shallow depth of field, the phone screen shows nothing readable.",
    "porthole_macro": "Extreme close-up of a stainless steel commercial washing machine porthole door, thick round glass, "
        "white towels tumbling in water behind the glass, cool blue interior light, chrome door ring with fine "
        "brushed texture, dark background. Product photography, dramatic but clean.",
}

CLIPS = {  # name: (кадр, движение)
    "hero_storefront": ("hero_storefront", "Very slow cinematic dolly forward toward the laundromat storefront. Inside, "
                        "the washer drums turn slowly, a person folds a towel. Light rain glistens on the street. "
                        "Camera steady, no cuts, no zoom jumps, realistic."),
    "hero_interior": ("hero_interior", "Slow steady push-in down the aisle of the laundromat. The washer drums rotate "
                      "slowly behind the glass portholes, laundry tumbling. Calm, smooth, no camera shake."),
    "porthole_macro": ("porthole_macro", "The washer drum rotates slowly, white towels tumble in water behind the glass. "
                       "Camera locked, subtle light shimmer. Seamless calm motion."),
}


def stills(pay: bool):
    jobs = []
    for name, p in STILLS.items():
        dest = OUT / f"{name}.jpg"
        payload = {"prompt": f"{p} {LOOK}", "aspect_ratio": "16:9", "resolution": "1080p", "num_images": 1}
        if dest.exists():
            print(name, "есть"); continue
        print(name, f"≈ ${hf.estimate(IMG, payload):.3f}")
        if pay:
            jobs.append((payload, dest))
    if pay and jobs:
        recs = [hf.submit(IMG, p, d) for p, d in jobs]
        with ThreadPoolExecutor(6) as ex:
            for r in ex.map(lambda r: _safe_wait(r), [r for r in recs if r]):
                pass


def _safe_wait(rec):
    try:
        return hf.wait(rec)
    except hf.Refused as e:
        print("  ✗", e)


def clips(pay: bool, only=None):
    recs = []
    for name, (src, motion) in CLIPS.items():
        if only and name not in only:
            continue
        dest = OUT / f"clip_{name}.mp4"
        if dest.exists():
            print(name, "есть"); continue
        if not (OUT / f"{src}.jpg").exists():
            print(name, "нет кадра", src); continue
        payload = {"prompt": motion, "image_url": "https://example.com/x.jpg", "duration": 5}
        print(name, f"оценка ${hf.estimate(VID, payload):.3f} (по прайсу ≈ $0,71)")
        if pay:
            payload["image_url"] = hf.upload(OUT / f"{src}.jpg")
            r = hf.submit(VID, payload, dest)
            # оценка Kling в API = 0, считаем по прайсу 30.10
            with open(hf.SPEND, "a") as fh:
                fh.write('{"model": "%s", "usd": 0.714, "note": "kling price list", "dest": "%s"}\n' % (VID, dest.name))
            if r:
                recs.append(r)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(_safe_wait, recs))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    pay = "--pay" in sys.argv
    cmd = sys.argv[1] if len(sys.argv) > 1 else "stills"
    only = [a for a in sys.argv[2:] if not a.startswith("--")]
    {"stills": lambda: stills(pay), "clips": lambda: clips(pay, only)}[cmd]()
    print(f"потрачено ${hf.spent():.2f}")
