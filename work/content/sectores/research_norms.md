# Normas de consumo de lavandería por nicho (fuentes públicas)

Investigación: 14.11.2026. Objetivo: alimentar las calculadoras de dimensionado de las páginas de sector de LamaLux.

Reglas usadas en este documento:
- Cada cifra lleva URL pública. Si no hay fuente verificable, la cifra va a "Gaps" y en la web se marca como "estimación orientativa".
- "Verificado" = abrí la página o el PDF y leí la cita. "Solo snippet" = la cifra aparece en el resultado del buscador pero la página devolvió 403/404 al abrirla; no usar en la web sin revisar a mano.
- Conversión: 1 lb = 0,4536 kg; 1 ft3 = 28,32 L. Los valores en kg convertidos desde libras están redondeados a 0,1 kg (o a gramos).
- "Cálculo propio" = división hecha por mí sobre datos de la fuente (p. ej. kg/año / plazas / 365). Se indica siempre.
- Cuando dos fuentes discrepan, se listan ambas.

---

## 1. Hoteles

| Cifra | Unidad | Valor | Fuente (URL) | Cita (exacta, <25 palabras) | Notas / confianza |
|---|---|---|---|---|---|
| Hotel económico | lb (kg) por habitación y día | 8 lb = 3,6 kg | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf (Milnor, "Sizing and Planning a Laundry", sección 5) | "Type Hotel/Motel Usage lbs./room/day ... Budget (Motel 6) 8" | Fabricante (EE. UU.). La fórmula multiplica por % ocupación, así que equivale a kg por habitación ocupada y día. El ejemplo del mismo documento es "No food and beverage". Confianza alta (fabricante, regla orientativa declarada). |
| Hotel estándar (3-4*) | lb (kg) por habitación y día | 10 lb = 4,5 kg | misma URL Milnor | "Standard (Holiday Inn) 10" | Igual que arriba. |
| Hotel lujo (5*) | lb (kg) por habitación y día | 12 lb = 5,4 kg | misma URL Milnor | "Luxury (Four Seasons, Hyatt) 12" | Igual que arriba. |
| Resort de playa | lb (kg) por habitación y día | 22 lb = 10,0 kg | misma URL Milnor | "Some resort (beach) hotels have been known to use 22 lbs./room per day, have occupancy rates of 95% +" | Caso extremo, no norma. |
| Supuestos Milnor para hoteles | ocupación / horas | 80 % ocupación; 40 h/semana | misma URL Milnor | "Occupancy: Typically chosen 80%" / "Typically chosen as 40 hours/wk." | Útil como valores por defecto de la calculadora. |
| Rango real observado (PPOR) | lb (kg) por habitación ocupada | 8 a 55 lb = 3,6 a 25 kg | https://news.westernstatedesign.com/hotel-laundry-scheduling/ (Western State Design, 13.03.2017) | "We currently see PPOR range from 8-55 lbs. per room." | Distribuidor EE. UU. Mismo artículo: ejemplo de 13 PPOR (5,9 kg) y un día pico de 83 PPOR en un resort 5 diamantes. Confianza media. Sirve para advertir de la dispersión. |
| Hotel urbano / resort / resort playa o spa | kg por noche de habitación ocupada | 8,2 / 10 / 12,7 kg | https://www.scribd.com/document/613981980/11-Laundry-Facilities ("On-Site Laundry Facility Design Standards", atribuido a Marriott) | Solo snippet: "8.2 kg (18 lb.) per occupied room night" urban business hotel | NO verificado (Scribd no muestra el texto completo). Incluye ropa de habitación, F&B, uniformes y lavandería de clientes según el snippet. No publicar sin revisar. |
| Caso real (UK, 4-5* con golf y spa) | lavadoras / cargas / ciclo | 80 habitaciones; 3 lavadoras de 25 kg; 15-16 cargas de toallas por lavadora y día; ciclo 45 min; 3 secadoras de 37 kg | https://www.girbau.com/en-gb/?p=2245 (Girbau, Stoke by Nayland Hotel, Golf & Spa) | "Each washer processes between 15 and 16 loads of towels per day" | Fabricante. No da kg/día; incluye golf y spa, no dividir por habitación. Útil para tiempos de ciclo y relación lavadora/secadora (ver sección de dimensionado). |

Decisión sugerida para la calculadora: usar Milnor 3,6 / 4,5 / 5,4 kg por habitación ocupada y día (2-3*, 3-4*, 5*) como valor por defecto, con aviso del rango real 3,6 a 25 kg (Western State Design). No hay fuente pública española con kg por habitación (ITH y Hosteltur no publican esa cifra; ver Gaps).

---

## 2. Hostels / albergues y apartamentos turísticos

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Frecuencia de lavado de ropa de cama en albergues juveniles públicos (Madrid) | regla | por salida de usuario o al menos semanal | https://contratos-publicos.comunidad.madrid/medias/01ppt002-2027pdf/download (PPT "Explotación y gestión de cuatro albergues y un refugio juvenil", Comunidad de Madrid; ficha: https://contratos-publicos.comunidad.madrid/node/298013) | "Lavado de ropa de cama tras la salida de usuarios o, al menos, semanalmente." | Pliego público 2026. No da kg. El mismo PPT incluye "utilización gratuita de ropa de cama para cada usuario" (sin toallas). |
| Peso de un cambio de cama individual (2 sábanas + 1 funda) | kg por cambio | aprox. 0,9 a 1,3 kg | Cálculo propio con pesos Milnor (sábana individual 0,91 a 1,34 lb; funda 0,23 a 0,26 lb): https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "SHEETS, SINGLE 63" X 100" 50% POLYESTER/50% COTTON 0.91" | Derivado, marcar como estimación basada en pesos de fabricante. |
| Apartamento turístico, ropa por estancia | lb por estancia | 80 lb en un fin de semana | https://www.2ulaundry.com/save-money-on-airbnb-laundry/ | "A guest uses 80 pounds of laundry in a weekend stay." | Proveedor de lavandería, sin metodología, cifra poco creíble (36 kg). Confianza baja. No usar. |
| Apartamento turístico, por cambio | lb por dormitorio / kg por cambio | 15-25 lb por dormitorio; 7-10 kg por cambio | (solo snippet) blogs de proveedores de lavandería Airbnb | n/d | No verificado, fuentes comerciales. No usar. Ver Gaps. |

---

## 3. Residencias de mayores

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Ropa plana, media ponderada de 24 residencias públicas de mayores de Madrid | kg ropa plana por plaza y día | 1,60 kg (3.439.736 kg/año / 5.896 plazas / 365) | Kilos: https://contratos-publicos.comunidad.madrid/medias/7pcaplavanderia25-6-25pdf/download (PCAP A/SER-007713/2025, Anexo V). Plazas: https://contratos-publicos.comunidad.madrid/medias/3ppt20-05-2025pdf/download (PPT, Anexo I). Ficha: https://contratos-publicos.comunidad.madrid/node/290136 | "el volumen de ropa plana a procesar anualmente para todos los centros es de 3.853.004 kilos" | Cálculo propio. AMAS (Comunidad de Madrid), licitación 2025. Solo ropa plana (sábanas, colchas, fundas, protectores, empapadores, toallas, manteles, servilletas, baberos); excluye ropa personal. Usé "capacidad total resid." de cada centro; excluí los centros de discapacidad (lote 3 y CPDI Reina Sofía). Confianza alta como dato real español. |
| Ídem, solo residencias de plazas dependientes | kg ropa plana por plaza y día | 1,95 kg (13 centros); mediana 1,74 | mismas URLs | Ejemplo fila: "R.M. FRANCISCO DE VITORIA 1 429.272" (kg/año) con "526 (DEP)" plazas | Cálculo propio. |
| Ídem, solo plazas no dependientes | kg ropa plana por plaza y día | 1,11 kg (7 centros); mediana 1,02 | mismas URLs | Ejemplo fila: "R.M. VALLECAS 1 64.523" con "173 (NO DEP)" | Cálculo propio. |
| Dispersión entre centros | kg por plaza y día | mediana 1,38; cuartiles 1,01 a 1,92; extremos 0,23 a 4,80 | mismas URLs | n/a | Cálculo propio. Los extremos bajos (San Fernando 0,23, Parla 0,31) parecen centros con lavado propio parcial; no usarlos como referencia. |
| Residencia, con pañal reutilizable | lb (kg) por cama y día | 8 lb = 3,6 kg | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "8 lbs./bed/day if reusable adult diapers" | Fabricante EE. UU. Incluye todo (plana y personal). Ocupación típica 95 %. |
| Residencia, con pañal desechable | lb (kg) por cama y día | 6 lb = 2,7 kg | misma URL Milnor | "6 lbs./bed/day if disposable adult diapers" | Ídem. |
| Residencia (planificación pública EE. UU.) | lb (kg) por cama y día | 8 lb = 3,6 kg | https://www.wbdg.org/FFC/VA/VASPACE/spChapter408.pdf (U.S. Dept. of Veterans Affairs, PG-18-9 Space Planning Criteria, cap. 408, 01.03.2022) | "Assume the following soiled linen quantities per bed per day (PB/PD): ... Nursing Homes: 8 pounds" | Organismo público EE. UU. Ropa sucia. Confianza alta. |
| Residencia (guía de diseño VA 2006) | lb (kg) por residente y día | 10-13 lb = 4,5 a 5,9 kg | https://vacriteria.tpub.com/nursinghome/nursinghome0192.htm (VA Nursing Home Design Guide 2006, espejo tpub) | "Nursing Home residents produce about 10-13 lbs. of laundry per person per day." | Más alto que las otras fuentes; atribuido a "national laundry associations". Confianza media. |
| Estándar UK citado por Miele | kg por residente | 0,6-0,75 kg (periodo no indicado) | https://www.careengland.org.uk/360-approach-to-laundry/ (Nicky Whittaker, Miele Professional, 06.01.2025) | "the industry standard for calculating laundry needs is based on 0.6 - 0.75 kg per resident for nursing homes." | No dice si es por día o por ciclo; incoherente con el resto. Confianza baja. No usar sin aclarar. |
| Residencias infantiles públicas (Madrid), todo tipo de ropa | kg por plaza y día | 1,4 a 3,3 kg (6 centros); p. ej. Alcalá 336 kg/semana con 18 plazas = 2,67 | https://contratos-publicos.comunidad.madrid/sites/default/files/PCON/2024-06/3_ppt_8_residencias_10.05.24.pdf (A/SER-013321/2024, Anexo IV) | "KILOS DE ROPA SEMANALES PARA LAVAR Y PLANCHAR 336" | Cálculo propio. Menores tutelados, no mayores; útil como referencia de "residencia con todo incluido". También da carga media por lavado: 336 kg / 42 lavadoras = 8 kg. |

Decisión sugerida: para España usar 1,6 kg/plaza/día de ropa plana (AMAS) y sumar ropa personal como estimación; mostrar como contraste Milnor/VA 2,7 a 3,6 kg/cama/día (todo incluido).

---

## 4. Residencias de estudiantes

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Máquinas por estudiante | pares lavadora+secadora | 1 par por 25-40 estudiantes | https://mla-online.com/resources-blog/the-laundry-room-guide (Multi-housing Laundry Association) | "Students: 1 pair W/D per 25-40 students" | Asociación sectorial EE. UU. Confianza media-alta. |
| Secadoras por lavadora (autoservicio) | ratio | 1 secadora por lavadora | misma URL MLA | "There should always be one energy efficient, single load dryer for each washer." | Para máquinas de carga simple de autoservicio. |
| Cargas por estudiante | cargas por semana | 3-4 | https://caldwellandgregory.com/?p=5317 (Caldwell & Gregory, operador de lavanderías universitarias) | "Students often do three to four loads of laundry every week" | Operador comercial, sin metodología. Confianza media. |
| Ratios reales en campus | residentes por máquina | 14 a 32 (Princeton 2025) | https://www.dailyprincetonian.com/article/2025/11/prince-news-not-enough-laundry-machines-residential-colleges | Solo snippet | No verificado. Solo como contexto. |

No hay fuente con kg por estudiante y semana (ver Gaps). Si se necesita: cargas/semana x kg por carga de la máquina = estimación.

---

## 5. Hospitales, clínicas, fisioterapia

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Hospital general | lb (kg) por cama y día | 18 lb = 8,2 kg | https://www.wbdg.org/FFC/VA/VASPACE/spChapter408.pdf (VA PG-18-9, cap. 408, 01.03.2022) | "General Hospitals: 18 pounds" | Organismo público EE. UU. Confianza alta. |
| Hospital universitario | lb (kg) por cama y día | 20 lb = 9,1 kg | misma URL VA | "Teaching Hospitals: 20 pounds" | Ídem. |
| Hospital psiquiátrico | lb (kg) por cama y día | 12 lb = 5,4 kg | misma URL VA | "Psychiatric Hospitals: 12 pounds" | Ídem. |
| Hospital (fabricante) | lb (kg) por paciente y día | 18 lb general; 12 psiquiátrico; +2 universitario; +2 con consultas externas grandes | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "18 lbs./patient/day for general hospitals" | Coincide con VA. Ocupación típica 80 %. |
| Hospital de media estancia en España (Virgen de la Torre, Madrid) | kg por cama y día | 3,6 kg (120.000 kg/año / 91 camas / 365) | Kilos: https://contratos-publicos.comunidad.madrid/sites/default/files/PCON/2024-07/pliego_de_prescripciones_tecnicas_particulares_4.pdf . Camas: https://www.comunidad.madrid/hospital/infantaleonor/noticia/68586 (20.03.2024) | "La cantidad estimada de ropa procesada objeto del presente expediente, será de 120.000 Kg/año." / "dispone de un total de 91 camas" | Cálculo propio. Incluye uniformes del personal. Sin urgencias, media estancia: por eso muy por debajo de 8,2 kg. Confianza alta como dato real. |
| Benchmark de gestión EE. UU. | lb por día-paciente | <15 lb (6,8 kg) por día-paciente; <12 lb (5,4 kg) por día-paciente ajustado | https://www.beckershospitalreview.com/finance/washing-out-unnecessary-linen-costs/ | Solo snippet | No verificado (403). |
| Fisioterapia: toallas/sábanas por sesión | n/a | sin fuente | n/a | n/a | Ver Gaps. |

---

## 6. Gimnasios y clubes deportivos

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Toallas por visita | toallas por visita diaria de socio | 1,8 a 2,2 | https://towelwholesaler.com/guides/gym-towel-buying-guide/ (Towelwholesaler.com, Cathgro Industries) | "Plan on 1.8 to 2.2 towels per daily member visit." | Proveedor de toallas (interés comercial). Confianza media-baja. 1,8 gimnasio estándar, 2,2 con mucho uso de duchas. |
| Peso toalla de mano gimnasio 16x28" (41x71 cm) | lb (g) en seco | 0,35 lb = 159 g | misma URL | "A typical 16×28 hand towel weighs 0.35 pounds dry." | Ídem. |
| Ciclos de lavado | ciclos por día | 2 (mucho tráfico), 1 (estudio pequeño) | misma URL | "Plan two full laundry cycles per day for high-traffic sites and one cycle for smaller studios." | Ídem. |
| Pesos de textiles de piscina / club (fabricante) | lb (g) por pieza | toalla de playa 3,00 lb (1.361 g); toalla grande 2,00 (907 g); toalla de baño 0,75 (340 g); toalla de mano 0,30 (136 g); albornoz 3,00 (1.361 g) | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf (formulario "POOL - BEACH - HEALTH CLUB") | "BATH TOWELS 0.75" | Fabricante. Confianza alta como peso orientativo. |
| Equipación de fútbol por jugador | g | sin fuente fiable (solo una camiseta Puma de 72 g) | https://www.footyheadlines.com/2021/10/closer-look-puma-ultraweave-kit-technology.html | Solo snippet | Ver Gaps. |
| Lavadora recomendada para clubes deportivos (Electrolux) | ciclos/día, kg | 1-4 ciclos/día, 9 kg | https://www.electroluxprofessional.com/es/wp-content/uploads/2026/08/EPR_myPRO_range_Brochure_03072026_ES_Low-res.pdf | "Para empresas con necesidades de colada fijas diarias" ... "1-4" | Fabricante; lista "clubs deportivos" entre usos recomendados. |

---

## 7. Peluquerías y barberías

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Toalla de peluquería (no rizo) 15x27" (38x69 cm) | lb (g) | 0,16 lb = 73 g | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "NONTERRY - BARBER/BEAUTY 15" X 27" 100% COTTON 0.16" | Fabricante. Toalla de algodón plana; una toalla de rizo de mano pesa más (ver Pesos textiles). |
| Capa / "hair cloth" | lb (g) | 0,35 a 0,38 lb = 159 a 172 g | misma URL Milnor | "HAIR CLOTHS 100% COTTON 0.35" | Fabricante. |
| Toallas por cliente | toallas | 2-3 (proveedor de lavandería) | (solo snippet) blog de proveedor | n/d | No verificado. Ver Gaps. |
| Lavadora recomendada (Electrolux myPRO) | ciclos/día, kg | 1-4 ciclos/día, 9 kg | https://www.electroluxprofessional.com/es/wp-content/uploads/2026/08/EPR_myPRO_range_Brochure_03072026_ES_Low-res.pdf | "Peluquerías y salones de belleza, pequeños hoteles, hostelería" | Fabricante. El folleto Hair&Beauty calcula su vida útil con "3 ciclos completos/día, 250 días/año": https://electroluxprofessional.com/es/wp-content/uploads/2025/02/EPR-leaflet-mypro-HAIRBEAUTY-HEAT-PUMP-2021_ES_LR.pdf |

---

## 8. Estética y spa

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Albornoz (hotel/spa) | lb (g) | 3,00 lb = 1.361 g | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "BATH ROBE 3.00" | Fabricante (formulario hotel). Mismo documento, bata de paciente "BATHROBE 65% POLYESTER/35% COTTON 0.79" (358 g): muy distinta, usar la de rizo para spa. |
| Toalla masaje / mano 15x25" | lb (g) | 0,19 lb = 86 g | misma URL Milnor | "MASSAGE/HAND 15" X 25" 100% COTTON 0.19" | Fabricante. |
| Gramaje recomendado albornoz spa con lavado diario | g/m2 | 400-450 | (solo snippet) thetowelshop.co.uk / absolutehometextiles.co.uk | n/d | Proveedores. No verificado. |
| Toallas, albornoces o sábanas por tratamiento | n/a | sin fuente | n/a | n/a | Ver Gaps. |

---

## 9. Restaurantes y catering

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Servilleta 18x18" (46x46 cm) | lb (g) | 0,06 lb (27 g) cordoncillo; 0,09 lb (41 g) "momie" | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "NAPKINS, MOMIE 18" X 18" 100% COTTON 0.09" | Fabricante. |
| Servilleta 20x20" / 22x22" (51 / 56 cm) | lb (g) | 0,11-0,12 lb = 50 a 54 g | misma URL | "NAPKINS, DAMASK 20" X 20" 100% COTTON 0.11" | Fabricante. |
| Mantel cuadrado 54x54" (137 cm) | lb (g) | 0,73-0,75 lb = 331 a 340 g | misma URL | "TABLECLOTHES, MOMIE ... 54" X 54" 100% COTTON 0.75" | Fabricante. |
| Mantel 72x72" (183 cm) | lb (g) | 1,09-1,28 lb = 494 a 581 g | misma URL | "72" X 72" 100% COTTON 1.28" | Fabricante. |
| Mantel 90x90" (229 cm) | lb (g) | 2,05 lb = 930 g | misma URL | "90" X 90" 100% COTTON 2.05" | Fabricante. |
| Mantel banquete 54" x 8' (137x244 cm) | lb (g) | 1,36 lb = 617 g | misma URL | "8' 100% COTTON 1.36" | Fabricante. |
| Paños de cocina / vaso / delantal | lb (g) | paño cocina 0,19 lb (86 g); paño vasos 0,11 (50 g); delantal cintura 0,32-0,33 (145 a 150 g); delantal peto 0,32-0,40 (145 a 181 g); chaqueta cocinero manga larga 0,94 (426 g); pantalón cocinero 1,01 (458 g) | misma URL | "DISH TOWELS 36" X 24" 100% COTTON 0.19" | Fabricante. |
| Regla de dotación en comedores públicos de residencias | piezas | manteles = camas/3 por 3 comidas; servilletas = camas no dependientes x 4 comidas; baberos = camas dependientes x 4 | https://contratos-publicos.comunidad.madrid/medias/3ppt20-05-2025pdf/download | "Número de camas de usuarios no dependientes por 4 = nº servilletas para estas cuatro comidas." | Pliego AMAS 2025. Regla de piezas, no kg. Útil para catering social. |
| kg de mantelería por cubierto | kg/cubierto | sin fuente | n/a | n/a | Ver Gaps. Se puede derivar: 1 servilleta (41-54 g) por cubierto + mantel / comensales por mesa. |

---

## 10. Autolavado, detailing (microfibra)

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Suavizante | regla | no usar | https://hospecobrands.com/Files/Files/HBG_PDFS/Microfiber_Care.pdf (Hospeco, fabricante de microfibra) | "Do not use fabric softener - it will neutralize the natural dirt-magnetizing positive charge of microfiber." | Fabricante. Confianza alta. Coincide con Adam's Polishes ("NO FABRIC SOFTENER"): https://adamspolishes.com/pages/how-to-wash-microfiber-towels |
| Lejía | regla | no usar | misma URL Hospeco | "Do not use bleach to remove stains or for any other reason." | Fabricante. |
| Lavar separada del algodón | regla | solo con otra microfibra | misma URL Hospeco | "Wash microfiber only with other microfiber as cotton releases lint that is trapped within the microfibers." | Fabricante. |
| Llenado de la lavadora | % de capacidad | 85-90 % (Hospeco); 80 % (CleanLink); 65 % (Milnor, "micro denier") | Hospeco (arriba); https://www.cleanlink.com/hs/article/Tips-To-Laundering-Microfiber--18209 ; https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "Keep wash/dry load capacities at 85-90% capacity." / "Washers should also be filled only to 80 percent capacity" / "High bulk goods, like the new micro denier fabric ... under loaded to 65% of its capacity." | Discrepan. Milnor habla de tejido microdenier de quirófano (muy voluminoso); para paños de coche usar 80-90 %. |
| Temperatura de lavado | °C | fase de lavado 60 °C (Hospeco); "warm, not hot" (Adam's); máx. 180 °F = 82 °C (CleanLink) | Hospeco / Adam's / CleanLink (arriba) | Hospeco: "Break/Suds 10 140˚F / 60˚C" | Fabricantes y prensa del sector. Recomendación práctica: 40-60 °C. |
| Secado | °C | máx. 60 °C; preferible al aire | Hospeco (arriba) | "set the temperature to a maximum of 140°F and remove immediately following the dry cycle. Preferred option: Air dry." | Fabricante. Adam's: "use a low heat setting". |
| Tiempos Milnor para microdenier | cargas/h, min secado | 1,0 carga/h (lavadora abierta); secado completo 15 min (gas) | Milnor (arriba), tabla "WASHER AND DRYER SIZING PARAMETERS" | "MICRO DENIER FABRIC 65% 1 0.8 35 31 15" | Fabricante. |
| Peso de un paño 40x40 cm | g | 300 g/m2: 48 g; 350 g/m2: 56 g; 400 g/m2: 64 g | Cálculo propio: superficie (0,16 m2) x gramaje. Método validado en Hosteltur (100x150 cm a 400 g/m2 = aprox. 600 g): https://www.hosteltur.com/comunidad/006577_tres-cosas-que-hemos-aprendido-despues-de-60-anos-trabajando-con-textiles-para-hosteleria.html | "Una sábana de baño de 100 × 150 cm y 400 g/m² representa aproximadamente 600 gramos de tejido." | Derivado. Marcar "estimación por gramaje". |
| Paño taller 18x18" (46x46 cm, algodón) | lb (g) | 0,06 lb = 27 g | Milnor (arriba) | "SHOP TOWELS 18" X 18" 100% COTTON 0.06" | Fabricante. Algodón, no microfibra. |
| Paños por coche | unidades | sin fuente fiable (retailers: 2-4 para repaso rápido; 8-12 detailing completo) | (solo snippet) detailedimage.com, jimbosdetailing.com | n/d | No verificado (403). Ver Gaps. |

---

## 11. Guarderías / escuelas infantiles

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| kg por niño y día | n/a | sin fuente | n/a | n/a | Ver Gaps. |
| Lavadora recomendada (Electrolux myPRO) | ciclos/día, kg | 1-4 ciclos/día, 9 kg | https://www.electroluxprofessional.com/es/wp-content/uploads/2026/08/EPR_myPRO_range_Brochure_03072026_ES_Low-res.pdf | lista "guarderías" entre usos de myPRO Edge con "1-4" ciclos diarios | Fabricante. |
| Babero (lino de servicio) | lb (g) | 0,32 a 0,40 lb = 145 a 181 g | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "BIB 100% COTTON 0.4" | Ojo: "BIB" en Milnor es delantal de peto de adulto, no babero infantil. No usar para bebés. |
| Manta de bebé 30x40" | lb (g) | 0,26 lb = 118 g | misma URL | "BLANKET, BABY 30" X 40" 100% COTTON 0.26" | Fabricante (healthcare). |

---

## 12. Clínicas veterinarias y peluquerías caninas

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Toallas por animal | n/a | sin fuente | n/a | n/a | Ver Gaps. |
| Lavadora recomendada (Electrolux myPRO) | ciclos/día, kg | 1-4 ciclos/día, 9 kg | https://www.electroluxprofessional.com/es/wp-content/uploads/2026/08/EPR_myPRO_range_Brochure_03072026_ES_Low-res.pdf | "Ideal para los entornos donde cada momento cuenta, como clínicas y centros veterinarios." | Fabricante. |

---

## 13. Campings

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Lavaderos por parcela (Andalucía) | unidades | 1 por 25 parcelas (5* y 4*); 1 por 36 parcelas (3*, 2*, 1*) | https://www.juntadeandalucia.es/export/drupaljda/decreto%20consolidado%2026-2018%20campamentos.pdf (Decreto 26/2018, Anexo I, 2.6 Lavandería) | "a) Número de lavaderos 1 cada 25 parcelas 1 cada 25 parcelas 1 cada 36 parcelas" | Norma autonómica. Verificado el orden de columnas (5* a 1*). |
| Lavadoras / secadoras obligatorias (Andalucía) | sí/no | lavadoras en 5*, 4*, 3*; secadoras en 5* y 4*; zona de planchado en 5* | misma URL | "c) Lavadoras SÍ SÍ SÍ - -" / "d) Secadoras SÍ SÍ - - -" | No fija número de lavadoras. |
| Lavaderos por unidad de acampada (Cataluña) | unidades | 1 por 20 / 30 / 45 / 45 unidades según categoría | https://www.iberley.es/legislacion/anexo-3-decreto-turismo-cataluna (Decreto 75/2020, Anexo 3) | Solo snippet: "1 cada 20 unidades | 1 cada 30 unidades | 1 cada 45 unidades" | No verificado (403). Un snippet dice que cada lavadora puede sustituir a cuatro lavaderos; NO verificado. |
| Lavadora recomendada (Electrolux myPRO Go) | ciclos/día, kg | 1-4 ciclos/día; 9 kg lavadora / 8 kg secadora | https://www.electroluxprofessional.com/es/wp-content/uploads/2026/08/EPR_myPRO_range_Brochure_03072026_ES_Low-res.pdf | "Pequeños hoteles, servicios de lavandería externos, campings, puertos deportivos" | Fabricante (autoservicio). |
| Uso autoservicio por parcela (kg) | n/a | sin fuente | n/a | n/a | Ver Gaps. |

---

## 14. Hípicas (mantas y sudaderos)

| Cifra | Unidad | Valor | Fuente (URL) | Cita | Notas / confianza |
|---|---|---|---|---|---|
| Capacidad mínima de máquina para mantas gruesas | kg | al menos 12 kg | https://waldhausen.com/it/blog/care-and-cleaning-washing-horse-rugs-yourself (Waldhausen, fabricante ecuestre) | "a washing machine with a suitable capacity (at least 12kg)" | Fabricante. |
| Temperatura | °C | 30-40 °C, ciclo suave (o según etiqueta) | misma URL | "you can wash horse blankets at 30 to 40°C on a gentle cycle." | Fabricante. |
| Suavizante | regla | no usar | misma URL | "Avoid using fabric softener, as it can have an unpleasant smell for horses" | Fabricante. |
| Secado | regla | no secadora de aire caliente; secar al aire | misma URL | "Never use a hot air dryer, as it can damage the rug or affect its functionality." | Fabricante. Importante: en hípicas la secadora no es para mantas impermeables. |
| Máquinas específicas para mantas | kg, rpm | 10-60 kg, máx. 500 rpm (serie WS) | https://stahl-waeschereimaschinen.de/en/useful-information/washing-machine-for-horse-blankets-the-perfect-equipment-for-equestrian-sports/ (STAHL) | "ranging from 10 to 60 kg" | Fabricante. Centrifugado bajo para no dañar membranas. |
| Peso de una manta / sudadero | kg | sin fuente | n/a | n/a | Los fabricantes dan gramos de relleno (p. ej. 300 g), no peso total. Ver Gaps. |

---

## Sizing rules (dimensionado de equipos)

### A. Fórmula de producción (fabricante)

| Regla | Valor | Fuente (URL) | Cita | Notas |
|---|---|---|---|---|
| Fórmula hotel | kg/h = kg por habitación y día x habitaciones x 7 x % ocupación / horas de trabajo por semana | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "Lbs. / room / day x No. rooms x 7 days x % occupancy = Lbs. / hr." (dividido por "operating hours / week") | Misma estructura para residencias (por cama) y hospitales (por paciente). |
| Capacidad de lavadora necesaria | capacidad = producción de diseño / cargas por hora / factor de carga / eficiencia | misma URL Milnor | "g = c/(d or e)/ f / b" | c = kg/h de diseño, d/e = cargas/h, f = factor de carga, b = eficiencia. |
| Horas de trabajo por defecto | 40 h/semana (Milnor); 5 días x 8 h, equipo 7 h/día = 1.820 h/año (VA) | Milnor (arriba); https://www.wbdg.org/FFC/VA/VASPACE/spChapter408.pdf | "Laundries operate 5 days per week for 8 hours per day." | VA descuenta 1 h/día de tiempo no productivo del equipo. |
| Ciclos diarios en lavadoras pequeñas profesionales | 1-4 ciclos/día (myPRO, 9 kg) | https://www.electroluxprofessional.com/es/wp-content/uploads/2026/08/EPR_myPRO_range_Brochure_03072026_ES_Low-res.pdf | tabla "Ciclos de lavado diarios 1-4" | Fabricante. Para negocios pequeños (peluquería, guardería, veterinario). |

### B. Tiempos de ciclo

| Regla | Valor | Fuente (URL) | Cita | Notas |
|---|---|---|---|---|
| Lavadora industrial, programa ECO 60 °C | 60 min a carga completa (27 kg) | https://www.hospitalityhub.com.au/electrolux-professional-commercial-washer-extractor-wh6-27/p/286499 (ficha Electrolux WH6-27 en distribuidor) | ECO 60°C: 60 minutos a 27 kg; 57 min a media carga | Ficha técnica del modelo. |
| Lavadora profesional pequeña, algodón 60 °C | 82 min con agua fría a 15 °C; 17 min menos con toma de agua caliente | https://www.electroluxprofessional.com/es/wp-content/uploads/2026/08/EPR_myPRO_range_Brochure_03072026_ES_Low-res.pdf | "El programa de algodón a 60 °C solo tarda 82 minutos con un suministro de agua fría a 15 °C" | Fabricante, 9 kg. |
| Caso real hotel | ciclos de 45 min; 15-16 cargas/día por lavadora | https://www.girbau.com/en-gb/?p=2245 | "45-minute cycles" | Fabricante (caso cliente). |
| Cargas por hora en lavadora-centrifugadora (incluye carga/descarga) | sábanas y toallas de hotel 1,5; sábanas y toallas sanitarias 1,3; mantelería blanca 1,1; microdenier 1,0; delantales y bayetas 0,75; paños de taller 0,67 | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "HOTEL TOWELS 100% 1.5 1.2 18 16 21" | Tabla "WASHER AND DRYER SIZING PARAMETERS" (columna open pocket). 1,5 cargas/h = 40 min por carga. |
| Secado completo (gas) | toallas hotel 21 min; toallas sanitarias 18; microdenier 15; bayetas 15; paños taller 12; pañal adulto 24; sábanas solo acondicionado 3 min | misma URL Milnor | "* Steam dryers require 1/3 more time on average" | Secadoras de vapor +1/3. |
| Secadora industrial, ficha | 21 min (gas); 24 a 43 min (eléctrica según potencia), al 1:22, algodón con 50 % de humedad inicial | https://tools.electroluxprofessional.com/Mirror/Doc/ELS/PDS/PDS_TD6-17S_438908652_EN.pdf | "At rated capacity 1:22, 100% cotton load at 50% initial moisture dried to 0%." | Fabricante. |
| Caso real secado | 34 kg en 25 min | https://www.girbau.com/en-gb/?p=2245 | carga completa de "34 kg" seca en "just 25 minutes" | Fabricante (caso cliente). |
| Efecto del centrifugado en el secado | 30 min (2 ciclos/h) tras lavadora de alto centrifugado; 45 min (1,5 ciclos/h) tras lavadora de anclaje rígido | https://cleanindiajournal.com/calculating-loads/amp (01.05.2012) | "Dryers will take roughly 30 min (2 cycles/h) to process the linen" | Texto sin autor identificado en ese apartado. Confianza media. |
| Ídem (Miele) | 15-20 min frente a 30-50 min con mala extracción | https://lodgingmagazine.com/easing-the-load-insights-from-miele-into-modern-washer-technology/ (Paulo Rocha, Miele, 25.10.2024) | "So, your drying times are 15-20 minutes tops versus 30, 40, or 50 minutes" | Fabricante. |

### C. Llenado recomendado (factor de carga)

| Regla | Valor | Fuente (URL) | Cita | Notas |
|---|---|---|---|---|
| Lavadoras Electrolux: capacidad nominal | 1:9 (9 L de tambor por kg) | https://www.hospitalityhub.com.au/electrolux-professional-commercial-washer-extractor-wh6-27/p/286499 | "Rated capacity, filling factor 1:9 (kg)" (27 kg, tambor 240 L) | Fabricante. |
| Regla general lavadora | 1:10 | https://cleanindiajournal.com/calculating-loads/amp | "Normally Washer Extractor capacity is calculated by drum volume /10." (Halilur Rahman, Electrolux Professional) | Confianza media-alta. |
| Factor de carga aceptado (fabricante EE. UU.) | 5,5 a 6,5 lb por ft3 = 1:9,6 a 1:11,4 L/kg | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "A generally accepted load factor (lbs of Linen/ft3 of Cylinder Volume) is between 5.50 to 6.50 lbs." | Conversión propia a L/kg. |
| Carga reducida por tipo de prenda | microdenier 65 %; camisas 70 %; pañales 85 %; alfombras 133 %; sábanas/toallas 100 % | misma URL Milnor | "Dense goods, like walk-on-mats permit the overloading of the machine by 30%." | Tabla "LOADING FACTOR CAPACITY". |
| Microfibra | 80 a 90 % | Hospeco / CleanLink (sección 10) | "Keep wash/dry load capacities at 85-90% capacity." | Fabricante / prensa sector. |
| Norma de residencias públicas (Madrid) | cargar la capacidad nominal +/- 10 % | https://www.madrid.org/bvirtual/BVCM007135.pdf (Manual del proceso de lavandería en centros residenciales para personas mayores, Comunidad de Madrid, oct. 2002) | "La ropa que haya en el contenedor deberá pesar 30 kilos, con un margen de error no superior o inferior al 10%" | Fuente pública española. Desaconseja tanto la carga parcial como la sobrecarga. |
| Peso medio real por lavado en residencias (Madrid) | 8 kg por lavado | https://contratos-publicos.comunidad.madrid/sites/default/files/PCON/2024-06/3_ppt_8_residencias_10.05.24.pdf | "NÚMERO DE LAVADORAS SEMANALES 42" / "KILOS DE ROPA SEMANALES PARA LAVAR Y PLANCHAR 336" | Cálculo propio (336/42, 160/20). Indica máquinas de unos 8-10 kg. |

### D. Relación lavadora / secadora

| Regla | Valor | Fuente (URL) | Cita | Notas |
|---|---|---|---|---|
| Secadoras Electrolux: capacidad nominal | 1:18 (18 L por kg) y alternativa 1:22 | https://tools.electroluxprofessional.com/Mirror/Doc/ELS/BRO/EPR-Line6000-DryersBrochure-2023_LR.pdf ; https://tools.electroluxprofessional.com/Mirror/Doc/ELS/PDS/PDS_TD6-17S_438908652_EN.pdf | "*Filling factor 1:18." (TD6-20: tambor 360 L, 20 kg) | Fabricante. Lavadora 1:9 y secadora 1:18: a igual kg nominal, la secadora tiene el doble de volumen de tambor. |
| Regla general | lavadora 1:10, secadora 1:20 (o 1:25) | https://cleanindiajournal.com/calculating-loads/amp | "That is Filling factor = 1:10 and Dryer = 1:20." / "1000lt drum volume will have around 100kg capacity and dryer 50kg capacity." | Electrolux (Rahman) y Wasmaatic (Kumar, 1:20 y 1:25). |
| Caso real | secadoras de 37 kg con lavadoras de 25 kg (1,48x) | https://www.girbau.com/en-gb/?p=2245 | "three INTELI HS-6023 washers (25 kg)" / "three ED660 gas dryers" con "37 kg drum" | Fabricante. Coincide con la regla de 1,4-1,5x. |
| Regla 1,4-1,5x (alto centrifugado) o 2:1 (bajo centrifugado) | capacidad secadora / lavadora | https://www.scribd.com/doc/78672162/030-LaundryPlanning | Solo snippet: "the 1.4 - 1.5 capacity rule applies to washer with high spin speeds (g-force greater than 200 Gs)" | NO verificado (Scribd, autor desconocido). No publicar sin revisar. |
| Autoservicio (lavanderías de edificio) | 1 secadora por lavadora | https://mla-online.com/resources-blog/the-laundry-room-guide | "There should always be one energy efficient, single load dryer for each washer." | Asociación sectorial. Máquinas de carga simple. |
| Margen de secadoras | calculado, redondeado hacia arriba, +1 | https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf | "RECOMMENDED No. OF DRYERS p(rounded-up)+1" | Fabricante (para secadoras de lotes). |
| Humedad residual de referencia | 55 % (método americano) a 292 G | misma URL Milnor | "((310 − 200)*100) / 200 = 55% Moisture retention" | Ejemplo de fabricante; a más G, menos tiempo de secado. |

### E. Calculadoras públicas existentes

| Herramienta | URL | Entradas / supuestos | Notas |
|---|---|---|---|
| Caterkwik, "commercial laundry capacity calculator" (máquinas Electrolux Professional, Reino Unido) | https://www.caterkwik.co.uk/shop/shop-by-brand/electrolux_professional_laundry/commercial-laundry-capacity-calculator | Orientada a camas del sector sanitario/residencias; los supuestos (kg/cama) no son visibles en el HTML | Distribuidor, no fabricante. |
| Electrolux Professional, método de capacidad | https://www.electroluxprofessional.com/en-my/?p=24660 | Minutos operativos disponibles menos carga, descarga, limpieza y pausas; duración realista del ciclo | Sin cifras. |
| Prostay, calculadora PAR de lencería | https://www.prostay.com/es/linen-par-calculator/ | Habitaciones ocupadas x juegos por habitación x días de rotación + colchón de seguridad | Inventario (juegos), no kg. |
| Alliance Laundry (UniMac, Speed Queen, Primus) | https://distribution.alliancelaundry.com/industries/hospitality/ | Estimación mediante distribuidor (tamaño, ocupación, uso de lencería) | No hay calculadora pública. Snippet (no verificado): para 100 habitaciones "two high-capacity washers such as the UniMac UWT065". |
| Girbau, Miele, Primus | n/a | n/a | No encontré calculadora pública en esta búsqueda. |

---

## Pesos de textiles (gramos por pieza, en seco)

Fuente principal: Milnor, "Sizing and Planning a Laundry", sección 3 "Typical linen weights" y formularios de la sección 4: https://milnor.com/wp-content/uploads/2016/01/Sizing-and-Planning-a-Laundry_18323.pdf . Ojo: el mismo documento da dos valores para algunas piezas (tabla de pesos típicos frente a formulario de hotel); se listan ambos.

| Pieza | Medida | Peso | Fuente (URL) | Cita / fila | Notas |
|---|---|---|---|---|---|
| Toalla de lavabo / cara (rizo) | 12x12" (30x30 cm) | 0,06-0,07 lb = 27 a 32 g | Milnor | "WASHCLOTHS, FACE 12" X 12" 100% COTTON 0.06" | Formulario hotel: 0,05 lb (23 g). |
| Toalla de mano (rizo) | 15x25" a 16x26" (38x64 a 41x66 cm) | 0,19-0,20 lb = 86 a 91 g | Milnor | "FACE TOWEL 16" X 26" 100% COTTON 0.2" | Formulario hotel: 0,20 lb; formulario club: 0,30 lb (136 g). |
| Toalla de mano gimnasio | 16x28" (41x71 cm), 400-450 g/m2 | 0,35 lb = 159 g | https://towelwholesaler.com/guides/gym-towel-buying-guide/ | "A typical 16×28 hand towel weighs 0.35 pounds dry." | Proveedor. |
| Toalla de baño | 20x40" a 22x44" (51x102 a 56x112 cm) | 0,40-0,54 lb = 181 a 245 g | Milnor | "BATH TOWELS 22" X 44" 100% COTTON 0.54" | Toallas americanas institucionales, ligeras. |
| Toalla de baño (formulario hotel / club) | n/d | 0,60 lb = 272 g (hotel); 0,75 lb = 340 g (club) | Milnor | "BATH TOWEL 0.60" | Valor de planificación del fabricante. |
| Sábana de baño (toallón) | 100x150 cm | 400 g/m2: aprox. 600 g; 600 g/m2: aprox. 900 g | https://www.hosteltur.com/comunidad/006577_tres-cosas-que-hemos-aprendido-despues-de-60-anos-trabajando-con-textiles-para-hosteleria.html (Sabanalia, 01.09.2026) | "Una sábana de baño de 100 × 150 cm y 400 g/m² representa aproximadamente 600 gramos de tejido." | Fuente española. Mismo artículo: gramajes hoteleros habituales "400, 450, 550, 600 g/m²". |
| Alfombrilla de baño | 18x24" a 20x30" | 0,51-0,57 lb = 231 a 259 g | Milnor | "BATH MATS 20" X 30" 100% COTTON 0.54" | Formulario hotel: 1,50 lb (680 g), más pesada. |
| Sábana individual | 63x100" a 66x115" (160x254 a 168x292 cm) | 0,91-1,34 lb = 413 a 608 g | Milnor | "SHEETS, SINGLE 63" X 100" 50% POLYESTER/50% COTTON 0.91" | Poliéster/algodón. Formulario hotel: 1,25 lb (567 g). |
| Sábana doble | 81x100" a 81x108" (206x254 a 206x274 cm) | 1,27-1,44 lb = 576 a 653 g | Milnor | "SHEETS, DOUBLE 81" X 100" 65% POLYESTER/35% COTTON 1.34" | Formulario hotel: 1,75 lb (794 g). |
| Sábana queen / king | n/d | queen 1,70 lb = 771 g; formulario king 2,25 lb = 1.021 g | Milnor | "SHEETS, QUEEN 50% POLYESTER/50% COTTON 1.7" | |
| Funda de almohada | 42x33" a 42x36" (107x84 a 107x91 cm) | 0,22-0,26 lb = 100 a 118 g | Milnor | "PILLOWCASES 42" X 33" 100% COTTON 0.26" | Formulario hotel: 0,30 lb (136 g). |
| Protector / cubrecolchón | individual a king | 2,75 lb (1.247 g) a 4,20 lb (1.905 g); sanitario 39x76" 1,62 lb (735 g) | Milnor | "MATTRESS COVER 2.75" | |
| Colcha | individual | 1,43-1,84 lb = 649 a 835 g (tabla); 3,50 lb (1.588 g) formulario hotel | Milnor | "BEDSPREAD, SINGLE 100% COTTON 1.84" | |
| Manta | individual | 2,22 lb = 1.007 g (tabla); 3,75 lb (1.701 g) formulario hotel | Milnor | "BLANKETS, SINGLE 100% COTTON 2.22" | |
| Albornoz rizo | adulto | 3,00 lb = 1.361 g | Milnor | "BATH ROBE 3.00" | |
| Bata de paciente | adulto | 0,40-0,50 lb = 181 a 227 g | Milnor | "PATIENT 100% COTTON 0.5" | |
| Empapador reutilizable | 24x36" / 34x36" | 0,89 / 1,31 lb = 404 / 594 g | Milnor | "INCONTINENCE PAD 24" X 36" 100% COTTON 0.89" | Clave para residencias. |
| Sábana bajera / entremetida | 54x81" | 0,59 lb = 268 g | Milnor | "SHEETS, DRAW 54" X 81" 65% POLYESTER/35% COTTON 0.59" | |
| Funda nórdica | n/d | sin fuente con peso por pieza | n/a | n/a | Solo gramaje (p. ej. percal 200 hilos aprox. 115 g/m2, proveedores, no verificado). Ver Gaps. |
| Servilleta | 18x18" a 22x22" | 27 a 54 g | Milnor | ver sección 9 | |
| Mantel | 54x54" a 90x90" | 331 a 930 g | Milnor | ver sección 9 | |
| Cortina de ducha | n/d | 1,25 lb = 567 g | Milnor (formulario hotel) | "SHOWER CURTAIN 1.25" | |

Regla para piezas sin peso publicado: peso (g) = ancho (m) x largo (m) x gramaje (g/m2). Método confirmado por Hosteltur (arriba). Marcar siempre como estimación.

---

## Gaps (sin fuente pública verificable: etiquetar como "estimación orientativa")

1. Hoteles: no hay cifra española pública (ITH, Hosteltur) de kg por habitación ocupada; tampoco desglose público "con / sin F&B" por categoría salvo el ejemplo Milnor ("No food and beverage"). La cifra Marriott (8,2 / 10 / 12,7 kg) solo está en Scribd, no verificada. Los casos Girbau Meliá Cuba (2.700 a 8.700 kg/día) aparecían en buscador pero sus PDF devuelven 404: no usar.
2. Hostels / albergues: no hay kg por cama ni por cambio; solo la regla de frecuencia del pliego de Madrid y el cálculo propio con pesos Milnor (aprox. 0,9 a 1,3 kg por cambio de cama individual).
3. Apartamentos turísticos: no hay kg por cambio con fuente fiable (solo blogs de proveedores no verificados). Usar suma de piezas x pesos Milnor.
4. Residencias de mayores: kg de ropa personal por residente en España (el dato AMAS es solo ropa plana). La cifra Miele UK de 0,6-0,75 kg no indica periodo. Colorado (10 lb/cama/día) y el servicio municipal de Madrid (13,8 kg/usuario/mes, lavandería a domicilio) no se pudieron abrir (403).
5. Residencias de estudiantes: kg por estudiante y semana (solo hay cargas/semana y ratio de máquinas).
6. Hospitales: benchmark Becker's (<15 lb por día-paciente) no verificado (403). No hay fuente española oficial de kg/cama/día; solo el cálculo propio de Virgen de la Torre (3,6 kg).
7. Fisioterapia: toallas o sábanas por sesión.
8. Gimnasios: solo fuente de proveedor (1,8-2,2 toallas por visita). Clubes deportivos: peso de equipación por jugador (camiseta + pantalón + medias) sin fuente fiable.
9. Peluquerías / barberías: toallas por cliente (2-3 aparece solo en blogs de proveedores, no verificado).
10. Estética / spa: toallas, albornoces y sábanas por tratamiento.
11. Restaurantes: kg de mantelería por cubierto o por plaza y día.
12. Autolavado / detailing: paños de microfibra por coche (solo retailers, 403); peso real de un paño 40x40 cm (solo cálculo por gramaje).
13. Guarderías: kg por niño y día; baberos, sábanas y toallas por niño.
14. Veterinarios y peluquerías caninas: toallas por animal.
15. Campings: kg o lavados de autoservicio por parcela y día; la norma catalana (1 lavadero por 20/30/45 unidades, sustitución por lavadoras) no verificada.
16. Hípicas: peso total de mantas y sudaderos (los fabricantes publican gramos de relleno, no peso de la pieza).
17. Pesos textiles: funda nórdica y sábanas de algodón 100 % de medidas europeas (Milnor es mayoritariamente poliéster/algodón y medidas americanas).
18. Regla "secadora 1,5x lavadora": solo verificada indirectamente (Electrolux 1:9 vs 1:18; caso Girbau 25 kg / 37 kg). La fuente explícita (Scribd) no está verificada.
19. Calculadoras: no hay calculadora pública de Girbau, Miele, Primus ni UniMac; la de Caterkwik no expone sus supuestos.
