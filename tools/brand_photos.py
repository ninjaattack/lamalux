"""Фото машин производителя -> фото LamaLux: убираем знак SimpleClean, ставим плашку LamaLux.

На машине два знака производителя:
  1) красный рельефный овал вверху слева (на всех машинах);
  2) чёрная плашка с красной надписью между барабанами (у колонн DD и WD).
Красные детали монетоприёмников не трогаем: это механика, не бренд.

Как: место знака заливаем гладкой моделью панели (квадратичная поверхность по кольцу вокруг
знака + шум той же силы, что у металла), сверху кладём тёмную плашку с белым знаком LamaLux,
как на прежних машинах LamaLux. На фото в три четверти плашка сжимается и наклоняется так же,
как исходный овал (по моментам красных пикселей).

  python3 -I tools/brand_photos.py            # все 8 фото -> assets/machines/*.png (+ превью)
"""
import subprocess
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "manufacturer" / "Фото машин и каталог от производителя"
OUT = ROOT / "assets" / "machines"
LOGO_SVG = ROOT / "lamalux-site" / "assets" / "logo.svg"

PHOTOS = {  # выходное имя: файл производителя
    "w_front": "W/fw-正.png", "w_side": "W/fw-CE.png",
    "ds_front": "DS/DS-ZHENG.png", "ds_side": "DS/DS-CEpsd.png",
    "dd_front": "DD/DD-ZHNEG.png", "dd_side": "DD/DD-CE.png",
    "wd_front": "WD/FWDD-ZHENG.png", "wd_side": "WD/FWDD-CE.png",
}
BADGE = (22, 26, 52)  # тёмно-синяя плашка, как на прежних машинах LamaLux


def logo_white(height_px: int) -> Image.Image:
    """Белый знак LamaLux нужной высоты (RGBA), из SVG через ImageMagick."""
    tmp = OUT / "_logo_white.png"
    if not tmp.exists():
        svg = LOGO_SVG.read_text().replace('fill="#232ED1"', 'fill="#FFFFFF"')
        tsvg = OUT / "_logo_white.svg"
        tsvg.write_text(svg)
        subprocess.run(["magick", "-background", "none", "-density", "1600", str(tsvg), "-trim", str(tmp)], check=True)
        tsvg.unlink()
    lg = Image.open(tmp).convert("RGBA")
    w = round(lg.width * height_px / lg.height)
    return lg.resize((w, height_px), Image.LANCZOS)


def red_mask(a: np.ndarray) -> np.ndarray:
    r, g, b, al = (a[..., i].astype(int) for i in range(4))
    return (r > 120) & (r - g > 45) & (r - b > 45) & (al > 200)


def clusters(m: np.ndarray, s=8, min_cells=4):
    H, W = m.shape
    mm = m[: H // s * s, : W // s * s].reshape(H // s, s, W // s, s).any(axis=(1, 3))
    seen = np.zeros_like(mm)
    out = []
    for y, x in zip(*np.nonzero(mm)):
        if seen[y, x]:
            continue
        q = deque([(y, x)]); seen[y, x] = 1; ys, xs = [], []
        while q:
            cy, cx = q.popleft(); ys.append(cy); xs.append(cx)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < mm.shape[0] and 0 <= nx < mm.shape[1] and mm[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = 1; q.append((ny, nx))
        if len(ys) >= min_cells:
            out.append([min(xs) * s, min(ys) * s, (max(xs) + 1) * s, (max(ys) + 1) * s, len(ys)])
    return sorted(out, key=lambda b: -b[4])


def fill_smooth(rgb: np.ndarray, alpha: np.ndarray, box, pad_in=18, ring=46, seed=0):
    """Заливает box (+pad_in) гладкой поверхностью, подобранной по кольцу ширины ring вокруг."""
    x0, y0, x1, y1 = box
    X0, Y0, X1, Y1 = x0 - pad_in - ring, y0 - pad_in - ring, x1 + pad_in + ring, y1 + pad_in + ring
    sub = rgb[Y0:Y1, X0:X1].astype(float)
    al = alpha[Y0:Y1, X0:X1]
    yy, xx = np.mgrid[Y0:Y1, X0:X1]
    inner = (xx >= x0 - pad_in) & (xx < x1 + pad_in) & (yy >= y0 - pad_in) & (yy < y1 + pad_in)
    lum = sub.mean(axis=2)
    ok = (~inner) & (al > 250)
    med = np.median(lum[ok])
    ok &= np.abs(lum - med) < 18  # без кромок, винтов и теней
    u, v = (xx - X0) / (X1 - X0), (yy - Y0) / (Y1 - Y0)
    A = np.stack([np.ones_like(u), u, v, u * u, u * v, v * v], -1)
    fit = np.zeros_like(sub)
    noise_sd = 0.0
    for c in range(3):
        coef, *_ = np.linalg.lstsq(A[ok], sub[..., c][ok], rcond=None)
        fit[..., c] = A @ coef
        noise_sd += np.std(sub[..., c][ok] - fit[..., c][ok]) / 3
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, sub.shape[:2])
    n = np.asarray(Image.fromarray(((n - n.min()) / (np.ptp(n) + 1e-9) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(float)
    n = (n - n.mean()) / (n.std() + 1e-9) * noise_sd * 0.35  # металл почти гладкий: полный шум даёт видимую заплатку
    fit += n[..., None]
    # мягкий край: внутри 1, к кольцу 0
    d = np.minimum.reduce([xx - (x0 - pad_in), (x1 + pad_in) - xx, yy - (y0 - pad_in), (y1 + pad_in) - yy]).astype(float)
    w = np.clip(d / 16.0, 0, 1) * inner
    out = sub * (1 - w[..., None]) + fit * w[..., None]
    rgb[Y0:Y1, X0:X1] = np.clip(out, 0, 255).astype(np.uint8)


def shear_params(m: np.ndarray, box):
    """Наклон (dy/dx) главной оси знака по моментам красных пикселей."""
    x0, y0, x1, y1 = box
    ys, xs = np.nonzero(m[y0:y1, x0:x1])
    xs = xs - xs.mean(); ys = ys - ys.mean()
    cov = np.cov(np.stack([xs, ys]))
    ev, evec = np.linalg.eigh(cov)
    vx, vy = evec[:, np.argmax(ev)]
    return float(vy / vx) if abs(vx) > 1e-6 else 0.0


def badge(w: int, h: int, logo_h_ratio=0.40) -> Image.Image:
    """Плашка-капсула с белым знаком, лёгкий блик сверху и тень снизу (как штампованная табличка)."""
    S = 4
    W, H = w * S, h * S
    im = Image.new("RGBA", (W, H + 6 * S), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((0, 3 * S, W - 1, H - 1 + 3 * S), radius=H // 2, fill=(0, 0, 0, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3 * S)))
    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(body).rounded_rectangle((0, 0, W - 1, H - 1), radius=H // 2, fill=BADGE + (255,))
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for yy in range(H):
        t = yy / H
        a = int(46 * max(0, 1 - t * 2.2))  # блик в верхней трети
        gd.line([(0, yy), (W, yy)], fill=(255, 255, 255, a))
    mask = body.split()[3]
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hl.paste(grad, (0, 0), mask)
    body.alpha_composite(hl)
    # тонкий светлый кант
    ImageDraw.Draw(body).rounded_rectangle((1, 1, W - 2, H - 2), radius=H // 2, outline=(255, 255, 255, 38), width=S)
    lg = logo_white(int(H * logo_h_ratio))
    if lg.width > W * 0.78:
        lg = lg.resize((int(W * 0.78), int(lg.height * W * 0.78 / lg.width)), Image.LANCZOS)
    body.alpha_composite(lg, ((W - lg.width) // 2, (H - lg.height) // 2))
    im.alpha_composite(body, (0, 0))
    return im.resize((w, h + 6), Image.LANCZOS)


def warp(im: Image.Image, sx: float, slope: float) -> Image.Image:
    """Сжать по x в sx раз и наклонить горизонтали на slope (dy/dx)."""
    w, h = im.size
    nw = max(1, int(w * sx))
    im = im.resize((nw, h), Image.LANCZOS)
    extra = int(abs(slope) * nw) + 2
    canvas = Image.new("RGBA", (nw, h + extra), (0, 0, 0, 0))
    canvas.alpha_composite(im, (0, extra if slope < 0 else 0))
    # PIL AFFINE: (x_src, y_src) = (x, y - slope*x). При slope<0 правый край уходит вверх,
    # поэтому содержимое кладём к низу холста.
    return canvas.transform(canvas.size, Image.AFFINE, (1, 0, 0, -slope, 1, 0), Image.BICUBIC)


def process(name: str, rel: str, ref_ratio: dict):
    img = Image.open(SRC / rel).convert("RGBA")
    a = np.asarray(img).copy()
    m = red_mask(a)
    cl = clusters(m)
    top = cl[0]  # самый крупный красный кластер = овал наверху
    x0, y0, x1, y1, _ = top
    # уточняем рамку по пикселям
    ys, xs = np.nonzero(m[y0 - 8:y1 + 8, x0 - 8:x1 + 8])
    x0, x1, y0, y1 = x0 - 8 + xs.min(), x0 - 8 + xs.max() + 1, y0 - 8 + ys.min(), y0 - 8 + ys.max() + 1
    bw, bh = x1 - x0, y1 - y0
    slope = shear_params(m, (x0, y0, x1, y1))
    kind = name.split("_")[0]
    side = name.endswith("side")
    if not side:
        ref_ratio[kind] = bw / bh
    sx = 1.0 if not side else (bw / bh) / ref_ratio[kind]
    flat_w = bw / sx  # ширина овала без перспективы
    # мид-плашка у колонн: красная надпись ниже середины, широкая и низкая
    mids = [c for c in cl[1:] if (c[2] - c[0]) > 2.5 * (c[3] - c[1]) and (c[2] - c[0]) > 40]

    rgb, al = a[..., :3], a[..., 3]
    fill_smooth(rgb, al, (x0, y0, x1, y1), pad_in=max(10, bh // 9), ring=max(30, bh // 4))
    # чистим остатки розового ореола у краёв
    out = Image.fromarray(np.dstack([rgb, al]))

    # плашка вместо овала: та же середина, чуть уже овала
    pw = int(flat_w * 0.86); ph = int(pw / 3.3)
    b = badge(pw, ph)
    if side:
        b = warp(b, sx, slope)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    out.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))

    for c in mids:
        mx0, my0, mx1, my1, _ = c
        # чёрная капсула вокруг надписи: перекрашиваем красное в цвет капсулы, кладём белый знак
        pad = 6
        reg = np.asarray(out).copy()
        sub = reg[my0 - pad:my1 + pad, mx0 - pad:mx1 + pad]
        rm = red_mask(sub)
        rm = np.asarray(Image.fromarray((rm * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
        dark = sub[..., :3][(~rm) & (sub[..., :3].mean(axis=2) < 70)]
        col = np.median(dark, axis=0) if len(dark) else np.array([20, 20, 22])
        sub[..., :3][rm] = col.astype(np.uint8)
        reg[my0 - pad:my1 + pad, mx0 - pad:mx1 + pad] = sub
        out = Image.fromarray(reg)
        # рамка надписи в ракурсе выше из-за наклона: берём «плоскую» высоту и ширину
        flat_h = max(6, (my1 - my0) - abs(slope) * (mx1 - mx0))
        flat_wd = (mx1 - mx0) / sx
        lg = logo_white(max(8, int(flat_h * 1.0)))
        if lg.width > flat_wd * 0.9:
            lg = lg.resize((int(flat_wd * 0.9), max(6, int(lg.height * flat_wd * 0.9 / lg.width))), Image.LANCZOS)
        if side:
            lg = warp(lg, sx, slope)
        lcx, lcy = (mx0 + mx1) / 2, (my0 + my1) / 2
        out.alpha_composite(lg, (int(lcx - lg.width / 2), int(lcy - lg.height / 2)))

    bbox = out.getbbox()
    out = out.crop(bbox)
    out.save(OUT / f"{name}.png", optimize=True)
    prev = Image.new("RGBA", out.size, (232, 234, 238, 255)); prev.alpha_composite(out)
    prev = prev.convert("RGB"); prev.thumbnail((900, 900))
    prev.save(OUT / f"_preview_{name}.jpg", quality=88)
    print(f"{name}: овал {bw}×{bh} наклон {slope:+.3f} сжатие {sx:.2f}, мид-плашек {len(mids)}, итог {out.size}")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]
    ref = {}
    for n, r in PHOTOS.items():  # фронт раньше бока: из фронта берём пропорцию овала
        if only and n not in only and not n.endswith("front"):
            continue
        process(n, r, ref)
