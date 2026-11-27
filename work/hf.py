"""Higgsfield API для LamaLux: картинки и видео для сайта и каталога.

Ключ берём из ~/yutubchik/shorts-engine/keys.env (HIGGSFIELD_API_KEY_ID / _SECRET), в логи не пишем.
Каждый вызов сначала оценивается (POST /estimate/<model>, бесплатно), расход пишется в
work/hf_spend.jsonl, лимит BUDGET_USD не даёт уйти дальше. Результат кэшируется по dest:
повторный запуск не платит.

  python3 work/hf.py check
  python3 work/hf.py est <model> '<json payload>'
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.higgsfield.ai"
KEYS = Path(__file__).resolve().parent.parent / ".env"
WORK = Path(__file__).resolve().parent
SPEND = WORK / "hf_spend.jsonl"
BUDGET_USD = 15.0
TERMINAL = {"completed", "failed", "nsfw", "canceled"}


class Refused(Exception):
    pass


def _auth() -> dict:
    env = {}
    for line in KEYS.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    kid, sec = env.get("HIGGSFIELD_API_KEY_ID"), env.get("HIGGSFIELD_API_KEY_SECRET")
    if not (kid and sec):
        raise Refused("нет HIGGSFIELD_API_KEY_ID/SECRET в keys.env")
    return {"Authorization": f"Key {kid}:{sec}"}


def _req(method: str, url: str, body=None, headers=None, timeout=120):
    h = {"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "lamalux-site/1.0"}
    h.update(headers or {})
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        msg = e.read().decode(errors="replace")[:400]
        raise Refused(f"HTTP {e.code} {url.replace(API, '')}: {msg}") from None


def spent() -> float:
    if not SPEND.exists():
        return 0.0
    return round(sum(float(json.loads(x).get("usd") or 0) for x in SPEND.read_text().splitlines() if x.strip()), 3)


def estimate(model: str, payload: dict) -> float:
    r = _req("POST", f"{API}/estimate/{model.strip('/')}", payload, _auth(), 60)
    return float(r.get("usd") or 0)


def upload(path: Path) -> str:
    ctype = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp",
             ".mp4": "video/mp4"}[path.suffix.lower()]
    up = _req("POST", f"{API}/files/generate-upload-url", {"content_type": ctype}, _auth(), 60)
    req = urllib.request.Request(up["upload_url"], data=path.read_bytes(), method="PUT",
                                 headers=up.get("upload_headers") or {"Content-Type": ctype})
    with urllib.request.urlopen(req, timeout=300):
        pass
    return up["public_url"]


def _download(url: str, dest: Path):
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "lamalux-site/1.0"})
    with urllib.request.urlopen(req, timeout=600) as r:
        dest.write_bytes(r.read())


def submit(model: str, payload: dict, dest: Path, log=print) -> dict | None:
    """Отправить запрос (или взять уже отправленный). None, если dest уже есть."""
    if dest.exists():
        return None
    key = hashlib.sha256(json.dumps([model, payload], sort_keys=True).encode()).hexdigest()[:16]
    pending = WORK / "hf_pending" / f"{key}.json"
    if pending.exists():
        return json.loads(pending.read_text())
    usd = estimate(model, payload)
    if spent() + usd > BUDGET_USD:
        raise Refused(f"бюджет: потрачено ${spent():.2f} + ${usd:.2f} > ${BUDGET_USD:.2f}")
    r = _req("POST", f"{API}/{model.strip('/')}", payload, {**_auth(), "Idempotency-Key": key}, 120)
    rec = {"model": model, "request_id": r["request_id"], "status_url": r["status_url"], "usd": usd,
           "dest": str(dest), "payload": payload}
    pending.parent.mkdir(exist_ok=True)
    pending.write_text(json.dumps(rec))
    with open(SPEND, "a") as fh:
        fh.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "model": model, "usd": usd,
                             "request_id": r["request_id"], "dest": dest.name}) + "\n")
    log(f"  → {dest.name}: {model} ≈ ${usd:.3f} (всего ${spent():.2f} из ${BUDGET_USD:.0f})")
    rec["_pending"] = str(pending)
    return rec


def wait(rec: dict, log=print, timeout_s=1200) -> Path:
    dest = Path(rec["dest"])
    pending = Path(rec.get("_pending") or "")
    t0, delay = time.time(), 3.0
    while True:
        try:
            st = _req("GET", rec["status_url"], None, _auth(), 60)
        except Refused as e:
            st = {"status": None, "_err": str(e)}
        status = st.get("status")
        if status in TERMINAL:
            break
        if time.time() - t0 > timeout_s:
            raise Refused(f"{dest.name}: не готово за {timeout_s} с")
        time.sleep(delay)
        delay = min(delay * 1.4, 12.0)
    if pending and pending.exists():
        pending.unlink()
    if status != "completed":
        with open(SPEND, "a") as fh:
            fh.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "model": rec["model"], "usd": -rec["usd"],
                                 "request_id": rec["request_id"], "refund": status}) + "\n")
        raise Refused(f"{dest.name}: {status}: {str(st.get('error') or '')[:300]}")
    url = (st.get("video") or {}).get("url") or ((st.get("images") or [{}])[0]).get("url")
    if not url:
        raise Refused(f"{dest.name}: нет url в ответе: {str(st)[:300]}")
    _download(url, dest)
    meta = {k: rec[k] for k in ("model", "payload", "request_id", "usd")}
    dest.with_suffix(dest.suffix + ".json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    log(f"  ✓ {dest.name}")
    return dest


def run(model: str, payload: dict, dest: Path, log=print) -> Path:
    rec = submit(model, payload, dest, log)
    return dest if rec is None else wait(rec, log)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "check":
        _auth()
        print(f"ключ есть; потрачено ${spent():.2f} из ${BUDGET_USD:.0f}")
        probe = {
            "higgsfield-ai/soul/standard": {"prompt": "photo of a laundromat", "aspect_ratio": "16:9", "resolution": "1080p"},
            "kling-video/v3.0/pro/image-to-video": {"prompt": "slow push in", "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/3f/Fronalpstock_big.jpg", "duration": 5},
        }
        for m, p in probe.items():
            try:
                print(f"  {m:44} ≈ ${estimate(m, p):.3f}")
            except Refused as e:
                print(f"  {m:44} {e}")
    elif cmd == "est":
        print(estimate(sys.argv[2], json.loads(sys.argv[3])))
