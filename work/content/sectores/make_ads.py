"""Google Ads для /sectores/: из данных ниш (ключ "ads" в nichos_*.py).

  python3 -I work/content/sectores/make_ads.py

Пишет в work/content/sectores/:
  google_ads.csv             одна строка на нишу: группа, ключи exact/phrase, минус-слова, 10 заголовков, 4 описания, URL
  ads_editor_anuncios.csv    импорт в Google Ads Editor: адаптивные объявления (RSA)
  ads_editor_palabras.csv    импорт в Google Ads Editor: ключи и минус-слова по группам + общие минус-слова кампании
Проверяет: заголовок <= 30, описание <= 90, путь <= 15 символов, без длинного тире.
"""
import csv
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = "https://lamalux.online"
CAMPAIGN = "LamaLux | Sectores | Search ES"

# Минус-слова уровня кампании: research_keywords.md, «Negativas generales»
NEG_CAMPAIGN = [
    "doméstica", "hogar", "carga superior", "portátil", "mini", "segunda mano", "usada", "ocasión", "wallapop", "milanuncios",
    "reparación", "avería", "código error", "recambios", "repuestos", "servicio técnico", "manual", "pdf", "instrucciones",
    "empleo", "trabajo", "oferta de trabajo", "sueldo", "curso", "oposiciones", "cerca de mí", "horario", "precio kilo",
    "precio por lavado", "hidrolavadora", "a presión", "kärcher", "lavavajillas", "mercado libre", "liverpool", "sodimac",
    "coppel", "elektra", "lavarropas", "méxico", "colombia", "chile", "argentina", "perú",
]


def load():
    out = []
    for f in sorted(HERE.glob("nichos_*.py")):
        ns = {}
        exec(f.read_text(encoding="utf-8"), ns)
        out += ns.get("NICHOS", [])
    return sorted(out, key=lambda n: n["slug"])


def ascii_path(s, n=15):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:n].rstrip("-")


def main():
    ns = load()
    errs = []
    for n in ns:
        a = n.get("ads") or {}
        for h in a.get("headlines", []):
            if len(h) > 30:
                errs.append(f'{n["slug"]}: título {len(h)} > 30: {h}')
        for d in a.get("descriptions", []):
            if len(d) > 90:
                errs.append(f'{n["slug"]}: descripción {len(d)} > 90: {d}')
        if len(a.get("headlines", [])) != 10 or len(a.get("descriptions", [])) != 4:
            errs.append(f'{n["slug"]}: hacen falta 10 títulos y 4 descripciones')
        for t in [*a.get("headlines", []), *a.get("descriptions", [])]:
            if "—" in t:
                errs.append(f'{n["slug"]}: raya larga en {t}')
    if errs:
        print("\n".join(errs))
        sys.exit(1)

    with open(HERE / "google_ads.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["Nicho", "Grupo de anuncios", "URL final", "H1 de la página", "Palabras clave exactas", "Palabras clave de frase", "Negativas del grupo"]
                   + [f"Título {i}" for i in range(1, 11)] + [f"Descripción {i}" for i in range(1, 5)])
        for n in ns:
            a = n["ads"]
            w.writerow([n["name"], a["group"], f'{SITE}/sectores/{n["slug"]}/', n["h1"], "; ".join(f"[{k}]" for k in a["exact"]),
                        "; ".join(f'"{k}"' for k in a["phrase"]), "; ".join(a["neg"])] + a["headlines"] + a["descriptions"])
        w.writerow([])
        w.writerow(["Negativas de campaña (todas las campañas, concordancia de frase)", "; ".join(NEG_CAMPAIGN)])

    with open(HERE / "ads_editor_anuncios.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["Campaign", "Ad group", "Ad type", "Final URL", "Path 1", "Path 2"]
                   + [f"Headline {i}" for i in range(1, 11)] + [f"Description {i}" for i in range(1, 5)])
        for n in ns:
            a = n["ads"]
            w.writerow([CAMPAIGN, a["group"], "Responsive search ad", f'{SITE}/sectores/{n["slug"]}/', "sectores", ascii_path(n["short"])]
                       + a["headlines"] + a["descriptions"])

    with open(HERE / "ads_editor_palabras.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["Campaign", "Ad group", "Keyword", "Criterion Type"])
        for n in ns:
            a = n["ads"]
            for k in a["exact"]:
                w.writerow([CAMPAIGN, a["group"], k, "Exact"])
            for k in a["phrase"]:
                w.writerow([CAMPAIGN, a["group"], k, "Phrase"])
            for k in a["neg"]:
                w.writerow([CAMPAIGN, a["group"], k, "Negative Phrase"])
        for k in NEG_CAMPAIGN:
            w.writerow([CAMPAIGN, "", k, "Campaign Negative Phrase"])
    print(f"{len(ns)} grupos: google_ads.csv, ads_editor_anuncios.csv, ads_editor_palabras.csv")


if __name__ == "__main__":
    main()
