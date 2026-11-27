"""Макет приложения LamaLux на экране телефона в кадре Higgsfield (owner_phone.jpg -> owner_app.jpg).

1) Экран приложения рисуем в HTML и снимаем Chrome headless (390×844 css px, 3x).
2) Перспективой кладём в четырёхугольник экрана; маска = светлые пиксели исходного пустого
   экрана, поэтому палец и рамка остаются поверх. Свет экрана из кадра умножаем на макет.

  python3 -I tools/app_screen.py
"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "work" / "hf" / "owner_phone.jpg"
DST = ROOT / "work" / "hf" / "owner_app.jpg"
HTML = ROOT / "work" / "app_screen.html"
SHOT = ROOT / "work" / "app_screen.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
QUAD = [(1035, 497), (1209, 496), (1183, 886), (998, 884)]  # TL TR BR BL экрана в кадре 2048×1152

SCREEN = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:A;src:url('../site/assets/fonts/archivo-var-latin.woff2');font-weight:100 900;font-stretch:62% 125%}
*{box-sizing:border-box;margin:0}body{width:390px;height:844px;font-family:A,sans-serif;background:#F4F5F7;color:#191C25;padding:58px 20px 0;overflow:hidden}
.top{display:flex;justify-content:space-between;align-items:center}
h1{font-size:30px;font-stretch:125%;font-weight:720;letter-spacing:-.02em;margin:18px 0 4px}
.sub{color:#575D6B;font-size:15px}
.pill{font-size:13px;font-weight:600;background:#fff;border-radius:99px;padding:6px 12px;box-shadow:0 0 0 1px #CDD1D8}
.list{margin-top:20px;background:#fff;border-radius:18px;padding:4px 16px}
.row{display:flex;justify-content:space-between;align-items:center;padding:15px 0;border-bottom:1px solid #E8EAEE;font-size:17px;font-weight:550}
.row:last-child{border:0}
.row .m{display:flex;gap:12px;align-items:center}
.dr{width:30px;height:30px;border-radius:50%;border:3px solid #CDD1D8;display:grid;place-items:center}
.dr i{width:14px;height:14px;border-radius:50%;background:#8EA0FF}
.busy .dr i{background:#232ED1}
.st{font-size:14px;font-weight:650;padding:5px 11px;border-radius:99px;background:#E8EAEE;color:#575D6B}
.free .st{background:#E3F6EA;color:#14833B}
.card{margin-top:16px;background:#0C1033;color:#fff;border-radius:18px;padding:18px}
.card small{color:rgba(255,255,255,.7);font-size:14px}
.card b{display:block;font-size:22px;font-stretch:115%;margin:4px 0 14px}
.btn{background:#fff;color:#0C1033;text-align:center;font-weight:700;font-size:17px;border-radius:99px;padding:15px}
</style></head><body>
<div class="top"><svg width="96" height="18" viewBox="0 0 163 30">LOGO</svg><span class="pill">3 libres</span></div>
<h1>Tu lavandería</h1><p class="sub">Elige máquina, reserva y paga</p>
<div class="list">
<div class="row free"><span class="m"><span class="dr"><i></i></span>Lavadora 1 · 13 kg</span><span class="st">Libre</span></div>
<div class="row busy"><span class="m"><span class="dr"><i></i></span>Lavadora 2 · 13 kg</span><span class="st">18 min</span></div>
<div class="row free"><span class="m"><span class="dr"><i></i></span>Lavadora 3 · 22 kg</span><span class="st">Libre</span></div>
<div class="row busy"><span class="m"><span class="dr"><i></i></span>Secadora 1 · 16 kg</span><span class="st">6 min</span></div>
<div class="row free"><span class="m"><span class="dr"><i></i></span>Secadora 2 · 16 kg</span><span class="st">Libre</span></div>
</div>
<div class="card"><small>Lavadora 1 · Programa 40 °C</small><b>4,50 €</b><div class="btn">Pagar y empezar</div></div>
</body></html>"""


def persp_coeffs(dst, src):
    """Коэффициенты PIL PERSPECTIVE: для точки выхода (x,y) -> точка источника."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def main():
    logo = (ROOT / "lamalux-site/assets/logo.svg").read_text()
    inner = logo[logo.index(">", logo.index("<svg")) + 1: logo.rindex("</svg>")]
    HTML.write_text(SCREEN.replace("LOGO", inner), encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--screenshot={SHOT}",
                    "--window-size=390,844", "--force-device-scale-factor=3", "--allow-file-access-from-files",
                    HTML.as_uri()], check=True, capture_output=True)
    app = Image.open(SHOT).convert("RGB")
    photo = Image.open(SRC).convert("RGB")
    W, H = photo.size
    sw, sh = app.size
    coeffs = persp_coeffs(QUAD, [(0, 0), (sw, 0), (sw, sh), (0, sh)])
    warped = app.transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    a = np.asarray(photo).astype(float)
    L = a.mean(2); sat = a.max(2) - a.min(2)
    mask = ((L > 190) & (sat < 45)).astype(np.uint8) * 255
    box = np.zeros_like(mask); box[480:900, 980:1225] = 1
    mask = Image.fromarray(mask * box).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.1))
    # свет экрана из кадра: нормируем и умножаем, чтобы макет «светился» так же
    lum = np.clip(L / np.percentile(L[np.asarray(mask) > 200], 90), 0.75, 1.05)[..., None]
    wf = np.asarray(warped).astype(float) * lum
    m = np.asarray(mask).astype(float)[..., None] / 255
    out = a * (1 - m) + wf * m
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(DST, quality=93)
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).crop((900, 420, 1320, 960)).save(ROOT / "work" / "zz_app_check.jpg")
    print("ok", DST)


if __name__ == "__main__":
    main()
