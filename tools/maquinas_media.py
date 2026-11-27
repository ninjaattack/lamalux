"""Фото для раздела «Máquinas»: только настоящие рендеры производителя (assets/machines/*.png, уже с LamaLux).

Что делает:
  1) чистит следы SimpleClean, которые остались после tools/brand_photos.py:
     - на wd_side.png на ручке люка лавадоры осталась плашка SIMPLECLEAN: кладём тёмную плашку с белым LamaLux,
       как на ручках остальных фото;
     - вокруг плашки LamaLux на dd/wd остался бледно-красный ореол от старого овала: закрашиваем его
       цветом металла вокруг (нормированное размытие без красных пикселей);
  2) режет крупные детали (люк, панель с оплатой, ручка, тамбур) из фронтальных фото;
  3) пишет WebP: <имя>-xs.webp, <имя>.webp, <имя>@2x.webp в site/assets/img/maquinas/;
  4) экраны пульта из каталога производителя (work/pdfimg/mfr/i-160, 162, 166) без чужих логотипов.

  python3 -I tools/maquinas_media.py
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
MACH = ROOT / "assets" / "machines"
MFR = ROOT / "work" / "pdfimg" / "mfr"
OUT = ROOT / "site" / "assets" / "img" / "maquinas"
LOGO_SVG = ROOT / "lamalux-site" / "assets" / "logo.svg"
TMP = ROOT / "work" / "maquinas_tmp"

# Крупные детали: (фото, квадрат в долях ширины/высоты: cx, cy, сторона в долях ширины)
DETAILS = {
    "w-puerta": ("w_front", 0.497, 0.464, 0.80),
    "w-panel": ("w_front", 0.77, 0.165, 0.50),
    "w-tirador": ("w_front", 0.33, 0.447, 0.36),
    "ds-tambor": ("ds_front", 0.51, 0.395, 0.86),
    "ds-panel": ("ds_front", 0.78, 0.10, 0.44),
    "ds-puerta": ("ds_side", 0.35, 0.40, 0.66),
    # боковые 3/4 крупнее (вместо высокой машины целиком в плитке «Calefacción/Secadora»)
    "ds-lado": ("ds_side", 0.72, 0.24, 0.56),
    "dd-lado": ("dd_side", 0.62, 0.20, 0.60),
    "wd-lado": ("wd_side", 0.32, 0.40, 0.62),
    "dd-centro": ("dd_front", 0.50, 0.475, 1.00),
    "dd-tambor": ("dd_front", 0.50, 0.215, 0.92),
    "wd-centro": ("wd_front", 0.50, 0.462, 1.00),
    "wd-lavadora": ("wd_front", 0.50, 0.70, 0.88),
}
SCREENS = {  # экран пульта: (файл каталога, обрезка или None)
    "ui-programas": ("i-160.png", (0, 0, 365, 156)),   # снизу мелкая надпись на китайском: отрезаем
    "ui-control": ("i-162.png", None),
    "ui-pago": ("i-166.png", None),
}


def logo_white(height_px):
    TMP.mkdir(parents=True, exist_ok=True)
    png = TMP / "logo_white.png"
    if not png.exists():
        svg = LOGO_SVG.read_text().replace('fill="#232ED1"', 'fill="#FFFFFF"')
        (TMP / "logo_white.svg").write_text(svg)
        subprocess.run(["magick", "-background", "none", "-density", "1600", str(TMP / "logo_white.svg"), "-trim", str(png)], check=True)
    lg = Image.open(png).convert("RGBA")
    return lg.resize((max(1, round(lg.width * height_px / lg.height)), height_px), Image.LANCZOS)


def pink(a):
    r, g, b = (a[..., i].astype(float) for i in range(3))
    return np.clip((r - np.maximum(g, b) - 1) / 14, 0, 1)


def clean_halo(im, box):
    """Бледно-красный ореол в box -> цвет металла вокруг. Плашку и знак не трогаем (они не красные)."""
    a = np.asarray(im).astype(float)
    x0, y0, x1, y1 = box
    sub = a[y0:y1, x0:x1]
    w = pink(sub)
    if w.max() == 0:
        return im, 0
    keep = (w == 0) & (sub[..., 3] > 250)
    rgb = sub[..., :3] * keep[..., None]
    k = Image.fromarray((keep * 255).astype(np.uint8))
    blur = lambda arr: np.asarray(Image.fromarray(arr.astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))).astype(float)
    num = np.stack([blur(rgb[..., i]) for i in range(3)], -1)
    den = np.asarray(k.filter(ImageFilter.GaussianBlur(9))).astype(float)[..., None] / 255
    fill = num / np.maximum(den, 1e-3)
    m = np.clip(w * 1.6, 0, 1)[..., None]
    sub[..., :3] = sub[..., :3] * (1 - m) + fill * m
    a[y0:y1, x0:x1] = sub
    return Image.fromarray(a.astype(np.uint8), "RGBA"), int((w > 0).sum())


def badge_zone(im):
    """Зона вокруг плашки LamaLux (тёмно-синие пиксели вверху): только там ищем красный ореол."""
    W, H = im.size
    a = np.asarray(im.crop((0, 0, W, int(H * 0.09)))).astype(int)
    navy = (a[..., 0] < 70) & (a[..., 1] < 70) & (a[..., 2] > a[..., 0] + 12) & (a[..., 3] > 250)
    ys, xs = np.nonzero(navy)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    mx, my = int((x1 - x0) * .35), int((y1 - y0) * 1.1)
    return max(0, x0 - mx), max(0, y0 - my), min(W, x1 + mx), min(int(H * 0.09), y1 + my)


def fix_handle(im):
    """wd_side: плашка SIMPLECLEAN на ручке люка -> тёмная плашка с белым LamaLux."""
    a = np.asarray(im).astype(int)
    X0, Y0, X1, Y1 = 150, 1700, 300, 1820
    sub = a[Y0:Y1, X0:X1]
    red = (sub[..., 0] > 150) & (sub[..., 0] - sub[..., 1] > 50) & (sub[..., 0] - sub[..., 2] > 50)
    ys, xs = np.nonzero(red)
    assert len(xs) > 20, "на wd_side не нашли плашку на ручке"
    x0, y0, x1, y1 = X0 + xs.min() - 2, Y0 + ys.min() - 2, X0 + xs.max() + 3, Y0 + ys.max() + 3
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y0, x1, y1], radius=(y1 - y0) // 2, fill=(26, 27, 33, 255))
    lg = logo_white(max(4, round((y1 - y0) * 0.5)))
    if lg.width > (x1 - x0) * 0.82:
        lg = lg.resize((round((x1 - x0) * 0.82), max(3, round(lg.height * (x1 - x0) * 0.82 / lg.width))), Image.LANCZOS)
    im.alpha_composite(lg, (x0 + (x1 - x0 - lg.width) // 2, y0 + (y1 - y0 - lg.height) // 2))
    return im, (x0, y0, x1, y1)


def _has_red_handle(im):
    a = np.asarray(im).astype(int)[1700:1820, 150:300]
    return int(((a[..., 0] > 150) & (a[..., 0] - a[..., 1] > 50) & (a[..., 0] - a[..., 2] > 50)).sum()) > 20


def cleaned(name):
    im = Image.open(MACH / f"{name}.png").convert("RGBA")
    note = []
    if name in ("ds_front", "ds_side", "dd_front", "dd_side", "wd_front", "wd_side"):  # ds: ореол найден 14.11 при втором проходе
        W, H = im.size
        im, n = clean_halo(im, badge_zone(im))
        note.append(f"ореол {n} px")
    if name == "wd_side" and _has_red_handle(im):  # 14.11: исходник assets/machines уже очищен ядром
        im, box = fix_handle(im)
        note.append(f"ручка {box}")
    return im, note


def save3(im, stem, h_base, h_xs=None):
    """xs / base / @2x по высоте; не увеличиваем больше исходника."""
    out = {}
    for suf, h in (("-xs", h_xs), ("", h_base), ("@2x", h_base * 2)):
        if not h:
            continue
        t = im.copy()
        if t.height > h:
            t = t.resize((round(t.width * h / t.height), h), Image.LANCZOS)
        t.save(OUT / f"{stem}{suf}.webp", quality=84 if suf != "-xs" else 80, method=6)
        out[suf or "base"] = t.size
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    meta = {"photos": {}, "details": {}, "screens": {}}
    full = {}
    for fam in ("w", "ds", "dd", "wd"):
        for view in ("front", "side"):
            name = f"{fam}_{view}"
            im, note = cleaned(name)
            im = im.crop(im.getbbox())
            full[name] = im
            TMP.mkdir(parents=True, exist_ok=True)
            im.save(TMP / f"{name}.png")  # чистый мастер для tools/maquinas_video.py
            sizes = save3(im, f"{fam}-{view}", 760, 220)
            meta["photos"][f"{fam}-{view}"] = {"w": sizes["base"][0], "h": sizes["base"][1], "w2": sizes["@2x"][0], "h2": sizes["@2x"][1],
                                              "xs": sizes["-xs"]}
            print(name, im.size, "->", sizes, "; ".join(note))
    for key, (src, cx, cy, side) in DETAILS.items():
        im = full[src]
        W, H = im.size
        s = round(side * W)
        x0 = min(max(0, round(cx * W - s / 2)), W - s)
        y0 = min(max(0, round(cy * H - s / 2)), H - s)
        crop = im.crop((x0, y0, x0 + s, y0 + s))
        bg = Image.new("RGBA", crop.size, (232, 234, 238, 255))  # светлая сталь под прозрачными краями
        bg.alpha_composite(crop)
        crop = bg.convert("RGB")
        sizes = save3(crop, key, 640, 160)
        meta["details"][key] = {"w": sizes["base"][0], "h": sizes["base"][1], "src": f"assets/machines/{src}.png", "box": [x0, y0, s]}
        print("деталь", key, (x0, y0, s), sizes)
    for fam in ("w", "ds", "dd", "wd"):  # плашка LamaLux: плотный кадр 2:1 вокруг знака (блок «Garantía»)
        im = full[f"{fam}_front"]
        x0, y0, x1, y1 = badge_zone(im)
        bx, by = (x0 + x1) / 2, (y0 + y1) / 2
        w = min(im.width, (x1 - x0) * 1.4)
        h = w / 2
        X0 = int(min(max(0, bx - w / 2), im.width - w)); Y0 = int(min(max(0, by - h / 2), im.height - h))
        crop = im.crop((X0, Y0, int(X0 + w), int(Y0 + h)))
        bg = Image.new("RGBA", crop.size, (232, 234, 238, 255)); bg.alpha_composite(crop)
        sizes = save3(bg.convert("RGB"), f"{fam}-placa", 300, 80)
        print("плашка", fam, (X0, Y0, int(w), int(h)), sizes)
    for key, (fn, box) in SCREENS.items():
        im = Image.open(MFR / fn).convert("RGB")
        if box:
            im = im.crop(box)
        t = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)  # мягкий апскейл для ретины
        t.save(OUT / f"{key}@2x.webp", quality=86, method=6)
        im.save(OUT / f"{key}.webp", quality=88, method=6)
        meta["screens"][key] = {"w": im.width, "h": im.height, "src": f"work/pdfimg/mfr/{fn}"}
        print("экран", key, im.size)
    (TMP / "media.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
