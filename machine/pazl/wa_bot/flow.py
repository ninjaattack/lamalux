"""Диалог WhatsApp-бота LamaLux по ремонтам (пункт 3 списка Толи: страховые случаи, поломки и ремонты).

Чистая логика без сети: handle(wa_id, msg) → (ответы, заявка | None). Состояние диалогов — data/wa_state.json,
заявки — data/tickets.jsonl. Бот только отвечает тем, кто написал сам (окно 24 ч WhatsApp — шаблоны не нужны).
Тексты — черновик на испанском, согласовать с LamaLux (сроки выезда и часы работы НЕ обещаем, пока не дали).
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timedelta
from pathlib import Path

TIMEOUT = timedelta(hours=24)        # молчал сутки — диалог начинается заново
# только явная команда: «Hola, mi lavandería…» на шаге адреса — это ответ, а не перезапуск
RESTART = re.compile(r"(?i)^\s*(menu|menú|inicio|empezar de nuevo|reiniciar)\s*[.!]?\s*$")
MACHINE_WORDS = (("torre", "torre lavadora+secadora"), ("secadora", "secadora"), ("lavadora", "lavadora"))

T = {
    "menu": ("Hola, es el servicio técnico de LamaLux 👋\n¿En qué le ayudamos?\n"
             "1 · Avería o reparación\n2 · Siniestro con el seguro\n3 · Hablar con una persona\n"
             "(responda con el número)"),
    "menu_again": "Responda 1, 2 o 3, por favor.",
    "place": "¿Cómo se llama la lavandería y en qué ciudad está?",
    "machine": ("¿Qué máquina es?\n1 · Lavadora\n2 · Secadora\n3 · Torre lavadora + secadora\n"
                "Si ve el modelo o el nº de serie (etiqueta trasera), escríbalo también."),
    "problem": "Cuéntenos la avería: qué hace la máquina y el código de error si aparece. Puede enviar fotos o vídeo.",
    "photo_ok": "Recibido 👍 Si quiere, añada más fotos o escriba la descripción.",
    "insurance": "¿Qué compañía de seguros es y cuál es el nº de póliza o de siniestro (si ya lo tiene)?",
    "urgency": "¿La máquina está parada?\n1 · Sí, está parada\n2 · Funciona, pero con fallos",
    "confirm": "Revise los datos:\n{summary}\n\n1 · Enviar\n2 · Empezar de nuevo",
    "done": "Gracias. Su solicitud es la {id}. Nuestro equipo técnico le contactará en este mismo número.",
    "human": ("De acuerdo, le pasamos con una persona del equipo. Escriba aquí su consulta y le responderán "
              "en este chat. Solicitud {id}."),
    "restart": "Empezamos de nuevo.",
}
MACHINES = {"1": "lavadora", "2": "secadora", "3": "torre lavadora+secadora"}
KINDS = {"1": "avería", "2": "seguro", "3": "persona"}


class Flow:
    def __init__(self, state_path: Path, tickets_path: Path):
        self.state_path, self.tickets_path = state_path, tickets_path
        self.state: dict = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}

    # --- хранение
    def _save(self) -> None:
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.state_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, ensure_ascii=False), encoding="utf-8")
        tmp.replace(self.state_path)

    def _next_id(self, now: datetime) -> str:
        day = now.strftime("%Y%m%d")
        n = 0
        if self.tickets_path.exists():
            n = sum(1 for line in self.tickets_path.read_text(encoding="utf-8").splitlines()
                    if f'"R-{day}-' in line)
        return f"R-{day}-{n + 1:03}"

    def _ticket(self, wa_id: str, d: dict, now: datetime) -> dict:
        t = {"id": self._next_id(now), "wa_id": wa_id, "created": now.strftime("%Y-%m-%d %H:%M"), **d}
        self.tickets_path.parent.mkdir(parents=True, exist_ok=True)
        with self.tickets_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(t, ensure_ascii=False) + "\n")
        return t

    # --- диалог
    def handle(self, wa_id: str, msg: dict, now: datetime | None = None) -> tuple[list[str], dict | None]:
        """msg: {"type": "text"|"image"|"video"|..., "text": str, "media_id": str}."""
        now = now or datetime.now()
        # Meta доставляет «хотя бы раз»: повтор того же сообщения не должен сдвигать диалог (ревью 27.11)
        mid = msg.get("id") or ""
        seen = self.state.setdefault("__seen__", [])
        if mid:
            if mid in seen:
                return [], None
            seen.append(mid)
            del seen[:-2000]
        s = self.state.get(wa_id)
        text = (msg.get("text") or "").strip()
        expired = bool(s) and now - datetime.fromisoformat(s["at"]) > TIMEOUT
        if s is None or expired or (msg.get("type") == "text" and RESTART.match(text) and s.get("step") != "menu"):
            restarted = s is not None and s.get("step") != "menu"     # был посреди диалога — скажем, что заново
            self.state[wa_id] = {"step": "menu", "at": now.isoformat(), "data": {"photos": []}}
            self._save()
            return ([T["restart"]] if restarted else []) + [T["menu"]], None
        s["at"] = now.isoformat()
        out, ticket = self._step(wa_id, s, msg, text, now)
        if ticket or s.get("step") == "end":
            self.state.pop(wa_id, None)
        self._save()
        return out, ticket

    def _step(self, wa_id, s, msg, text, now):
        d, step = s["data"], s["step"]
        media = msg.get("type") in ("image", "video", "document") and msg.get("media_id")
        if step == "menu":
            k = KINDS.get(text[:1])
            if not k:
                return [T["menu_again"]], None
            d["kind"] = k
            if k == "persona":
                t = self._ticket(wa_id, {"kind": k, "photos": []}, now)
                s["step"] = "end"
                return [T["human"].format(id=t["id"])], t
            s["step"] = "place"
            return [T["place"]], None
        if step == "place":
            if not text:
                return [T["place"]], None
            d["place"], s["step"] = text[:200], "machine"
            return [T["machine"]], None
        if step == "machine":
            if not text:
                return [T["machine"]], None
            m = MACHINES.get(text[:1])
            if m:
                d["machine"], d["model"] = m, text[1:].strip(" .,-:·")[:120]
            else:
                low = text.lower()
                d["machine"] = next((v for w, v in MACHINE_WORDS if w in low), "otra")
                d["model"] = text[:120]
            s["step"] = "problem"
            return [T["problem"]], None
        if step == "problem":
            if media:
                d["photos"].append(msg["media_id"])
                return [T["photo_ok"]], None
            if not text:
                return [T["problem"]], None
            d["problem"] = text[:1000]
            s["step"] = "insurance" if d["kind"] == "seguro" else "urgency"
            return [T[s["step"]]], None
        if step == "insurance":
            if not text:
                return [T["insurance"]], None
            d["insurance"], s["step"] = text[:200], "urgency"
            return [T["urgency"]], None
        if step == "urgency":
            if text[:1] not in ("1", "2"):
                return [T["urgency"]], None
            d["stopped"] = text[:1] == "1"
            s["step"] = "confirm"
            return [T["confirm"].format(summary=summary(d))], None
        if step == "confirm":
            if text[:1] == "1":
                t = self._ticket(wa_id, d, now)
                s["step"] = "end"
                return [T["done"].format(id=t["id"])], t
            if text[:1] == "2":
                s["step"], s["data"] = "menu", {"photos": []}
                return [T["restart"], T["menu"]], None
            return [T["confirm"].format(summary=summary(d))], None
        if media:                         # прислали фото вне шага — сохраним, не теряем
            d["photos"].append(msg["media_id"])
        return [T["menu"]], None


def summary(d: dict) -> str:
    lines = [f"• Tipo: {d.get('kind', '')}", f"• Lavandería: {d.get('place', '')}",
             f"• Máquina: {d.get('machine', '')} {d.get('model', '')}".rstrip(), f"• Avería: {d.get('problem', '')}"]
    if d.get("insurance"):
        lines.append(f"• Seguro: {d['insurance']}")
    lines.append(f"• Parada: {'sí' if d.get('stopped') else 'no'}")
    if d.get("photos"):
        lines.append(f"• Fotos: {len(d['photos'])}")
    return "\n".join(lines)
