"""Сеть / независимая / химчистка и сегмент для оффера.

Сети взяты из самих данных (частые названия и brand в OpenStreetMap, 27.11). Список правится здесь.
Сегменты из созвона с LamaLux: 1) тесные микро-прачечные (башня вместо отдельных машин), 2) старое
оборудование 8–10 лет, 3) La Colada с Primus — замена. По карте видно только «сеть или нет»;
2-й и «тесноту» карта не показывает — их уточняют при разговоре, поэтому независимым — общий сегмент.
"""
from __future__ import annotations

from .common import norm_text

# название сети → слова, по которым узнаём (после norm_text)
CHAINS: dict[str, tuple[str, ...]] = {
    "La Colada / Colada Express": ("lacolada", "la colada", "colada expres", "colada express",
                                   "ce colada", "prime colada", "tu colada", "tucolada", "colada facil"),
    "Lavalux": ("lavalux",),
    "La Wash": ("la wash", "lawash"),
    "Speed Queen": ("speed queen",),
    "Ecolaundry": ("ecolaundry", "eco laundry"),
    "Lavomatic": ("lavomatic",),
    "OpenBlue": ("openblue", "open blue"),
    "Open Wash": ("open wash", "openwash"),
    "Bloomest": ("bloomest",),
    "Lavaxpres": ("lavaxpres",),
    "Auga & Xabón": ("auga xabon",),
    "Happy Laundry": ("happy laundry", "happylaundry"),
    "Wash-Up": ("wash up",),
    "Clean & Go": ("clean go",),
    "KWL Aqua": ("kwl aqua",),
}
OWN = ("lamalux",)                         # свои точки LamaLux — не писать
# не прачечные: у Overture супермаркеты DIA (там стоят точки La Wash) идут с категорией прачечной (27.11)
NOT_LAUNDRY = ("dia", "supermercados dia", "supermercado dia")
DRY = ("pressto", "tintoreria", "tintorerias", "dry clean", "caballo blanco")   # химчистки — не цель
SELF_WORDS = ("autoservicio", "self service", "selfservice", "laundromat", "24h", "lavamatic", "lavomatic",
              "lavarapid", "wash")

SEG_COLADA = "замена Primus (La Colada)"
SEG_CHAIN = "франчайзи другой сети"
SEG_INDEP = "независимая: место/доход, рассрочка"


def _has(text: str, words) -> bool:
    padded = f" {text} "
    return any(f" {w} " in padded for w in words)       # целые слова: «lavomatic» ≠ «lavomatica»


LAUNDRY_WORDS = ("lavanderia", "laundry", "autoservicio", "bugaderia", "lavadero", "colada")


def segment_for(chain: str) -> str:
    if chain.startswith("La Colada"):
        return SEG_COLADA
    return SEG_CHAIN if chain else SEG_INDEP


def classify(name: str, brand: str = "", self_service: str = "") -> tuple[str, str, str]:
    """(chain, segment, kind). kind: self | dry | own | other | unknown — что это за точка."""
    t = norm_text(f"{name} {brand}")
    if _has(t, OWN):
        return "LamaLux", "", "own"
    # «DIA Manises» — супермаркет; «Día y Noche Lavandería Autoservicio» — прачечная (ревью 27.11)
    if any(t == w or t.startswith(w + " ") for w in NOT_LAUNDRY) and not _has(t, LAUNDRY_WORDS):
        return "", "", "other"
    chain = next((c for c, words in CHAINS.items() if _has(t, words)), "")
    # признаки самообслуживания сильнее слова «tintorería»: «Autoservicio y Tintorería Ana» — наша цель
    self_sign = self_service in ("yes", "only") or _has(t, SELF_WORDS)
    if not chain and not self_sign and (_has(t, DRY) or self_service == "no"):
        return "", "", "dry"
    kind = "self" if (chain or self_sign) else "unknown"
    return chain, segment_for(chain), kind
