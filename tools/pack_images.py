"""Картинки паков из НАСТОЯЩИХ фото машин: ряд в реальном масштабе на студийном фоне, тень и отражение.
Без сгенерированных интерьеров (владелец 13.11: «стремота»).

  python3 -I tools/pack_images.py   # -> site/assets/img/pack_<ключ>-{960,1600}.webp
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import specs as S  # noqa: E402

OUT = ROOT / "site" / "assets" / "img"
PHOTO = {"W": "w_front", "DS": "ds_front", "DD": "dd_front", "WD": "wd_front"}
PACKS = {
    "pequena": [(3, "LX13-W"), (2, "LX13-DD")],
    "mediana": [(4, "LX13-W"), (1, "LX22-W"), (3, "LX16-DD")],
    "alojamiento": [(3, "LX13-WD")],
    "hotel": [(2, "LX22-W"), (2, "LX27-DS")],
    "tintoreria": [(1, "LX16-W"), (1, "LX22-W"), (1, "LX22-DS")],
}
W, H = 1600, 900


def dims(model):
    kind = model.split("-")[1]
    cat = {"W": "w", "DS": "ds", "DD": "dd", "WD": "wd"}[kind]
    w, d, h = S.dims(cat, S.models(cat).index(model))
    return kind, w, h


def background():
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(-1, 1, W)[None, :]
    top, bot = np.array([246, 247, 249]), np.array([222, 225, 231])
    base = top[None, None, :] * (1 - y[..., None]) + bot[None, None, :] * y[..., None]
    glow = np.exp(-((x * 1.1) ** 2 + ((y - 0.45) * 2.2) ** 2))[..., None] * 14  # мягкий свет за машинами
    img = np.clip(base + glow, 0, 255)
    floor = int(H * 0.8)
    img[floor:] *= 0.985
    return Image.fromarray(img.astype(np.uint8)).convert("RGBA"), floor


def render(key, items):
    bg, floor = background()
    row = []
    for n, model in items:
        kind, wmm, hmm = dims(model)
        row += [(kind, wmm, hmm)] * n
    total_mm = sum(w for _, w, _ in row) + 40 * (len(row) - 1)
    tall = max(h for _, _, h in row)
    s = min(0.66 * H / tall, 0.86 * W / total_mm)  # px на мм
    gap = 40 * s
    sized = []
    for kind, wmm, hmm in row:
        im = Image.open(ROOT / "assets" / "machines" / f"{PHOTO[kind]}.png").convert("RGBA")
        im = im.crop(im.getbbox()); h = round(hmm * s)
        sized.append(im.resize((round(im.width * h / im.height), h), Image.LANCZOS))
    x = (W - (sum(i.width for i in sized) + gap * (len(sized) - 1))) / 2  # центр по фактической ширине фото
    sh = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(sh)
    layers = []
    for im in sized:
        w, h = im.size
        px, py = int(x), floor - h
        layers.append((im, px, py))
        d.ellipse([px - 10, floor - 10, px + w + 10, floor + 16], fill=170)
        x += w + gap
    bg = Image.composite(Image.new("RGBA", (W, H), (30, 34, 52, 255)), bg, sh.filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * 0.45)))
    refl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for im, px, py in layers:
        r = im.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, im.width, int(im.height * 0.3)))
        al = (np.asarray(r.split()[3]).astype(float) * np.linspace(0.18, 0, r.height)[:, None]).astype(np.uint8)
        r.putalpha(Image.fromarray(al)); refl.alpha_composite(r, (px, floor + 3))
    bg.alpha_composite(refl.filter(ImageFilter.GaussianBlur(2)))
    for im, px, py in layers:
        bg.alpha_composite(im, (px, py))
    img = bg.convert("RGB")
    for w in (960, 1600):
        t = img.copy(); t.thumbnail((w, w)); t.save(OUT / f"pack_{key}-{w}.webp", quality=84, method=6)
    print(key, len(row), "машин")


if __name__ == "__main__":
    for k, v in PACKS.items():
        render(k, v)
