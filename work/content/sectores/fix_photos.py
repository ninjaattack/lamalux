"""Правки сгенерированных фото без новых трат: кадрирование (машины в кадре, текст на плакате)
и размытие мелких логотипов/надписей. Пишет work/content/sectores/hf/fixed/sx_<slug>.jpg,
gen_sx.py webp берёт исправленную версию, если она есть.

  python3 -I work/content/sectores/fix_photos.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
RAW = HERE / "hf"
FIX = RAW / "fixed"

# доли кадра: (left, top, right, bottom); у вертикали 3:4 квадратные доли сохраняют пропорцию
CROP = {
    "hoteles": (0.09, 0.09, 1.0, 1.0),            # машина у левого края коридора
    "guarderias-y-escuelas-infantiles": (0.0, 0.36, 1.0, 1.0),  # плакат с надписью
    "residencias-de-mayores-det": (0.34, 0.30, 1.0, 1.0),      # иллюминатор стиральной машины слева сверху
    "comunidades-de-vecinos-det": (0.27, 0.25, 1.0, 1.0),      # прибор в левом верхнем углу
    "tintorerias-det": (0.12, 0.26, 0.86, 1.0),                # вывеска с надписью сверху
}
# размытие (центр x, центр y в пикселях оригинала 1536×2048, радиус)
BLUR = {
    "clubes-deportivos": [(218, 642, 34), (365, 643, 36), (464, 655, 34), (587, 643, 36), (782, 741, 34), (898, 732, 36),
                          (1033, 736, 34), (1137, 744, 36), (1358, 761, 36), (575, 1500, 60)],
    "restaurantes-y-catering": [(845, 1024, 160), (333, 538, 95), (105, 258, 55)],  # tarjetas con texto
}


def blur_spots(im, spots):
    out = im.copy()
    for x, y, r in spots:
        box = (x - r, y - r, x + r, y + r)
        patch = im.crop(box).filter(ImageFilter.GaussianBlur(r / 2.2))
        mask = Image.new("L", patch.size, 0)
        ImageDraw.Draw(mask).ellipse((0, 0, patch.size[0] - 1, patch.size[1] - 1), fill=255)
        out.paste(patch, box[:2], mask.filter(ImageFilter.GaussianBlur(r / 5)))
    return out


def main():
    FIX.mkdir(exist_ok=True)
    for slug in set(CROP) | set(BLUR):
        im = Image.open(RAW / f"sx_{slug}.jpg").convert("RGB")
        if slug in BLUR:
            im = blur_spots(im, BLUR[slug])
        if slug in CROP:
            l, t, r, b = CROP[slug]
            W, H = im.size
            im = im.crop((round(l * W), round(t * H), round(r * W), round(b * H)))
        im.save(FIX / f"sx_{slug}.jpg", quality=92)
        print(slug, im.size)


if __name__ == "__main__":
    main()
