"""Сцены с настоящими машинами LamaLux: фото производителя с нашим логотипом вставляются в пустые интерьеры (Higgsfield Soul).

Масштаб: px на метр стены (по высоте стены и двери в кадре), машины по реальным мм из specs.
Тень на полу и на стене, лёгкая подгонка цвета под свет сцены, края с «чужими» машинами обрезаем.

  python3 -I tools/compose_scenes.py      # -> work/scenes/comp_<сцена>.jpg (1920×1080)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import specs as S  # noqa: E402

SC = ROOT / "work" / "scenes"
M = ROOT / "assets" / "machines"
PHOTO = {"W": "w_front", "DS": "ds_front", "DD": "dd_front", "WD": "wd_front"}

# сцена: фон, рамка обрезки (в пикселях фона 2048×1152), линия пола, px на метр, центр ряда, машины (модель, кол-во)
SCENES = {
    "barrio": {"bg": "bg_barrio_2", "crop": (40, 125, 1600, 1002), "floor": 905, "ppm": 225, "cx": 900,
               "row": [("LX13-W", 3), ("LX13-DD", 2)]},
    "mediana": {"bg": "bg_mediana_1", "crop": (120, 160, 1880, 1150), "floor": 830, "ppm": 190, "cx": 1000,
                "row": [("LX13-W", 4), ("LX22-W", 1), ("LX16-DD", 3)]},
    "residencia": {"bg": "bg_mediana_2", "crop": (270, 110, 1930, 1044), "floor": 864, "ppm": 235, "cx": 1080,
                   "row": [("LX13-WD", 3)]},
    # первый экран: ряд справа, слева пустая стена под заголовок
    "hero": {"bg": "bg_mediana_1", "crop": (0, 0, 2048, 1152), "floor": 830, "ppm": 200, "cx": 1395,
             "row": [("LX13-W", 3), ("LX22-W", 1), ("LX16-DD", 2)],
             "patch": [((640, 640, 830, 900), (405, 640))]},  # закрыть чужую белую тумбу куском стены рядом
    "hotel": {"bg": "bg_hotel_1", "crop": (220, 90, 1780, 967), "floor": 865, "ppm": 240, "cx": 1060,
              "row": [("LX22-W", 2), ("LX27-DS", 2)]},
}


def model_dims(model):
    cat = {"W": "w", "DS": "ds", "DD": "dd", "WD": "wd"}[model.split("-")[1]]
    i = S.models(cat).index(model)
    w, d, h = S.dims(cat, i)
    return model.split("-")[1], w, h


_cache = {}


def machine(kind, h_px):
    key = (kind, h_px)
    if key not in _cache:
        im = Image.open(M / f"{PHOTO[kind]}.png").convert("RGBA")
        im = im.crop(im.getbbox())
        w = round(im.width * h_px / im.height)
        _cache[key] = im.resize((w, h_px), Image.LANCZOS)
    return _cache[key]


def grade(m, tint, k=0.45, bright=0.86):
    """Подогнать машину под свет сцены: оттенок фона, меньше яркости и контраста, свет сверху (низ темнее)."""
    a = np.asarray(m).astype(float)
    rgb = a[..., :3]
    rgb = 128 + (rgb - 128) * 0.9                      # студийный контраст мягче
    rgb = rgb * bright
    rgb = rgb * (1 - k) + rgb * tint[None, None, :] * k
    h = rgb.shape[0]
    rgb = rgb * np.linspace(1.04, 0.80, h)[:, None, None]  # свет с потолка
    a[..., :3] = np.clip(rgb, 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def compose(name, s):
    bg = Image.open(SC / f"{s['bg']}.jpg").convert("RGB")
    for box, xy in s.get("patch", []):
        bg.paste(bg.crop(box), xy)
    W, H = bg.size
    canvas = bg.convert("RGBA")
    arr = np.asarray(bg).astype(float)
    band = arr[max(0, s["floor"] - 300):s["floor"], :, :].reshape(-1, 3).mean(0)
    tint = band / band.mean()
    # раскладка ряда по реальной ширине + 30 мм зазор
    items = []
    for model, n in s["row"]:
        kind, wmm, hmm = model_dims(model)
        for _ in range(n):
            items.append((kind, wmm, hmm))
    gap = 0.03 * s["ppm"]
    imgs = [grade(machine(k, round(h / 1000 * s["ppm"])), tint) for k, w, h in items]
    total = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
    x = s["cx"] - total / 2
    base = s["floor"] + 10  # стоят чуть впереди стены
    shadow = Image.new("L", (W, H), 0)
    wallsh = Image.new("L", (W, H), 0)
    places = []
    for im in imgs:
        px, py = int(round(x)), int(base - im.height)
        places.append((im, px, py))
        a = im.split()[3]
        # тень на стене: силуэт, сдвинутый вбок и размытый
        wallsh.paste(a.point(lambda v: int(v * 0.32)), (px + int(0.06 * s["ppm"]), py - int(0.02 * s["ppm"])), a)
        # контактная тень на полу
        from PIL import ImageDraw
        d = ImageDraw.Draw(shadow)
        d.ellipse([px - 8, base - 12, px + im.width + 8, base + 16], fill=190)
        x += im.width + gap
    wallsh = wallsh.filter(ImageFilter.GaussianBlur(26))
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    dark = Image.new("RGBA", (W, H), (20, 18, 16, 255))
    canvas = Image.composite(dark, canvas, wallsh.point(lambda v: int(v * 0.55)))
    canvas = Image.composite(dark, canvas, shadow.point(lambda v: int(v * 0.6)))
    # отражение в глянцевом полу: перевёрнутая машина, слабая и размытая, гаснет вниз
    refl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for im, px, py in places:
        r = im.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, im.width, int(im.height * 0.35)))
        al = np.asarray(r.split()[3]).astype(float) * np.linspace(0.16, 0, r.height)[:, None]
        r.putalpha(Image.fromarray(al.astype(np.uint8)))
        refl.alpha_composite(r, (px, base + 4))
    canvas.alpha_composite(refl.filter(ImageFilter.GaussianBlur(3)))
    for im, px, py in places:
        canvas.alpha_composite(im, (px, py))
    out = canvas.convert("RGB").crop(s["crop"]).resize((1920, 1080), Image.LANCZOS)
    # общее зерно и микроразмытие, чтобы вставка и фон были одной фотографией
    a = np.asarray(out).astype(float)
    a += np.random.default_rng(3).normal(0, 2.2, a.shape)
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.35))
    dst = SC / f"comp_{name}.jpg"
    out.save(dst, quality=93)
    print(name, len(items), "машин", dst.name)


if __name__ == "__main__":
    only = sys.argv[1:]
    for n, s in SCENES.items():
        if not only or n in only:
            compose(n, s)
