# Páginas «nicho × ciudad» (fase 1, research_notes/…/nicho_x_ciudad.md, apartados 5 y 6).
# Solo hoteles, apartamentos turísticos y lavandería autoservicio, donde hay datos oficiales por municipio (INE EOH, EOAP, VTE).
# Datos: work/content/sectores/ine/ine_ciudades.json (ine_fetch.py). Puntos: códigos de INE (ver POINTS en ine_fetch.py).
#
# index=True solo si hay ≥3 indicadores oficiales locales Y un elemento propio local de LamaLux o Flander.
# Hoy eso solo se cumple en Valencia (sede y 17 lavanderías Flander). El resto: noindex,follow (fuera del sitemap),
# sirven como landing de Ads y se abren al índice cuando el cliente mande casos locales.

CIUDADES = [
    # hoteles: 6 ciudades + 3 hubs regionales
    {"nicho": "hoteles", "slug": "madrid", "name": "Madrid", "city": "madrid", "points": ["G2"]},
    {"nicho": "hoteles", "slug": "barcelona", "name": "Barcelona", "city": "barcelona", "points": ["08019"]},
    {"nicho": "hoteles", "slug": "palma", "name": "Palma", "city": "palma", "points": ["07040"], "isla": "Mallorca"},
    {"nicho": "hoteles", "slug": "sevilla", "name": "Sevilla", "city": "sevilla", "points": ["K2"]},
    {"nicho": "hoteles", "slug": "valencia", "name": "Valencia", "city": "valencia", "points": ["L5"], "local": True, "index": True},
    {"nicho": "hoteles", "slug": "malaga", "name": "Málaga", "city": "malaga", "points": ["H1"]},
    {"nicho": "hoteles", "slug": "canarias", "name": "Canarias", "region": True, "en": "en Canarias", "zonas": "/zonas/canarias/",
     "lat": 28.29, "lon": -15.63, "isla": "las islas",
     "points": ["J0", "A1", "H7", "B7", "I4", "M4", "G6", "L0", "H4", "K7", "B4", "F5", "J5"]},
    {"nicho": "hoteles", "slug": "costa-del-sol", "name": "Costa del Sol", "region": True, "en": "en la Costa del Sol", "near": "malaga",
     "lat": 36.51, "lon": -4.88, "points": ["L2", "G3", "C2", "E6", "P4", "H3"]},
    {"nicho": "hoteles", "slug": "costa-blanca", "name": "Costa Blanca", "region": True, "en": "en la Costa Blanca", "near": "alicante",
     "lat": 38.54, "lon": -0.13, "points": ["03031", "03014", "03063", "03018", "03133"]},
    # apartamentos turísticos: 5 ciudades
    {"nicho": "apartamentos-turisticos", "slug": "madrid", "name": "Madrid", "city": "madrid", "points": ["G2"]},
    {"nicho": "apartamentos-turisticos", "slug": "malaga", "name": "Málaga", "city": "malaga", "points": ["H1"]},
    {"nicho": "apartamentos-turisticos", "slug": "barcelona", "name": "Barcelona", "city": "barcelona", "points": ["08019"]},
    {"nicho": "apartamentos-turisticos", "slug": "sevilla", "name": "Sevilla", "city": "sevilla", "points": ["K2"]},
    {"nicho": "apartamentos-turisticos", "slug": "valencia", "name": "Valencia", "city": "valencia", "points": ["L5"], "local": True, "index": True},
    # lavandería autoservicio (inversor): Valencia con la red Flander, Madrid y Barcelona
    {"nicho": "lavanderia-autoservicio", "slug": "valencia", "name": "Valencia", "city": "valencia", "points": ["L5"], "local": True, "index": True},
    {"nicho": "lavanderia-autoservicio", "slug": "madrid", "name": "Madrid", "city": "madrid", "points": ["G2"]},
    {"nicho": "lavanderia-autoservicio", "slug": "barcelona", "name": "Barcelona", "city": "barcelona", "points": ["08019"]},
]

# Tablas INE para enlazar en la página (versión para personas y API con los datos exactos)
INE_LINKS = {
    "eoh": [("INE, EOH por puntos turísticos (tabla 75198)", "https://www.ine.es/jaxiT3/Tabla.htm?t=75198")],
    "pern": [("INE, EOH viajeros y pernoctaciones por puntos turísticos (tabla 75197)", "https://www.ine.es/jaxiT3/Tabla.htm?t=75197")],
    "eoap": [("INE, EOAP apartamentos turísticos por puntos turísticos (tabla 75193)", "https://www.ine.es/jaxiT3/Tabla.htm?t=75193")],
    "vte": [("INE, viviendas turísticas por municipio, estadística experimental (tabla 39363)", "https://www.ine.es/jaxiT3/Tabla.htm?t=39363")],
}
