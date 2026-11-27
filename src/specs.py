"""Единый источник цифр для сайта и каталога: work/specs_source.json (снято с каталога производителя).

12 кг производителя = 13 кг LamaLux (ТЗ п.5). Hard mount и Combo не берём (ТЗ п.2, п.6).
Здесь только форматирование: язык, десятичная запятая, группы строк.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = json.loads((ROOT / "work" / "specs_source.json").read_text(encoding="utf-8"))

T = {
    "es": {
        "cat": {
            "w": ("Lavadoras", "Lavadora soft mount", "13–45 kg"),
            "ds": ("Secadoras", "Secadora", "13–33 kg"),
            "dd": ("Secadoras dobles", "Secadora doble", "2 × 13–27 kg"),
            "wd": ("Columnas", "Columna lavadora y secadora", "13–27 kg"),
        },
        "g": {"drum": "Tambor", "speed": "Velocidad", "power": "Potencia", "energy": "Consumo", "conn": "Conexiones",
              "dims": "Medidas y peso", "use": "Uso", "washer": "Lavadora", "dryer": "Secadora"},
        "r": {"load": "Carga", "vol": "Volumen", "dia": "Diámetro", "depth": "Profundidad", "wash": "Lavado",
              "mid": "Centrifugado medio", "spin": "Centrifugado", "g": "Factor G", "motor": "Motor",
              "heat": "Calefacción eléctrica", "inv": "Variador", "fan": "Ventilador", "gas": "Consumo de gas",
              "btu": "Potencia térmica", "air": "Caudal de aire", "water": "Entrada de agua", "drain": "Desagüe",
              "gasin": "Entrada de gas", "exh": "Salida de aire", "size": "Medidas (an × fo × al)",
              "net": "Peso neto", "box": "Embalaje", "gross": "Peso bruto", "heating": "Calefacción",
              "usage": "Funcionamiento", "tumble": "Giro del tambor"},
        "usage": "Autoservicio con monedero o lavandería propia (OPL)",
        "heat_w": "Electricidad, agua caliente o vapor",
        "heat_d": "Gas, electricidad o vapor",
        "heat_wd": "Lavadora: electricidad, agua caliente o vapor. Secadora: gas, electricidad o vapor",
        "dec": ",", "thou": ".",
    },
    "en": {
        "cat": {
            "w": ("Washers", "Soft mount washer", "13–45 kg"),
            "ds": ("Dryers", "Single tumble dryer", "13–33 kg"),
            "dd": ("Stack dryers", "Stack tumble dryer", "2 × 13–27 kg"),
            "wd": ("Stack washer dryers", "Stack washer dryer", "13–27 kg"),
        },
        "g": {"drum": "Drum", "speed": "Speed", "power": "Power", "energy": "Energy consumption", "conn": "Connections",
              "dims": "Dimensions and weight", "use": "Use", "washer": "Washer", "dryer": "Dryer"},
        "r": {"load": "Load capacity", "vol": "Volume", "dia": "Diameter", "depth": "Depth", "wash": "Washing speed",
              "mid": "Mid spin speed", "spin": "High spin speed", "g": "G-force", "motor": "Motor",
              "heat": "Electric heating", "inv": "Inverter", "fan": "Fan motor", "gas": "Gas consumption",
              "btu": "Thermal power", "air": "Air flow", "water": "Water inlet", "drain": "Drain",
              "gasin": "Gas inlet", "exh": "Exhaust pipe", "size": "Dimensions (W × D × H)",
              "net": "Net weight", "box": "Shipping box", "gross": "Gross weight", "heating": "Heating",
              "usage": "Operation", "tumble": "Tumbler speed"},
        "usage": "Coin-operated self-service or on-premise laundry (OPL)",
        "heat_w": "Electricity, hot water or steam",
        "heat_d": "Gas, electricity or steam",
        "heat_wd": "Washer: electricity, hot water or steam. Dryer: gas, electricity or steam",
        "dec": ".", "thou": ",",
    },
}

ORDER = ["w", "ds", "dd", "wd"]
PHOTO = {"w": ("w_front", "w_side"), "ds": ("ds_front", "ds_side"), "dd": ("dd_front", "dd_side"), "wd": ("wd_front", "wd_side")}
NEW = {"LX35-W", "LX45-W"}  # новые позиции (ТЗ п.3)


def num(v, lang, dec=None):
    """1000 -> '1000' (без разделителя: обороты, мм); 55000 -> '55.000'; 2.2 -> '2,2'."""
    t = T[lang]
    if isinstance(v, str):
        return v
    if isinstance(v, float) and not v.is_integer():
        s = f"{v:.{dec}f}" if dec is not None else f"{v:g}"
        return s.replace(".", t["dec"])
    v = int(v)
    if v >= 10000:
        return f"{v:,}".replace(",", t["thou"])
    return str(v)


def x(s: str) -> str:
    """'839×985×1365' -> '839 × 985 × 1365'; '3×3' -> '3 × 3'."""
    return s.replace("×", " × ")


def heat_total(h: str) -> float:
    a, b = h.split("×")
    return float(a) * float(b)


def models(cat):
    d = SRC[cat.upper()]
    return d["model"]


def rows(cat, lang):
    """Полная ficha: [(группа, подпись, [значения по моделям])]."""
    t = T[lang]; g = t["g"]; r = t["r"]
    d = SRC[cat.upper()]
    n = len(d["model"])
    kg = d["kg"]
    out = []
    add = lambda grp, key, vals: out.append((grp, r[key] if key in r else key, vals))
    if cat == "w":
        add(g["drum"], "load", [f"{k} kg" for k in kg])
        add(g["drum"], "vol", [f"{v} L" for v in d["vol_l"]])
        add(g["drum"], "dia", [f"{v} mm" for v in d["drum_d"]])
        add(g["drum"], "depth", [f"{v} mm" for v in d["drum_depth"]])
        add(g["speed"], "wash", [f"{v} rpm" for v in d["wash_rpm"]])
        add(g["speed"], "mid", [f"{v} rpm" for v in d["mid_rpm"]])
        add(g["speed"], "spin", [f"{v} rpm" for v in d["spin_rpm"]])
        add(g["speed"], "g", [str(v) for v in d["g"]])
        add(g["power"], "motor", [f"{num(v, lang, 1)} kW" for v in d["motor_kw"]])
        add(g["power"], "heat", [f"{num(heat_total(v), lang)} kW ({x(v)})" for v in d["heat_kw"]])
        add(g["power"], "inv", [f"{num(v, lang, 1)} kW" for v in d["inv_kw"]])
        add(g["conn"], "water", d["water_in"])
        add(g["conn"], "drain", d["drain"])
    elif cat in ("ds", "dd"):
        m = "2 × " if cat == "dd" else ""
        add(g["drum"], "load", [f"{m}{k} kg" for k in kg])
        add(g["drum"], "vol", [f"{m}{v} L" for v in d["vol_l"]])
        add(g["drum"], "dia", [f"{v} mm" for v in d["drum_d"]])
        add(g["drum"], "depth", [f"{v} mm" for v in d["drum_depth"]])
        add(g["power"], "motor", [f"{m}{num(v, lang, 2)} kW" for v in d["motor_kw"]])
        add(g["power"], "fan", [f"{m}{num(v, lang, 2)} kW" for v in d["fan_kw"]])
        add(g["power"], "heat", [f"{m}{num(v, lang, 1)} kW" for v in d["heat_kw"]])
        add(g["energy"], "gas", [f"{m}{num(v, lang, 1)} kg/h" for v in d["gas_kgh"]])
        add(g["energy"], "btu", [f"{m}{num(v, lang)} BTU/h" for v in d["btu"]])
        add(g["energy"], "air", [f"{m}{num(v, lang)} m³/h" for v in d["air_m3h"]])
        add(g["conn"], "gasin", [d["gas_in"]] * n)
        add(g["conn"], "exh", [f"{m}{d['exhaust_mm']} mm"] * n)
    elif cat == "wd":
        add(g["drum"], "load", [f"{k} + {k} kg" for k in kg])
        add(g["drum"], "vol", [f"{v} L" for v in d["vol_l"]])
        add(g["drum"], "dia", [f"{v} mm" for v in d["drum_d"]])
        add(g["washer"], "spin", [f"{v} rpm" for v in d["spin_rpm"]])
        add(g["washer"], "g", [str(v) for v in d["g"]])
        add(g["washer"], "motor", [f"{num(v, lang, 1)} kW" for v in d["motor_kw"]])
        add(g["washer"], "heat", [f"{num(heat_total(v), lang)} kW ({x(v)})" for v in d["heat_kw"]])
        add(g["washer"], "inv", [f"{num(v, lang, 1)} kW" for v in d["inv_kw"]])
        add(g["dryer"], "motor", [f"{num(v, lang, 2)} kW" for v in d["d_motor_kw"]])
        add(g["dryer"], "fan", [f"{num(v, lang, 2)} kW" for v in d["d_fan_kw"]])
        add(g["dryer"], "heat", [f"{num(v, lang, 1)} kW" for v in d["d_heat_kw"]])
        add(g["dryer"], "gas", [f"{num(v, lang, 1)} kg/h" for v in d["gas_kgh"]])
        add(g["dryer"], "btu", [f"{num(v, lang)} BTU/h" for v in d["btu"]])
        add(g["dryer"], "air", [f"{num(v, lang)} m³/h" for v in d["air_m3h"]])
        add(g["conn"], "water", [d["water_in"]] * n)
        add(g["conn"], "drain", [d["drain"]] * n)
        add(g["conn"], "gasin", [d["gas_in"]] * n)
        add(g["conn"], "exh", [f"{d['exhaust_mm']} mm"] * n)
    add(g["dims"], "size", [f"{x(v)} mm" for v in d["dims"]])
    add(g["dims"], "net", [f"{v} kg" for v in d["net_kg"]])
    add(g["dims"], "box", [f"{x(v)} mm" for v in d["box"]])
    add(g["dims"], "gross", [f"{v} kg" for v in d["gross_kg"]])
    add(g["use"], "heating", [t[{"w": "heat_w", "ds": "heat_d", "dd": "heat_d", "wd": "heat_wd"}[cat]]] * n)
    add(g["use"], "usage", [t["usage"]] * n)
    return out


def key_rows(cat, i, lang="es"):
    """Короткая ficha одной модели для карточки на сайте."""
    full = rows(cat, lang)
    r = T[lang]["r"]
    want = {
        "w": ["load", "vol", "spin", "g", "heat", "size", "net"],
        "ds": ["load", "vol", "heat", "gas", "air", "size", "net"],
        "dd": ["load", "vol", "heat", "gas", "air", "size", "net"],
        "wd": ["load", "vol", "spin", "g", "heat", "gas", "size", "net"],
    }[cat]
    labels = [r[k] for k in want]
    seen, out = set(), []
    for grp, label, vals in full:
        if label in labels and (label, grp) not in seen:
            # в колонне две «Calefacción eléctrica»: подписываем, чья
            lab = label
            if cat == "wd" and grp in (T[lang]["g"]["washer"], T[lang]["g"]["dryer"]) and label in (r["heat"],):
                lab = f"{label} ({grp.lower()})"
            if cat == "wd" and label == r["gas"]:
                lab = f"{label} ({T[lang]['g']['dryer'].lower()})"
            seen.add((label, grp)); out.append((lab, vals[i]))
    return out


def dims(cat, i):
    w, d, h = (int(v) for v in SRC[cat.upper()]["dims"][i].split("×"))
    return w, d, h


if __name__ == "__main__":
    for c in ORDER:
        print(c, models(c))
        for row in rows(c, "es"):
            print("  ", row[0], "|", row[1], "|", row[2][:3])
        print("  key:", key_rows(c, 0))
