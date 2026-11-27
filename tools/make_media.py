"""Мастер-файлы -> лёгкие файлы для сайта (WebP, MP4).

  python3 -I tools/make_media.py          # картинки машин и сцен
  python3 -I tools/make_media.py video    # клипы Kling -> mp4 для сайта + постеры

Машины: assets/machines/*.png (после brand_photos.py) -> site/assets/img/m/<name>.webp и <name>@2x.webp
Сцены:  work/hf/*.jpg (Higgsfield Soul)               -> site/assets/img/<name>-{960,1600}.webp
Клипы:  work/hf/clip_*.mp4 (Kling 3)                 -> site/assets/video/<name>.mp4 (H.264, без звука)
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MACH = ROOT / "assets" / "machines"
HF = ROOT / "work" / "hf"
IMG = ROOT / "site" / "assets" / "img"
VID = ROOT / "site" / "assets" / "video"


def machines():
    out = IMG / "m"
    out.mkdir(parents=True, exist_ok=True)
    for p in sorted(MACH.glob("*.png")):
        if p.name.startswith("_"):
            continue
        im = Image.open(p).convert("RGBA")
        for suffix, h in (("", 720), ("@2x", 1440), ("-xs", 160)):  # -xs: мини-машины в квизе и калькуляторе
            t = im.copy()
            t.thumbnail((h * 2, h), Image.LANCZOS)
            t.save(out / f"{p.stem}{suffix}.webp", quality=86, method=6)
        print("машина", p.stem, im.size)


def scenes():
    IMG.mkdir(parents=True, exist_ok=True)
    for p in sorted(HF.glob("*.jpg")):
        im = Image.open(p).convert("RGB")
        for w in (960, 1600, 2048):
            t = im.copy()
            t.thumbnail((w, w), Image.LANCZOS)
            t.save(IMG / f"{p.stem}-{w}.webp", quality=80 if w > 1000 else 82, method=6)
        print("сцена", p.stem)


LOOP = {  # как зацикливать: наезд камеры туда-обратно, барабан через плавный стык конца с началом
    "hero_storefront": "boomerang", "hero_interior": "boomerang", "porthole_macro": "xfade",
}


def video():
    VID.mkdir(parents=True, exist_ok=True)
    only = [a for a in sys.argv[2:]]
    # сцены с нашими машинами (work/scenes) выходят как scene_<имя>.mp4
    clips = [(p, p.stem.replace("clip_", "")) for p in sorted(HF.glob("clip_*.mp4"))]
    clips += [(p, "scene_" + p.stem.replace("clip_", "")) for p in sorted((ROOT / "work" / "scenes").glob("clip_*.mp4"))]
    for p, name in clips:
        if only and name not in only:
            continue
        mode = LOOP.get(name, "boomerang")
        if mode == "boomerang":
            loop = "[0:v]fps=30,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0[l]"
        else:
            loop = ("[0:v]fps=30,split[x][y];[x]trim=1:5.0,setpts=PTS-STARTPTS[m];[y]trim=0:1.2,setpts=PTS-STARTPTS[h];"
                    "[m][h]xfade=transition=fade:duration=1:offset=3[l]")
        for w, crf, suf in ((1920, 24, ""), (960, 27, "-sm")):
            dst = VID / f"{name}{suf}.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(p), "-an", "-filter_complex",
                            f"{loop};[l]scale={w}:-2:flags=lanczos[o]", "-map", "[o]",
                            "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                            str(dst)], check=True)
        # постер = первый кадр петли, чтобы не было скачка при старте видео
        tmp = VID / "_tmp.png"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(VID / f"{name}.mp4"), "-frames:v", "1", "-vf", "scale=1600:-2", str(tmp)], check=True)
        Image.open(tmp).save(VID / f"{name}-poster.webp", quality=80)
        tmp.unlink()
        print("клип", name, mode, (VID / f"{name}.mp4").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    if "video" in sys.argv:
        video()
    else:
        machines(); scenes()
