"""WhatsApp Cloud API (Meta): проверка подписи вебхука, разбор входящих, отправка текста.
Ключи — в .env проекта: WA_TOKEN, WA_PHONE_ID, WA_APP_SECRET, WA_VERIFY_TOKEN (в git не идут, в логи не пишем).
Номер — отдельный, LamaLux, подключённый к WhatsApp Business Platform (ждём от них)."""
from __future__ import annotations

import hashlib
import hmac
import json
import urllib.request

GRAPH = "https://graph.facebook.com/v21.0"


def verify_signature(app_secret: str, body: bytes, header: str) -> bool:
    """X-Hub-Signature-256: sha256=<hex HMAC тела ключом приложения>. Без секрета — не принимаем ничего."""
    if not app_secret or not header or not header.startswith("sha256="):
        return False
    good = hmac.new(app_secret.encode(), body, hashlib.sha256).hexdigest().encode()
    try:      # байты: не-ASCII в заголовке не роняет обработчик (ревью 27.11)
        return hmac.compare_digest(good, header[len("sha256="):].encode("utf-8", "replace"))
    except (TypeError, ValueError):
        return False


def parse_webhook(payload: dict) -> list[tuple[str, dict]]:
    """[(wa_id отправителя, {"type", "text", "media_id"})] из уведомления Meta; статусы доставки пропускаем."""
    out = []
    for entry in payload.get("entry", []):
        for ch in entry.get("changes", []):
            for m in ch.get("value", {}).get("messages", []) or []:
                typ = m.get("type", "")
                msg = {"type": typ, "text": "", "media_id": "", "id": m.get("id", "")}
                if typ == "text":
                    msg["text"] = m.get("text", {}).get("body", "")
                elif typ == "interactive":
                    it = m.get("interactive", {})
                    msg["type"] = "text"
                    msg["text"] = (it.get("button_reply") or it.get("list_reply") or {}).get("id", "")
                elif typ in ("image", "video", "document", "audio"):
                    msg["media_id"] = m.get(typ, {}).get("id", "")
                    msg["text"] = m.get(typ, {}).get("caption", "")
                out.append((m.get("from", ""), msg))
    return out


def send_text(token: str, phone_id: str, to: str, text: str, opener=urllib.request.urlopen) -> dict:
    body = {"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": text[:4096]}}
    req = urllib.request.Request(f"{GRAPH}/{phone_id}/messages", data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    with opener(req, timeout=30) as r:
        return json.load(r)
