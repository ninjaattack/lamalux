# /sectores/: datos de las páginas por sector

Código: `src/sections/sectores.py` (HTML), `src/site/css/sectores.css`, `src/site/js/sectores.js`.
Datos: `nichos.py` (grupos, pie, reglas de dimensionado) y `nichos_*.py` (una lista `NICHOS` por archivo).
Fuentes: `research.md` (palabras clave, competidores, normas con enlaces). Objeto de referencia: `nichos_belleza.py`, peluquerías.

Construir solo el raadio: `python3 -I src/build_site.py --only sectores`. Anuncios: `python3 -I work/content/sectores/make_ads.py` → `google_ads.csv`.
Fotos de ambiente (sin máquinas): `gen_sx.py` (Higgsfield, límite del apartado $3).

## Reglas de contenido (duras)

- Español de España, tuteo, frases cortas. Sin raya larga «—». Sin mayúsculas en etiquetas. Sin «es importante destacar», «sin duda».
- **Ninguna cifra inventada.** Cifras de máquinas solo de `work/content/facts.md` / `specs.py`. Cifras externas (kg por habitación, toallas por cliente) solo con
  fuente en `calc.sources` (enlace visible en la página). Si no hay fuente, el valor por defecto se explica como «estimación orientativa» en `calc.how`
  y el usuario lo cambia con el deslizador.
- No sabemos (no afirmar): precios, financiación, renting, consumo de agua, voltaje, cobertura por regiones, clientes, certificados, normas que cumple.
- Flander: 17 lavanderías en Valencia, 4,5 ★, 515 reseñas. No decir que usan máquinas LamaLux.
- Cada página es distinta: textiles, dolores, calculadora, máquinas, FAQ y bloque `extra` propios del sector. Nada de cambiar solo el nombre.

## Esquema de un sector

| clave | qué es |
|---|---|
| slug | URL `/sectores/<slug>/`, ascii |
| group | id de `GROUPS` en `nichos.py` |
| order | orden en el hub dentro del grupo (menor primero) |
| name / short | nombre en el hub y en el pie (short ≤ 22 caracteres) |
| aka | palabras para el buscador del hub (sin tildes también) |
| h1 | igual que la búsqueda del anuncio (`research.md`) |
| title | ≤ 60 caracteres, con «| LamaLux» |
| desc | ≤ 155 caracteres |
| answer | 1 o 2 frases: la respuesta directa (GEO). Empieza por la respuesta |
| for | «un hotel», «una peluquería o barbería»: entra en los mensajes |
| biz | botón del quiz: «Lavandería autoservicio», «Hostel o apartahotel», «Residencia de estudiantes», «Hotel o restaurante», «Tintorería» u «Otro negocio» |
| cta | texto del botón principal, ≤ 32 caracteres |
| photo / photo_alt | True si hay foto `site/assets/img/sectores/<slug>-{480,960}.webp` |
| wash | 3 o 4 textiles cortos (etiqueta del hero y hub) |
| pain | (título h2, entradilla) del bloque de textiles |
| textiles | 3 o 4 tuplas (textil, problema, qué hace la máquina LamaLux: hecho de facts.md) |
| calc | ver abajo |
| machines_title / machines_lead / machines | 2 o 3 (modelo, por qué para este sector) |
| features_title / features | 3 o 4 (título corto, texto) |
| extra | opcional: {title, text, items, sources:[(nombre, url)]} bloque oscuro lateral |
| faq_who / faq | «hoteles»; 5 o 6 (pregunta, respuesta) |
| final | titular del bloque final |
| guides | slugs de `work/content/guides/*.json` |
| related | slugs de otros sectores |
| ads | {group, exact:[...], phrase:[...], neg:[...], headlines:[10 × ≤30], descriptions:[4 × ≤90]} |

### calc

```
"calc": {
  "title": "¿Cuántos kilos lava tu hotel al día?",
  "lead": "...",
  "inputs": [{"id": "hab", "label": "Habitaciones", "min": 5, "max": 300, "step": 1, "val": 40, "unit": "opcional", "src": True si el valor por defecto tiene fuente}],
  "expr": "hab*ocu/100*kg",          # solo ids, números y + - * / ( )
  "how": "explicación de la fórmula y del valor por defecto",
  "sources": [("Nombre de la fuente", "https://...")],
  "washers": ["LX22-W", ...], "dryers": ["LX27-DS", ...] o [] si son columnas WD, "hours": 8,
}
```

El dimensionado (ciclos por día, llenado, kg de secadora por kg de lavadora) es común: `SIZING` en `nichos.py`.
