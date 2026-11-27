# Datos comunes de /sectores/: grupos del hub, pie de página y reglas de dimensionado.
# Las niches están en nichos_*.py (lista NICHOS en cada archivo). Esquema: ver README.md de esta carpeta.
# Reglas: español de España, tuteo, frases cortas, sin raya larga, ninguna cifra sin fuente (o marcada como orientativa).

GROUPS = [
    ("alojamiento", "Alojamiento"),
    ("cuidado", "Residencias, salud e infancia"),
    ("belleza", "Belleza y deporte"),
    ("restauracion", "Restauración"),
    ("oficios", "Limpieza, coches y animales"),
    ("edificios", "Edificios y residencias"),
    ("lavanderia", "Lavandería como negocio"),
]

# Negocio que llega al quiz (data-quiz). El quiz busca un botón que empiece por la PRIMERA palabra:
# «Residencia de mayores» caería en «Residencia de estudiantes», «Lavandería industrial» en «Lavandería autoservicio».
# Por eso estas etiquetas empiezan por una palabra sin botón. Sin entrada aquí se usa n["biz"] (botón existente).
QUIZ_BIZ = {
    "residencias-de-mayores": "Geriátrico o residencia de mayores",
    "lavanderias-industriales": "Empresa de lavandería industrial",
    "apartamentos-turisticos": "Apartamentos turísticos",
    "campings": "Camping",
    "clinicas-y-fisioterapia": "Clínica o centro de fisioterapia",
    "guarderias-y-escuelas-infantiles": "Escuela infantil o guardería",
    "comunidades-de-vecinos": "Comunidad de vecinos o edificio",
    "peluquerias-y-barberias": "Peluquería o barbería",
    "centros-de-estetica-y-spa": "Centro de estética o spa",
    "gimnasios": "Gimnasio o centro deportivo",
    "clubes-deportivos": "Club deportivo",
    "restaurantes-y-catering": "Restaurante o catering",
    "empresas-de-limpieza": "Empresa de limpieza",
    "lavaderos-de-coches": "Lavadero de coches",
    "veterinarias-y-peluquerias-caninas": "Clínica veterinaria o peluquería canina",
    "hipicas": "Hípica o centro ecuestre",
}

# Alt de las fotos del bloque «Lo que lava…» (gen_sx.py, DETAIL). Sin foto: se muestra la máquina real con sus medidas.
DET_ALT = {
    "clinicas-y-fisioterapia": "Camilla de fisioterapia con toalla limpia y toallas dobladas en una estantería",
    "residencias-de-estudiantes": "Habitación de residencia de estudiantes con bolsa de ropa sucia y edredón doblado",
    "comunidades-de-vecinos": "Cesto con ropa limpia doblada y un edredón en la sala común de un edificio",
    "lavanderias-industriales": "Carros con sábanas y toallas de hotel dobladas en una lavandería industrial",
    "tintorerias": "Prendas limpias en perchas con funda en el mostrador de una tintorería",
    "hoteles": "Carro de pisos con sábanas y toallas usadas en una saca de lona",
    "residencias-de-mayores": "Ropa personal de punto y una manta doblada en un cesto de una residencia",
    "apartamentos-turisticos": "Juego de sábanas y toallas limpias sobre la cama de un apartamento turístico",
    "peluquerias-y-barberias": "Toallas negras de peluquería con restos de tinte y pelo cortado",
    "gimnasios": "Toalla de gimnasio usada en el suelo junto a una kettlebell",
    "restaurantes-y-catering": "Mantel blanco con una mancha de vino tinto y migas",
    "centros-de-estetica-y-spa": "Toalla de spa con una mancha de aceite de masaje junto a un frasco y piedras",
    "empresas-de-limpieza": "Mopas y bayetas de microfibra usadas dentro de un cubo",
    "hipicas": "Manta de caballo con barro y pelo colgada en la puerta de una cuadra",
    "clubes-deportivos": "Medias, espinilleras y camisetas de fútbol con barro en el banco del vestuario",
}

# Orden del tendedero de fotos del hub (prioridad comercial, research_keywords.md)
RAIL = ["hoteles", "residencias-de-mayores", "apartamentos-turisticos", "peluquerias-y-barberias", "gimnasios", "restaurantes-y-catering",
        "campings", "hostels-y-albergues", "centros-de-estetica-y-spa", "empresas-de-limpieza", "hipicas", "clubes-deportivos",
        "guarderias-y-escuelas-infantiles", "veterinarias-y-peluquerias-caninas", "lavaderos-de-coches"]

FOOTER_SLUGS = ["hoteles", "residencias-de-mayores", "peluquerias-y-barberias", "gimnasios", "apartamentos-turisticos", "restaurantes-y-catering"]

# Dimensionado (igual en Python y en sectores.js). Fuentes: research_norms.md, apartado «Sizing rules».
# Un sector puede cambiar dry_ratio con calc["dry_ratio"].
SIZING = {
    "cycle_min": 60,     # minutos por lavado con carga y descarga (Electrolux WH6-27: 60 min a 60 °C a carga completa)
    "fill": 0.8,         # llenado del tambor que usamos para calcular (microfibra: 80 a 90 %, Hospeco/CleanLink)
    "dry_ratio": 1.0,    # kg de secadora por kg de lavadora (secadoras medidas a 1:18 L/kg, el doble de tambor)
    "text": ("Contamos un lavado por hora de lavandería, con carga y descarga: un programa de 60 °C a carga completa dura unos 60 minutos "
             "en una lavadora industrial. Llenamos el tambor al 80 % de su capacidad, un margen prudente. Por cada kilo de lavadora "
             "proponemos al menos un kilo de secadora: las secadoras se miden con un tambor del doble de volumen por kilo "
             "(en LamaLux, 229 litros la LX13-DS frente a 116 litros la LX13-W)."),
    "sources": [
        ("Ficha Electrolux Professional WH6-27: programa ECO 60 °C, 60 minutos a carga completa", "https://www.hospitalityhub.com.au/electrolux-professional-commercial-washer-extractor-wh6-27/p/286499"),
        ("Milnor, Sizing and Planning a Laundry: cargas por hora y factores de carga", "https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf"),
        ("Electrolux Professional, secadoras Line 6000: factor de llenado 1:18", "https://tools.electroluxprofessional.com/Mirror/Doc/ELS/BRO/EPR-Line6000-DryersBrochure-2023_LR.pdf"),
    ],
}
