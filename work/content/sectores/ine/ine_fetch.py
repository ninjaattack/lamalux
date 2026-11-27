"""Данные INE для страниц «ниша × город» (/sectores/<nicho>/<ciudad>/). Только официальная статистика.

  python3 -I work/content/sectores/ine/ine_fetch.py fetch   # скачать сырые ответы API в raw/ (с датой)
  python3 -I work/content/sectores/ine/ine_fetch.py build   # raw/ -> ine_ciudades.json (то, что читает sectores.py)

Таблицы (API https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/<id>):
  75198 EOH, puntos turísticos: establecimientos, plazas, habitaciones, grado de ocupación, personal (12 últimos meses)
  75197 EOH, puntos turísticos: viajeros y pernoctaciones
  75193 EOAP (apartamentos turísticos), puntos turísticos: apartamentos, plazas, ocupación
  39363 VTE (experimental): viviendas turísticas y plazas por municipio (último periodo)
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
API = "https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/{t}?nult={n}&tip=AM"
TABLES = {"75198": 12, "75197": 12, "75193": 12, "39363": 1}


def fetch():
    RAW.mkdir(parents=True, exist_ok=True)
    for t, n in TABLES.items():
        url = API.format(t=t, n=n)
        req = urllib.request.Request(url, headers={"User-Agent": "lamalux-site/1.0"})
        with urllib.request.urlopen(req, timeout=180) as r:
            data = r.read()
        (RAW / f"{t}.json").write_bytes(data)
        (RAW / f"{t}.meta.json").write_text(json.dumps({"url": url, "fetched": time.strftime("%Y-%m-%d %H:%M")}, ensure_ascii=False))
        print(t, len(data), "bytes")


# Puntos turísticos que usamos: código del punto en EOH/EOAP -> código INE del municipio (para VTE 39363).
# Los códigos de punto son de INE (alfanuméricos en muchos casos): ver raw/75198.json, MetaData «PUNTOS TURISTÍCOS».
POINTS = {
    "G2": "28079", "08019": "08019", "07040": "07040", "K2": "41091", "L5": "46250", "H1": "29067",
    # Canarias
    "A1": "38001", "B4": "35003", "B7": "38006", "G6": "35012", "H4": "35014", "F5": "35016", "I4": "38028", "H7": "35015",
    "J0": "35019", "J5": "38038", "K7": "35024", "L0": "35028", "M4": "35034",
    # Costa del Sol (sin Málaga capital, que tiene su página)
    "C2": "29025", "P4": "29051", "E6": "29054", "G3": "29069", "H3": "29075", "L2": "29901", "Q9": "29070",
    # Costa Blanca
    "03014": "03014", "03018": "03018", "03031": "03031", "03063": "03063", "03133": "03133", "03047": "03047", "03082": "03082",
}
MES = {f"M{i:02d}": n for i, n in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
                                               "septiembre", "octubre", "noviembre", "diciembre"], 1)}


def _series(t):
    """{(punto, concepto, origen): [(año, 'Mxx', valor, tipo)]} de una tabla por puntos turísticos."""
    out = {}
    for s in json.loads((RAW / f"{t}.json").read_text(encoding="utf-8")):
        md = {m["T3_Variable"]: m for m in s["MetaData"]}
        p = md.get("PUNTOS TURISTÍCOS")
        if not p or p["Codigo"] not in POINTS:
            continue
        key = (p["Codigo"], md["Concepto turístico"]["Nombre"], (md.get("RESIDENCIA/ORIGEN") or {}).get("Nombre", ""))
        out[key] = (p["Nombre"], sorted((d["Anyo"], d["T3_Periodo"], d["Valor"], d["T3_TipoDato"]) for d in s["Data"]))
    return out


def _avg(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 2) if xs else None


def build():
    eoh, pern, eoap = _series("75198"), _series("75197"), _series("75193")
    vte = {}
    for s in json.loads((RAW / "39363.json").read_text(encoding="utf-8")):
        md = {m["T3_Variable"]: m for m in s["MetaData"]}
        if "Municipios" in md and md["Municipios"]["Codigo"] in POINTS.values():
            c = md["Concepto turístico"]["Nombre"]
            v = vte.setdefault(md["Municipios"]["Codigo"], {"name": md["Municipios"]["Nombre"]})
            v[{"Viviendas turísticas": "viv", "Plazas": "plazas", "Plazas por vivienda turística": "ppv"}[c]] = s["Data"][0]["Valor"]
            v["period"] = f'{MES[s["Data"][0]["T3_Periodo"]]} de {s["Data"][0]["Anyo"]}'
    out = {"_meta": {"fetched": json.loads((RAW / "75198.meta.json").read_text())["fetched"],
                     "sources": {t: json.loads((RAW / f"{t}.meta.json").read_text())["url"] for t in TABLES}}, "points": {}}
    for code, muni in POINTS.items():
        rec = {"code": code, "muni": muni}

        def block(series, concepts, prefix):
            got = {}
            for key, label in concepts.items():
                k = (code, key, "")
                if k in series:
                    name, data = series[k]
                    rec["name"] = name
                    got[label] = [v for _, _, v, _ in data]
                    got["months"] = [f"{MES[p][:3]} {str(y)[2:]}" for y, p, _, _ in data]
                    got["period"] = f"{MES[data[0][1]]} de {data[0][0]} a {MES[data[-1][1]]} de {data[-1][0]}"
                    got["provisional"] = sorted({f"{MES[p]} {y}" for y, p, _, t in data if t == "Provisional"})
            if got:
                for label in concepts.values():
                    if label in got and not label.startswith("occ"):
                        got[label + "_avg"] = _avg(got[label])
                for label in [l for l in concepts.values() if l.startswith("occ") and l in got]:
                    vals = got[label]
                    got[label + "_avg"] = _avg(vals)
                    ok = [(v, i) for i, v in enumerate(vals) if v is not None]
                    if ok:
                        mx, i = max(ok)
                        got[label + "_peak"] = mx
                        got[label + "_peak_month"] = got["months"][i]
                rec[prefix] = got

        block(eoh, {"Número de establecimientos abiertos estimados": "estab", "Número de habitaciones estimadas": "hab",
                    "Número de plazas estimadas": "plazas", "Grado de ocupación por habitaciones": "occ_hab",
                    "Grado de ocupación por plazas": "occ_plazas", "Personal empleado": "personal"}, "eoh")
        block(eoap, {"Número de apartamentos estimados": "aps", "Número de plazas estimadas": "plazas",
                     "Grado de ocupación por apartamentos": "occ_aps", "Personal empleado": "personal"}, "eoap")
        tot = {}
        for (c, concept, origin), (name, data) in pern.items():
            if c == code:
                t = tot.setdefault(concept, [0, 0, data[0], data[-1]])
                vals = [v for _, _, v, _ in data if v is not None]
                t[0] += sum(vals)
                if "xtranjero" in origin:
                    t[1] += sum(vals)
        if tot:
            p = tot.get("Pernoctaciones")
            rec["pern"] = {"total": p[0], "extranjero": p[1], "period": f"{MES[p[2][1]]} de {p[2][0]} a {MES[p[3][1]]} de {p[3][0]}"} if p else None
        rec["vte"] = vte.get(muni)
        out["points"][code] = rec
    (HERE / "ine_ciudades.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for code, r in out["points"].items():
        e = r.get("eoh") or {}
        print(code, r.get("name"), "hab", e.get("hab_avg"), "estab", e.get("estab_avg"), "occ", e.get("occ_hab_avg"), e.get("occ_hab_peak"),
              e.get("occ_hab_peak_month"), "vte", (r.get("vte") or {}).get("viv"), "eoap", (r.get("eoap") or {}).get("aps_avg"))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "fetch"
    if cmd == "fetch":
        fetch()
    elif cmd == "build":
        build()
