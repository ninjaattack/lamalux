"""Проверка данных ниш без сборки сайта.

  python3 -I work/content/sectores/check.py                 # все nichos_*.py
  python3 -I work/content/sectores/check.py nichos_oficios.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
SPEC = json.loads((ROOT / "work" / "specs_source.json").read_text(encoding="utf-8"))
MODELS = {m: cat.lower() for cat in ("W", "DS", "DD", "WD") for m in SPEC[cat]["model"]}
GUIDES = {f.stem for f in (ROOT / "work" / "content" / "guides").glob("*.json")}
base = {}
exec((HERE / "nichos.py").read_text(encoding="utf-8"), base)
GROUPS = {g for g, _ in base["GROUPS"]}
BIZ = {"Lavandería autoservicio", "Hostel o apartahotel", "Residencia de estudiantes", "Hotel o restaurante", "Tintorería", "Otro negocio"}
REQ = ["slug", "group", "name", "short", "h1", "title", "desc", "answer", "for", "biz", "cta", "wash", "pain", "textiles", "calc",
       "machines_title", "machines_lead", "machines", "features_title", "features", "faq_who", "faq", "final", "guides", "related", "ads"]


def walk(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from walk(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from walk(v)


def check(n, slugs):
    e = []
    s = n.get("slug", "?")
    for k in REQ:
        if k not in n:
            e.append(f"falta {k}")
    if e:
        return [f"{s}: {x}" for x in e]
    lim = {"title": 60, "desc": 155, "short": 22, "cta": 32}
    for k, L in lim.items():
        if len(n[k]) > L:
            e.append(f"{k} {len(n[k])} > {L}: {n[k]}")
    if not re.fullmatch(r"[a-z0-9-]+", s):
        e.append("slug no ascii")
    if n["group"] not in GROUPS:
        e.append(f"group {n['group']}")
    if n["biz"] not in BIZ:
        e.append(f"biz {n['biz']}")
    for t in walk(n):
        if "—" in t:
            e.append(f"raya larga: {t[:60]}")
    for mid, _ in n["machines"]:
        if mid not in MODELS:
            e.append(f"modelo {mid}")
    for g in n["guides"]:
        if g not in GUIDES:
            e.append(f"guía {g}")
    for r in n["related"]:
        if r not in slugs:
            e.append(f"related {r} (no existe aún)")
    c = n["calc"]
    if c.get("plans"):
        pass
    else:
        for mid in c["washers"] + c.get("dryers", []):
            if mid not in MODELS:
                e.append(f"calc modelo {mid}")
        if not all(MODELS[m] in ("w", "wd") for m in c["washers"]):
            e.append("calc washers: solo -W o -WD")
        if c.get("dryers") and len({MODELS[m] for m in c["dryers"]}) != 1:
            e.append("calc dryers: una sola familia (DS o DD)")
        if any(MODELS[m] == "wd" for m in c["washers"]) and c.get("dryers"):
            e.append("calc: con columnas WD, dryers = []")
        if not re.fullmatch(r"[\sA-Za-z_0-9.+\-*/()]+", c["expr"]):
            e.append("expr con caracteres no permitidos")
        try:
            v = {i["id"]: i["val"] for i in c["inputs"]}
            kg = eval(c["expr"], {"__builtins__": {}}, v)
            for i in c["inputs"]:
                if not (i["min"] <= i["val"] <= i["max"]):
                    e.append(f"input {i['id']} val fuera de rango")
            print(f"  {s}: {kg:.1f} kg/día por defecto")
        except Exception as x:
            e.append(f"expr: {x}")
        if c.get("sources") is None:
            e.append("calc.sources (lista, puede estar vacía)")
    a = n["ads"]
    for h in a.get("headlines", []):
        if len(h) > 30:
            e.append(f"headline {len(h)} > 30: {h}")
    for d in a.get("descriptions", []):
        if len(d) > 90:
            e.append(f"description {len(d)} > 90: {d}")
    if len(a.get("headlines", [])) != 10 or len(a.get("descriptions", [])) != 4:
        e.append("ads: 10 headlines y 4 descriptions")
    if not (5 <= len(n["faq"]) <= 7):
        e.append("faq: 5 a 7")
    return [f"{s}: {x}" for x in e]


if __name__ == "__main__":
    files = [HERE / a for a in sys.argv[1:]] or sorted(HERE.glob("nichos_*.py"))
    allns = []
    for f in sorted(HERE.glob("nichos_*.py")):
        ns = {}
        try:
            exec(f.read_text(encoding="utf-8"), ns)
            allns += ns.get("NICHOS", [])
        except Exception as x:
            print(f"{f.name}: no carga: {x}")
    slugs = {n["slug"] for n in allns}
    errs = []
    for f in files:
        ns = {}
        exec(f.read_text(encoding="utf-8"), ns)
        print(f.name)
        for n in ns.get("NICHOS", []):
            errs += check(n, slugs)
    print("\n".join(errs) if errs else "OK")
