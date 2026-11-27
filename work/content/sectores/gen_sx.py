"""Атмосферные фото ниш для /sectores/ через Higgsfield Soul. БЕЗ машин в кадре (владелец забраковал
сгенерированные сцены с нашими машинами): только текстиль и место работы ниши.

  python3 -I work/content/sectores/gen_sx.py est            # цена
  python3 -I work/content/sectores/gen_sx.py run peluqueria # сгенерировать одну (кэш: повторно не платит)
  python3 -I work/content/sectores/gen_sx.py run all
  python3 -I work/content/sectores/gen_sx.py webp           # -> site/assets/img/sectores/<slug>-{480,960}.webp

Лимит раздела: $3.0 (считаем по work/hf_spend.jsonl, dest с префиксом sx_).
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "work"))
import hf  # noqa: E402

RAW = HERE / "hf"
OUT = ROOT / "site" / "assets" / "img" / "sectores"
IMG = "higgsfield-ai/soul/standard"
LIMIT = 3.0

LOOK = ("Photorealistic editorial still life, shot on a full-frame camera, 50mm lens, natural soft daylight, "
        "realistic fabric texture and fibres, shallow depth of field, calm and premium, Spain. "
        "No washing machines, no dryers, no appliances of any kind in the frame. No people's faces. "
        "Absolutely no text, no letters, no logos, no labels, no signage, no numbers anywhere in the image.")

STILLS = {  # slug: prompt (вертикаль 3:4)
    "peluquerias-y-barberias": "A tall neat stack of folded black and charcoal hand towels on a marble shelf in a modern "
        "Spanish barbershop, a leather barber chair softly out of focus behind, warm brass details, a folded black "
        "cutting cape on top of the stack, clean and stylish.",
    "lavaderos-de-coches": "A neat pile of folded microfiber cleaning cloths in blue, grey and yellow on the hood of a freshly "
        "detailed glossy dark car inside a bright detailing studio, water droplets beading on the paint, "
        "a spray bottle without label, soft reflections.",
    "gimnasios": "Rolled white gym towels stacked in a neat pyramid on a light oak bench in a modern gym changing room, "
        "grey lockers and a rack of dumbbells softly blurred behind, black rubber floor, morning light, fresh and clean. "
        "This is a changing room, not a laundry room: there are no machines or round doors anywhere.",
    "hoteles": "Crisp white hotel bed linen and folded white bath towels stacked on a housekeeping trolley in a bright "
        "hotel corridor on the Spanish coast, sunlight through a window, perfectly ironed, quiet luxury.",
    "apartamentos-turisticos": "A freshly made bed in a bright Mediterranean holiday apartment, white sheets, a set of "
        "folded towels at the foot of the bed ready for the next guests, a small suitcase by the door, terracotta "
        "floor, balcony light.",
    "hostels-y-albergues": "Wooden bunk beds in a bright modern hostel dormitory with crisp white sheets and neatly folded "
        "towels on each bed, colourful lockers, daylight from a large window, clean and cheerful.",
    "residencias-de-mayores": "A calm bright room in a modern Spanish care home, a hospital-style bed made with fresh "
        "white sheets and a light blue blanket, folded towels and a bathrobe on a chair, plants, gentle morning light, "
        "dignified and warm.",
    "restaurantes-y-catering": "A restaurant table set with a crisp white linen tablecloth and folded linen napkins, "
        "a stack of clean folded white tablecloths and napkins on a side station, wine glasses, warm evening light, "
        "elegant Spanish restaurant.",
    "centros-de-estetica-y-spa": "A spa treatment room with a massage table covered by a white sheet, rolled white "
        "towels and a folded white bathrobe, stones and a eucalyptus branch, warm candle-like light, serene.",
    "veterinarias-y-peluquerias-caninas": "A veterinary clinic examination room, a stack of folded soft pastel towels and small "
        "blankets on a stainless steel shelf, a dog leash hanging, a clean examination table, bright and calm.",
    "guarderias-y-escuelas-infantiles": "A nursery school nap room with small low beds made with colourful little "
        "sheets, a stack of folded children's bibs and small towels on a wooden shelf, soft toys, pastel colours, "
        "bright daylight.",
    "hipicas": "A tidy tack room in an equestrian centre, folded horse rugs and quilted saddle pads in navy and grey "
        "stacked on wooden racks, leather saddles softly blurred, warm afternoon light, hay dust in the air.",
    "campings": "A sunny campsite in Spain with pine trees, beach towels and sleeping bags hanging to dry on a line "
        "between trees, a tent and a camper van softly blurred, summer afternoon.",
    "empresas-de-limpieza": "Clean folded microfiber floor mop pads and cleaning cloths in blue, green and grey stacked on a stainless steel "
        "shelf in the storeroom of a professional cleaning company, a tidy row of mop handles and buckets softly blurred, bright and orderly.",
    "clubes-deportivos": "Football team kits, matching jerseys, shorts and socks, hung neatly in a row in a changing "
        "room with wooden benches, a mesh bag of balls on the floor, stadium light, no numbers, no crests, plain fabric.",
}


def mine():
    if not hf.SPEND.exists():
        return 0.0
    t = 0.0
    for x in hf.SPEND.read_text().splitlines():
        if x.strip():
            r = json.loads(x)
            if str(r.get("dest", "")).startswith("sx_") or str(r.get("request_id", "")) in _my_ids():
                t += float(r.get("usd") or 0)
    return round(t, 3)


def _my_ids():
    return {json.loads(p.read_text()).get("request_id") for p in RAW.glob("*.json")} if RAW.exists() else set()


RES720 = {"gimnasios"}  # segunda versión a 720p ($0,094): la primera tenía lavadoras en el fondo (hf/rejected/)

# 2.ª tanda (14.11, «que ninguna página parezca vacía»): foto del bloque «Lo que lava…», 4:3, 720p ($0,094).
# Sin foto de hero: ambiente del sector. Con foto: el problema en primer plano (textil sucio). Límite extra $1,5.
DETAIL = {
    "clinicas-y-fisioterapia-det": "A physiotherapy clinic treatment room, a padded treatment table with a fresh white towel and a face-hole "
        "cover, a neat stack of folded white towels and pillowcases on a wooden shelf, a foam roller, soft daylight, calm and clean.",
    "residencias-de-estudiantes-det": "A modern student residence bedroom in Spain, a full fabric laundry bag and a folded duvet on the bed, "
        "a desk with a closed laptop and books, a backpack on the chair, evening light, cozy and tidy.",
    "comunidades-de-vecinos-det": "A bright communal room of a modern Spanish apartment building, a woven laundry basket full of freshly "
        "folded clothes and a folded duvet on a light oak bench, a potted plant, white walls, morning light.",
    "lavanderias-industriales-det": "Rolling laundry carts piled high with crisp folded white hotel sheets and towels in a bright clean linen "
        "room, stainless steel shelving with more stacked linen, orderly and professional. Only carts, shelves and linen.",
    "tintorerias-det": "A dry cleaner's shop counter in Spain, freshly cleaned garments on hangers under clear plastic covers on a rail, "
        "a folded wool coat and a silk blouse on the counter, warm light, elegant and tidy.",
    "hoteles-det": "Close-up of a hotel housekeeping cart with used white bed sheets and towels gathered in a canvas laundry bag, "
        "a fresh folded stack beside it, soft corridor light.",
    "residencias-de-mayores-det": "Close-up of soft knitted cardigans, cotton nightgowns and a light blue blanket neatly folded in a "
        "wicker basket in a bright care home room, gentle light, warm and dignified.",
    "apartamentos-turisticos-det": "Close-up of a set of fresh folded white sheets and towels with a small sprig of lavender on a bed "
        "in a Mediterranean holiday apartment, ready for the next guests, soft sunlight.",
    "peluquerias-y-barberias-det": "Macro close-up of black salon towels with faint hair dye stains and a few cut hair strands on them, "
        "on a marble counter next to a comb and scissors, shallow depth of field.",
    "gimnasios-det": "Close-up of a used damp white gym towel crumpled on a black rubber gym floor next to a kettlebell, morning light, "
        "realistic cotton texture.",
    "restaurantes-y-catering-det": "Macro close-up of a white linen tablecloth with a red wine stain and a few breadcrumbs, the base of "
        "a wine glass and a folded linen napkin, warm evening light.",
    "centros-de-estetica-y-spa-det": "Close-up of a white spa towel with a glossy massage oil spot next to an amber glass bottle and "
        "smooth black stones, warm soft light.",
    "empresas-de-limpieza-det": "Close-up of used dirty grey microfiber mop pads and coloured cleaning cloths in a plastic bucket, dust "
        "and grime visible, bright utility room light.",
    "hipicas-det": "Close-up of a navy quilted horse rug with mud splashes and horse hair, hanging over a wooden stable door, warm "
        "afternoon light, hay in the background.",
    "clubes-deportivos-det": "Close-up of muddy football socks, shin guards and plain green training shirts piled on a wooden changing "
        "room bench, grass and mud stains, stadium light, plain fabric.",
}
STILLS.update(DETAIL)
RES720 |= set(DETAIL)
LIMIT = 3.0 + 1.5


def payload(slug):
    return {"prompt": f"{STILLS[slug]} {LOOK}", "aspect_ratio": "4:3" if slug in DETAIL else "3:4",
            "resolution": "720p" if slug in RES720 else "1080p", "num_images": 1}


def run(slugs):
    todo = [s for s in slugs if not (RAW / f"sx_{s}.jpg").exists()]
    cost = sum(0.094 if s in RES720 else 0.188 for s in todo)
    if mine() + cost > LIMIT + 1e-6:
        raise SystemExit(f"лимит раздела: потрачено ${mine():.2f} + ${cost:.2f} > ${LIMIT:.2f}")
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda s: hf.run(IMG, payload(s), RAW / f"sx_{s}.jpg"), todo))
    print(f"раздел sectores: потрачено ${mine():.2f} из ${LIMIT:.2f}")


def webp():
    from PIL import Image
    OUT.mkdir(parents=True, exist_ok=True)
    for f in sorted(RAW.glob("sx_*.jpg")):
        slug = f.stem[3:]
        if (RAW / "fixed" / f.name).exists():  # fix_photos.py: recortes y desenfoques
            f = RAW / "fixed" / f.name
        im = Image.open(f).convert("RGB")
        for w in (480, 960):
            h = round(im.height * w / im.width)
            im.resize((w, h), Image.LANCZOS).save(OUT / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)
        print(slug, im.size)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "est"
    if cmd == "est":
        print(f"{len(STILLS)} фото ≈ ${0.188 * len(STILLS):.2f}; потрачено разделом ${mine():.2f} из ${LIMIT:.2f}")
    elif cmd == "run":
        run(list(STILLS) if sys.argv[2] == "all" else sys.argv[2].split(","))
    elif cmd == "webp":
        webp()
