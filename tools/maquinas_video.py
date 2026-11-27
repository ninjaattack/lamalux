"""Видео-кадры для галереи моделей: медленный проезд камеры по настоящим рендерам (не ИИ).

Источник: work/maquinas_tmp/<fam>_front.png (чистые мастера из tools/maquinas_media.py).
Три плана на студийном фоне: вся машина (наезд), деталь 1, деталь 2; мягкие переходы,
последний кадр плавно переходит в первый, поэтому петля без скачка.

  python3 -I tools/maquinas_video.py      # -> site/assets/video/maquinas/<fam>.mp4, <fam>-sm.mp4, <fam>-poster.webp
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TMP = ROOT / "work" / "maquinas_tmp"
OUT = ROOT / "site" / "assets" / "video" / "maquinas"
FPS, SEC, FADE = 30, 3.2, 0.6
SIZE = 1080
# Планы (перемонтаж 14.11): 1) вид в три четверти, медленный наезд; 2) барабан или люк крупно, лёгкий крен камеры;
# 3) деталь с плашкой LamaLux или панелью, проезд вбок. Скучный план «серая стена с монетоприёмником» убран.
# (фото, cx, cy, окно на старте, окно на финише в долях ширины фото, крен на старте и финише в градусах, сдвиг по x в долях окна)
SHOTS = {
    "w": [("w_side", "hero"), ("w_front", .497, .464, .84, .70, -1.2, 1.2, 0), ("w_front", .35, .447, .40, .33, 0, 0, .10)],
    "ds": [("ds_side", "hero"), ("ds_front", .51, .395, .90, .74, -1.2, 1.2, 0), ("ds_side", .36, .40, .70, .58, 0, 0, .08)],
    "dd": [("dd_side", "hero"), ("dd_front", .50, .215, .94, .78, -1.0, 1.0, 0), ("dd_front", .50, .465, .96, .80, 0, 0, .06)],
    "wd": [("wd_side", "hero"), ("wd_front", .50, .70, .90, .74, -1.0, 1.0, 0), ("wd_front", .50, .462, .96, .80, 0, 0, .06)],
}


def studio(w, h):
    """Тот же фон, что у галереи на сайте: светлая сталь с мягким светом в центре."""
    y, x = np.mgrid[0:h, 0:w].astype(float)
    r = np.sqrt(((x - w * .5) / (w * .78)) ** 2 + ((y - h * .56) / (h * .64)) ** 2)
    c0, c1, c2 = np.array([255, 255, 255.]), np.array([238, 240, 243.]), np.array([232, 234, 238.])
    t = np.clip(r, 0, 1)[..., None]
    img = np.where(t < .58, c0 + (c1 - c0) * (t / .58), c1 + (c2 - c1) * ((t - .58) / .42))
    return Image.fromarray(img.astype(np.uint8)).convert("RGBA")


def ease(t):
    return t * t * (3 - 2 * t)


def full_canvas(m):
    """Вся машина по центру квадратного кадра, 88 % высоты, с тенью на полу."""
    H = int(m.height / .88)
    W = H
    bg = studio(W, H)
    sh = Image.new("L", (W, H), 0)
    from PIL import ImageDraw, ImageFilter
    d = ImageDraw.Draw(sh)
    x0 = (W - m.width) // 2
    y0 = int(H * .945) - m.height
    d.ellipse([x0 - m.width * .05, y0 + m.height - m.height * .012, x0 + m.width * 1.05, y0 + m.height + m.height * .02], fill=150)
    sh = sh.filter(ImageFilter.GaussianBlur(m.height * .012))
    bg = Image.composite(Image.new("RGBA", (W, H), (30, 34, 52, 255)), bg, sh.point(lambda v: int(v * .35)))
    bg.alpha_composite(m, (x0, y0))
    return bg.convert("RGB")


def shot_frames(src, box0, box1, n):
    """Без крена: окно box0 -> box1 (x0, y0, сторона), resize с box даёт честное уменьшение без мерцания."""
    for k in range(n):
        t = ease(k / max(1, n - 1))
        x, y, s = (a + (b - a) * t for a, b in zip(box0, box1))
        yield src.resize((SIZE, SIZE), Image.BICUBIC, box=(x, y, x + s, y + s), reducing_gap=2.0)


def roll_frames(src, cx, cy, s0, s1, r0, r1, n):
    """С лёгким креном: аффинное преобразование. Источник заранее уменьшен так, чтобы 1 px кадра ~ 1 px источника."""
    import math
    k0 = s0 / SIZE
    if k0 > 1.15:  # заранее уменьшаем, чтобы не было мерцания при выборке
        f = 1.15 / k0
        src = src.resize((round(src.width * f), round(src.height * f)), Image.LANCZOS)
        cx, cy, s0, s1 = cx * f, cy * f, s0 * f, s1 * f
    for i in range(n):
        t = ease(i / max(1, n - 1))
        s = s0 + (s1 - s0) * t
        th = math.radians(r0 + (r1 - r0) * t)
        k = s / SIZE
        a, b, d, e = k * math.cos(th), -k * math.sin(th), k * math.sin(th), k * math.cos(th)
        c, f_ = cx - a * SIZE / 2 - b * SIZE / 2, cy - d * SIZE / 2 - e * SIZE / 2
        yield src.transform((SIZE, SIZE), Image.AFFINE, (a, b, c, d, e, f_), resample=Image.BICUBIC)


def build(fam):
    cache = {}

    def load(name):
        if name not in cache:
            m = Image.open(TMP / f"{name}.png").convert("RGBA")
            flat = Image.new("RGBA", m.size, (232, 234, 238, 255))
            flat.alpha_composite(m)
            cache[name] = (m, flat.convert("RGB"))
        return cache[name]

    n, f = int(FPS * SEC), int(FPS * FADE)
    clips = []  # генераторы кадров: в памяти держим только наплыв
    for spec in SHOTS[fam]:
        if spec[1] == "hero":
            full = full_canvas(load(spec[0])[0])
            W = full.width
            clips.append(lambda full=full, W=W: shot_frames(full, (0, 0, W), (W * .035, W * .04, W * .93), n))
            continue
        name, cx, cy, s0, s1, r0, r1, dx = spec
        flat = load(name)[1]
        W, H = flat.size
        if r0 or r1:
            # окно с креном: держим центр внутри фото с запасом на поворот
            clips.append(lambda flat=flat, W=W, H=H, cx=cx, cy=cy, s0=s0, s1=s1, r0=r0, r1=r1:
                         roll_frames(flat, cx * W, cy * H, s0 * W, s1 * W, r0, r1, n))
        else:
            b = []
            for sf, sh in ((s0, -dx / 2), (s1, dx / 2)):
                sz = sf * W
                x = cx * W - sz / 2 + sh * sz
                b.append((min(max(0, x), W - sz), min(max(0, cy * H - sz / 2), H - sz), sz))
            clips.append(lambda flat=flat, b=b: shot_frames(flat, b[0], b[1], n))
    first = next(iter(clips[0]()))
    steel = Image.new("RGB", (SIZE, SIZE), (238, 240, 243))

    def dip(a_img, b_img, k):
        """Переход через цвет стали: старый план гаснет, новый проявляется (без двойной экспозиции)."""
        t = (k + 1) / (f + 1)
        return Image.blend(a_img, steel, ease(t * 2)) if t < .5 else Image.blend(steel, b_img, ease((t - .5) * 2))

    def frames():
        tail = []
        for ci, mk in enumerate(clips):
            it = mk()
            if ci:
                for k in range(f):  # наплыв: хвост прошлого плана в начало нового
                    yield dip(tail[k], next(it), k)
            buf = []
            for fr in it:
                buf.append(fr)
                if len(buf) > f:
                    yield buf.pop(0)
            tail = buf
        for k in range(f):  # петля: последний план плавно в первый кадр
            yield dip(tail[k], first, k)

    OUT.mkdir(parents=True, exist_ok=True)
    procs = []
    for size, crf, suf in ((SIZE, 25, ""), (720, 27, "-sm")):
        dst = OUT / f"{fam}{suf}.mp4"
        procs.append((dst, subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{SIZE}x{SIZE}", "-r", str(FPS), "-i", "-",
                                             "-vf", f"scale={size}:{size}:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p",
                                             "-movflags", "+faststart", "-an", str(dst)], stdin=subprocess.PIPE)))
    cnt = 0
    for fr in frames():
        b = fr.tobytes()
        for _, p in procs:
            p.stdin.write(b)
        cnt += 1
    for dst, p in procs:
        p.stdin.close(); p.wait()
        print(fam, dst.name, cnt, "кадров", dst.stat().st_size // 1024, "KB")
    first.resize((720, 720), Image.LANCZOS).save(OUT / f"{fam}-poster.webp", quality=82, method=6)
    first.resize((160, 160), Image.LANCZOS).save(OUT / f"{fam}-poster-xs.webp", quality=80, method=6)


if __name__ == "__main__":
    for fam in (sys.argv[1:] or ["w", "ds", "dd", "wd"]):
        build(fam)
