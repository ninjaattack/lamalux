# Семантика: карта поисковых запросов Испании для LamaLux (оборудование для прачечных, B2B)

Дата сбора: 14.11.2026. Файл с данными: `/Users/anatoliymikhaylow/lamalux/work/research/keywords.csv` (2015 строк, UTF-8, колонки `keyword,cluster,intent,source,evidence_url,existing_page,proposed_page,priority,notes`).

Как читать «оценку». Объёмов поиска нет (нет доступа к Keyword Planner, Ahrefs, Semrush). Вместо объёма в CSV и здесь стоит **оценка интереса**: в скольких списках подсказок Google встретилась фраза (число в скобках, например «(19)»). Плюс: попала ли фраза в первые 5 подсказок для короткого сида. Это **оценка**, а не объём. Она показывает только, что Google считает фразу частой. Перед запуском Ads все группы нужно прогнать через Keyword Planner (гео Испания, язык испанский).

## 1. Какие запросы вводят пользователи в Испании (метод и кластеры)

### Takeaway
Спрос в подсказках Google.es держится на пяти темах. Первая: ёмкость и цена («lavadora industrial 20 kg», «15 kg precio», «12 kg precio»). Вторая: секонд-хенд, это самый частый модификатор после ёмкости. Третья: машины с монетоприёмником («lavadora monedas precio»). Четвёртая: сколько стоит открыть прачечную («cuánto cuesta montar una lavandería pequeña / automática / en España»). Пятая: франшиза. Узкие ниши (спортзал, дом престарелых, швабры, лошади, спа, жилой дом) почти не дают подсказок. Сильно мешает латиноамериканский шум: даже с `gl=es` в подсказках много Мексики, Чили, Перу и т. д.

### Cited Findings

**Метод**
- Сделано 1 945 запросов к публичному endpoint подсказок `suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=…` 14.11.2026. Сиды: 8 базовых фраз × алфавит; модификаторы (precio, segunda mano, para, de, con, a gas, renting, monedas, recambios, ciudades и т. д.); ёмкости 6–100 кг; ниши; 30 брендов; вопросы (cómo/qué/cuánto/dónde/es rentable); варианты на каталанском, баскском и галисийском. Пример: [подсказки «lavadora industrial»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial).
- Получено 7 382 уникальные подсказки. 501 сид вернул пустой список. 317 подсказок содержат явный признак Латинской Америки: mexico 110, chile 50, guatemala 48, peru 47, colombia 41, ecuador 27, argentina 15, home depot 9, mercado libre 7 (подсчёт по кэшу подсказок; пример [«lavadora industrial precio»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+precio): первые 10 подсказок — Перу, Эквадор, Колумбия, Аргентина и т. д., «precio españa» только на 11-м месте).
- Фильтры: доменные слова, отсев ЛатАм и португальского (quanto custa, franquia, sem, uma), отсев чужих товаров. Остались 3 949 классифицированных фраз. В CSV попали 2015 строк: все релевантные B2B-фразы; для «шумных» кластеров (бренды, «otros», «смешанный: услуга») только фразы, найденные минимум в 2 списках; минус-кандидаты только из ≥3 списков, не больше 60 на категорию; остаточный шум (португальский, фены, игрушки) удалён вручную. Ещё 24 строки взяты из FAQ и H2 конкурентов и из SERP. Классификация (кластер, интент, страница, приоритет) сделана правилами по словам и проверена выборками; ошибки в длинном хвосте возможны.
- Эхо-подсказки (client=firefox) подтверждают головные запросы: [«lavadora industrial»](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadora+industrial) → 20 kg, 15 kg precio, para lavanderia, precio, segunda mano, 20 kg precio, 15 kg, 30 kg precio, girbau. [«lavadoras industriales»](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadoras+industriales) → precios, autoservicio, autoservicio precio, de segunda mano, para lavandería, cerca de mi. [«secadoras industriales»](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=secadoras+industriales) → segunda mano, precios, de ropa, a gas, para lavandería, girbau.

**Ёмкость (сумма появлений во всех списках, оценка)**
- Стиральные: 20 кг — 74 (29 разных фраз), 15 кг — 44, **12 кг — 29**, 30 кг — 28, 100 кг — 16, 25 кг — 15, 50 кг — 12, 10 кг — 12, 18 кг — 10. Ёмкости LamaLux встречаются редко: 16 кг — 6, 22 кг — 6, 35 кг — 4, 45 кг — 4. Источник: [«lavadora industrial 13 kg»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+13+kg) подсказывает «12 kg precio» и «12 kg» рядом с «13 kg precio».
- Сушильные: 20 кг — 45, 15 кг — 27, 25 кг — 18, 30 кг — 11, 12 кг — 10. На сиды [«secadora industrial 13 kg»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=secadora+industrial+13+kg) и «33 kg» подсказок нет.

**Сводка кластеров в CSV** (строк; A/B/C; основная страница; топ-фразы с оценкой)

| Кластер | Строк | A/B/C | Страница (есть / предлагается) | Топ-фразы (оценка) |
|---|---|---|---|---|
| Lavadora industrial por capacidad | 134 | 92/25/17 | /maquinas/lavadoras-industriales/ + модели | lavadora industrial 12 kg precio (11); 20 kg (9); lavadoras industriales 12 kg (8); 15 kg precio (7) |
| Recambios / servicio técnico | 130 | 0/0/130 | — / /servicio-tecnico/ | lavadoras industriales reparacion (5); repuestos lavadoras industriales (3) |
| Segunda mano / ocasión | 126 | 0/126/0 | — / гид «segunda mano o nueva» | secadora industrial segunda mano (26); lavadora industrial para lavanderia segunda mano (20); lavadora monedas segunda mano (19); secadoras industriales a gas segunda mano (19) |
| Maquinaria para lavandería autoservicio | 124 | 124/0/0 | /sectores/lavanderia-autoservicio/ | maquinaria lavanderia autoservicio (18); lavadora industrial para autoservicio (16); maquinaria lavanderia automatica (15) |
| Marcas competidoras | 115 | 0/115/0 | — / гид по маркам | lavadora profesional lg (16); alliance laundry systems españa (10); grandimpianti secadora (10); secadora industrial girbau (7) |
| Máquinas con monedero / de monedas | 108 | 108/0/0 | гид sistemas-de-pago / **нет посадки** | lavadora monedas precio (19); lavadora monedas (10); lavadora de monedas (9); comprar lavadora industrial con monedero (5) |
| Columna / lavadora-secadora | 93 | 61/0/32 | /maquinas/columnas-lavadora-secadora/ | lavadora y secadora industrial para negocio (8); … precio (8); lavadora secadora industrial a gas (6) |
| Franquicia lavandería autoservicio | 90 | 90/0/0 | /franquicia/ | franquicia lavanderia precio (19); franquicia lavanderia españa (11); franquicia lavanderia industrial (8) |
| Rentabilidad lavandería autoservicio | 77 | 39/38/0 | /franquicia/rentabilidad/, гид cuanto-factura | lavanderia autoservicio beneficios (8); lavanderias autoservicio son rentables (8); plan de negocio lavanderia autoservicio pdf (5) |
| Lavadora profesional / semi industrial / pequeña | 74 | 36/38/0 | LX13 / **нет категории** | secadora industrial pequeña (26); lavadora profesional precio (20); lavadora profesional lavanderia (15) |
| Montar lavandería autoservicio (cómo) | 73 | 68/5/0 | гид como-montar | montar lavanderia (18); montar lavanderia automática (8); montar lavanderia autoservicio madrid (6) |
| Coste de montar lavandería autoservicio | 48 | 48/0/0 | — / **гид «cuánto cuesta montar»** | cuanto cuesta montar una lavanderia pequeña (25); … automatica (24); … en españa (23); montar lavanderia precio (21) |
| Secadora industrial a gas | 29 | 29/0/0 | гид gas-o-electrica / **нет посадки** | secadoras industriales de gas (18); secadora industrial gas (15); … de ropa a gas (9) |
| Renting / financiación / alquiler | 29 | 29/0/0 | — / /financiacion/ | lavadoras industriales renting (7); alquiler maquinaria lavanderia autoservicio (4) |
| Lavadora/Secadora industrial precio/compra | 48 | 48/0/0 | семейства / /precios/ | secadora industrial precios (31); secadoras industriales precios (19); lavadoras industriales precios (14) |
| Genérico B2B «para negocio/empresa» | 19 | 18/1/0 | семейства | lavadora industrial para empresas (28); secadoras industriales para negocio (18); lavadoras industriales para empresas (16) |
| Nicho: hoteles | 27 | 26/0/1 | /sectores/hoteles/ | lavadora y secadora industrial para hotel (11); lavadora industrial para hoteles precio (10) |
| Maquinaria lavandería industrial | 24 | 24/0/0 | /sectores/lavanderias-industriales/ | maquinaria lavanderia industrial (17); … precios (8) |
| Licencias y requisitos | 33 | 0/33/0 | гиды licencias, epigrafe-iae | licencia para lavandería autoservicio (5); lavanderia autoservicio iae (4) |
| Остальные ниши | ~90 | — | /sectores/* | lavadora industrial para mascotas (15); lavanderia para airbnb (4); lavadora para casa rural (4); lavadoras industriales para hospitales (5); maquinaria tintorería (3) |
| Geo B2B | 29 | 0/29/0 | /zonas/* | lavadoras industriales canarias (4); lavadora industrial tenerife (2); bilbao, albacete, valencia (2) |

**Синонимы и формулировки**
- «Lavandería **automática**» — частый синоним autoservicio: cuanto cuesta montar una lavanderia automatica (24), maquinaria lavanderia automatica (15), montar lavanderia automática (8). Источник: [«montar lavanderia»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=montar+lavanderia).
- Встречается «self service»: maquinaria para lavandería self service (3).
- «Profesional / semi industrial» — отдельный пласт: lavadora profesional precio (20), lavadora semi industrial 15 kg (5), secadoras semi industriales precios (4). Источник: [«lavadora semi industrial»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+semi+industrial).
- Слова о монетоприёмнике: «de monedas», «con monedero», «con fichas», «con tarjeta», «con qr». Источник: [«lavadora de monedas»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+de+monedas).

**Ниши, на которые у Google нет подсказок (оценка: очень низкий интерес к точной формулировке)**
- Пустые списки: [«lavadora industrial para gimnasio»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+para+gimnasio), «… para residencia de mayores», «… para mopas», «lavadora para caballos», «lavadora para spa», «… para comunidad de vecinos», «… para camping».
- Есть подсказки: «lavadora industrial para hotel(es)», «lavadora industrial para mascotas», «lavandería para airbnb / apartamentos turísticos», «lavadora para casa rural», «lavandería para restaurantes», «lavadora peluquería», «lavadoras industriales para hospitales», «maquinaria tintorería». Источник: [«lavadora industrial para»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+para) → para lavandería, para casa, para hotel, para hospitales, para negocio, para tintorería.

**Каталанский, баскский, галисийский**
- [«rentadora industrial»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=rentadora+industrial) → «rentadora industrial girbau», «rentadores industrials».
- «assecadora industrial» автоматически исправляется на «secadora industrial».
- [«bugaderia autoservei»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=bugaderia+autoservei): только потребительские запросы (cerca de mi, speed queen, города).
- Есть «bugaderia industrial».
- Баскские и галисийские варианты («garbigailu industriala», «lavandaría autoservizo») подсказок не дали.

**Бренд LamaLux**
- [«lamalux»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lamalux) → «lamalux стиральная машина» и посторонние фразы (lumalux, lama luxalon). Брендового спроса на испанском в подсказках не видно.

**SERP-наблюдения (WebSearch, поисковик с локацией США, не Google.es)**
- По «lavadora industrial» в выдаче есть бытовой листинг MediaMarkt [mediamarkt.es/list/lavadora-industrial](https://www.mediamarkt.es/eu/list/lavadora-industrial). Значит, часть людей так называет бытовые машины большой загрузки.
- По «consumo lavadora industrial» ранжируется статья Repsol: [repsol.es](https://www.repsol.es/autonomos-y-empresas/asesoramiento/consumo-lavadora-industrial/).
- По «segunda mano» выдачу занимают Wallapop и Machineseeker: [wallapop: lavadora-industrial](https://es.wallapop.com/electrodomesticos/lavadora-industrial/leganes), [machineseeker.es](https://www.machineseeker.es/mss/lavavajillas+industrial).
- По «comprar lavadora industrial 13 kg precio» выходят бытовые машины 13 кг и каталоги Hosteleria10 с пометкой «precios pueden estar desactualizados»: [hosteleria10 catálogo](https://hosteleria10.com/recursos/catalogos/catalogo-lavadoras-autoservicio-hosteleria10.pdf).

### Inferences
- Для Ads первыми идут группы «ёмкость + precio», «de monedas / con monedero», «secadora industrial a gas», «para empresas / para negocio», «maquinaria lavandería autoservicio / automática», «cuánto cuesta montar una lavandería» и «franquicia lavandería». Во всех этих группах обязательны минус-слова по ЛатАм и бытовой технике (раздел 5).
- В карточке LX13 и в объявлениях стоит писать «12-13 kg». Подсказка «12 kg» встречается примерно в 29 списках против единичных для «13 kg». По данным проекта, 12 кг у производителя соответствуют 13 кг LamaLux (memory `lamalux-site-catalog`).
- Чаще всего ищут 20, 15 и 30 кг стиральные и 20, 15 и 25 кг сушильные. Таких моделей у LamaLux нет. Нужны «мостовые» страницы или блоки на семействах: «¿Buscas 20 kg? → LX16 o LX22». Без них трафик уйдёт к тем, у кого есть точная модель.
- Нишевые посадки лучше работают в Ads (фраза и широкое соответствие с ключом «lavadora industrial» + ниша), чем в SEO. Длинных нишевых подсказок нет. Исключения: отели, домашние животные, апартаменты и Airbnb, рестораны, больницы.

### Gaps
- Нет объёмов и CPC. Все «оценки» — частота в подсказках, не объём.
- PAA и «Búsquedas relacionadas» Google.es недоступны: WebSearch ищет с локацией США и не показывает эти блоки.
- Подсказки Google персонализируются и меняются; это снимок на 14.11.2026 без учёта устройства и региона внутри Испании.

## 2. Вопросы пользователей («Otras preguntas de los usuarios»)

### Takeaway
Настоящий блок PAA Google.es получить не удалось. Вместо него собраны 208 вопросных подсказок (cómo/qué/cuánto/dónde/es rentable) и FAQ/H2 четырёх конкурентов. Больше всего вопросов о стоимости открытия, доходности, количестве машин и килограммов, газе против электричества, монетоприёмниках и лицензиях/IAE.

### Cited Findings
**Вопросы из подсказок Google.es** (оценка в скобках; страница LamaLux → или «нет»)
- Стоимость открытия:
  - cuánto cuesta montar una lavandería pequeña (25) / automática (24) / en España (23) / autoservicio (11) / de autoservicio (7) / en Madrid (3) → **нет отдельного гида**; есть /guias/como-montar-una-lavanderia-autoservicio/. Источник: [«cuanto cuesta montar una lavanderia»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=cuanto+cuesta+montar+una+lavanderia).
  - cuánto cuesta montar una lavandería industrial (24) → /sectores/lavanderias-industriales/.
  - cuánto cuesta montar una lavandería open blue / speed queen (3) → у конкурентов-франшиз.
  - cuánto dinero se necesita / cuánto necesito para abrir una lavandería (1).
- Доходность:
  - es rentable montar una lavandería autoservicio (4) / en España (4) / poner (2); lavanderías autoservicio son rentables (8) → /franquicia/rentabilidad/.
  - cuánto gana una lavandería autoservicio (3) / al mes (2); cuánto se gana en una lavandería autoservicio en España (2); cuánto factura una lavandería autoservicio (2); cuánto genera una lavandería autoservicio (1) → /guias/cuanto-factura-una-lavanderia-autoservicio/.
  - Источник: [«es rentable una lavanderia»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=es+rentable+una+lavanderia+autoservicio).
- Требования и процедуры:
  - qué se necesita para montar una lavandería autoservicio (2) / industrial (2); qué permisos necesito para abrir una lavandería (1); requisitos para abrir una lavandería autoservicio (3) → /guias/licencias-para-abrir-una-lavanderia-autoservicio/.
  - cómo tributa una lavandería autoservicio (1), lavandería autoservicio iae (4), cnae lavandería autoservicio (2) → /guias/epigrafe-iae-de-una-lavanderia-autoservicio/.
- Цена машин:
  - cuánto cuesta una lavadora industrial para lavandería (5) / para negocio (4) / en España (3) / de 20 kg (2) / de 15 kg (2); cuánto vale una lavadora industrial de 12 kg (1); cuánto cuesta una secadora industrial para lavandería (5) → **нет страницы цен**.
  - cuánto cuesta / vale una lavadora de monedas (1) → **нет посадки**.
  - Источник: [«cuanto cuesta una lavadora industrial»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=cuanto+cuesta+una+lavadora+industrial).
- Ёмкость и расчёт:
  - cuántos kilos lava / caben en una lavadora industrial (2–3); qué capacidad tiene una lavadora industrial (2) → /guias/que-capacidad-de-lavadora-industrial-elegir/.
  - cuántas lavadoras tiene una lavandería (2); cuántas lavanderías autoservicio hay en España (2) / en Madrid (2) → /guias/cuantas-lavadoras-y-secadoras-necesita-una-lavanderia/.
- Газ или электричество:
  - secadora de gas o eléctrica cuál es mejor (2); qué gasta más / menos secadora de gas o eléctrica (1); qué es más económico (1); cuánto gas consume una secadora industrial (2) → /guias/secadora-industrial-de-gas-o-electrica/. Источник: [«secadora de gas o electrica»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=secadora+de+gas+o+electrica).
- Как это работает:
  - cómo funciona una lavadora industrial (6) / secadora industrial (16); qué es una lavadora industrial (2) → семейства машин.
  - cómo funciona una lavandería autoservicio (5) → /guias/como-funciona-una-lavanderia-autoservicio/. Запрос потребительский.
  - cómo funciona una lavadora de monedas (2) → гид по системам оплаты.
- Монтаж и техника:
  - cómo instalar una lavadora industrial (2); cuánto pesa una lavadora / secadora industrial (2) → гиды requisitos-de-instalacion.
  - las secadoras industriales encogen la ropa (2) → нет.
- Марки:
  - cuál es la mejor lavadora industrial / mejor marca (1–2); marcas / fabricantes de lavadoras industriales en España (3) → **нет**. Источник: [«marcas de lavadoras industriales»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=marcas+de+lavadoras+industriales).
- Где купить:
  - dónde comprar lavadora industrial (2); dónde comprar lavadoras industriales autoservicio (2) → семейства и /sectores/lavanderia-autoservicio/.
- Вопрос без подсказок: «cuánto dura una lavadora industrial» — на сид подсказок нет. Тема есть только у конкурентов: [Gavinox H3 «Vida útil»](https://gavinox.es/blog/lavado/lavadora-industrial-precio-guia-de-costes-y-opciones-disponibles).

**FAQ и H2 конкурентов (вопросы, которые они закрывают)**
- Frinus, блок «Preguntas frecuentes», 6 вопросов: ¿Cuánta agua consume realmente una lavadora industrial por ciclo?; ¿Es obligatorio tener alimentación trifásica…?; ¿Qué garantía tiene una lavadora industrial de ocasión revisada frente a una nueva?; ¿Cada cuánto hay que revisar los filtros y las bombas…?; ¿Una lavadora de barrera sanitaria solo es necesaria en hospitales?; ¿Compensa comprar una lavadora industrial propia frente a externalizar…? Отдельный H2: «Nueva o de segunda mano: cómo decidir según tu presupuesto». Источник: [frinus.com](https://frinus.com/elegir-lavadora-industrial-tipo-negocio/).
- Infoautónomos: H2 «¿Es rentable montar una lavandería autoservicio?», «Requisitos…», «¿Cuánto cuesta abrir…?» (у них 30.000–120.000 €, машины 2.000–8.000 € за штуку), H3 «¿Con franquicia o sin franquicia?», «¿Dónde es mejor montar…?». Источник: [infoautonomos.com](https://www.infoautonomos.com/blog/montar-lavanderia-autoservicio/).
- Electrolux Professional: H2 «Cuánto cuesta abrir una lavandería de autoservicio», «¿Es rentable…?», H3 «¿Qué métodos de pago vas a utilizar?», «Tipos de lavanderías de autoservicio». Источник: [electroluxprofessional.com/es/montar-lavanderia-autoservicio](https://www.electroluxprofessional.com/es/montar-lavanderia-autoservicio/).
- В гиде Electrolux «mejores lavadoras industriales» блока FAQ нет. H2/H3: «Qué debe tener una lavadora industrial», «Cuáles son las mejores…», «Lavadoras coin-up», «Lavadoras de barrera sanitaria», «Lavadoras de EPI para bomberos», «Lavadoras semiprofesionales». Источник: [electroluxprofessional.com/es/mejores-lavadoras-industriales](https://www.electroluxprofessional.com/es/mejores-lavadoras-industriales/).
- Gavinox: H3 «Lavadora industrial 15 kg / 20 kg / 30 kg precio» с вилками 1.200–3.500 €, 2.000–5.000 € и 4.000–10.000 € (это их данные). Источник: [gavinox.es](https://gavinox.es/blog/lavado/lavadora-industrial-precio-guia-de-costes-y-opciones-disponibles).
- Мэрия Валенсии публикует «Requisitos higiénico-sanitarios para la apertura de autoservicios de lavandería»: [valencia.es (PDF)](https://apigobiernoabiertortod.valencia.es/documents/20142/377518/REQUISITOS%2520HIGI%25C3%2589NICOS%2520SANITARIOS%2520PARA%2520LA%2520APERTURA%2520AUTOSERVICIOS%2520DE%2520LAVANDERIA.pdf/37df1703-2900-fc9c-c13e-0415034b8b05).
- Эпиграф IAE 971.1 «Tinte, limpieza en seco, lavado y planchado» связывают с прачечными: [conversoriaecnae.es](https://www.conversoriaecnae.es/iae/9711/tinte-limpieza-seco-lavado-planchado/alta). Сводка поиска пишет, что разные источники указывают 971 или 971.1, и советует проверять в AEAT.

### Inferences
- Блоки FAQ на /maquinas/ и в гидах стоит строить из вопросов выше. Самые частые: «¿Cuánto cuesta montar una lavandería pequeña/automática?», «¿Cuánto cuesta una lavadora industrial de 20 kg?», «¿Es rentable…?», «¿Gas o eléctrica, qué gasta menos?», «¿Cuánto cuesta una lavadora de monedas?», «¿Nueva o de segunda mano?», «¿Compensa frente a externalizar?».
- Конкуренты называют цены вилками. LamaLux с ценой «desde» (ждём от клиента) и гарантией 3 года сможет отвечать на вопрос о цене точнее.

### Gaps
- Нет реального PAA Google.es. Нужна ручная проверка в браузере из Испании или выгрузка Semrush/Ahrefs.
- Ответы конкурентов (цены, сроки окупаемости) — их коммерческие утверждения, проверять их здесь не пытались.

## 3. Покрытие текущими страницами нового сайта (кластер → страница, интент, приоритет)

### Takeaway
Из 2015 строк CSV 1 514 уже имеют существующую страницу. Ещё 390 закрываются только предлагаемыми страницами. 101 строка — кандидаты в минус-слова. 12 строк остались без страницы: это вне ассортимента. Хорошо покрыты: семейства машин и модели, 21 страница /sectores/ (собраны другой сессией в течение 14.11), франшиза, гиды по запуску. Не покрыты: цены, монетоприёмник, газовые сушилки, популярные ёмкости 15/20/25/30 кг, финансирование, секонд-хенд, «без франшизы», марки, сервис.

### Cited Findings
- Сайт на момент сверки (локально, `site/`):
  - /maquinas/ + 4 семейства + 21 модель.
  - /sectores/ с 21 нишей: apartamentos-turisticos, campings, centros-de-estetica-y-spa, clinicas-y-fisioterapia, clubes-deportivos, comunidades-de-vecinos, empresas-de-limpieza, gimnasios, guarderias-y-escuelas-infantiles, hipicas, hostels-y-albergues, hoteles, lavaderos-de-coches, lavanderia-autoservicio, lavanderias-industriales, peluquerias-y-barberias, residencias-de-estudiantes, residencias-de-mayores, restaurantes-y-catering, tintorerias, veterinarias-y-peluquerias-caninas. Старые /soluciones/* — noindex-редиректы на /sectores/.
  - /franquicia/ (Flander), /franquicia/como-funciona/, /franquicia/rentabilidad/.
  - 33 гида: к 28 исходным добавились como-funciona-una-lavanderia-autoservicio, distribucion-de-una-lavanderia-autoservicio, epigrafe-iae-de-una-lavanderia-autoservicio, potencia-electrica-para-una-lavanderia, precios-de-una-lavanderia-autoservicio.
  - /zonas/ — 19 регионов и 155 городов.
  - Все URL в колонке existing_page CSV проверены скриптом на наличие `site/<url>/index.html`.
- Поиск по HTML сайта (`grep -ril` по `site/`):
  - «renting» — 0 страниц; «segunda mano» — 0; «recambio» — 0; «sin franquicia» — 0.
  - «financiaci» — 3: франшиза, rentabilidad, гид cuanto-factura.
  - «12 kg» — 1: /sectores/hipicas/.
  - «monedero» — 45 страниц, но только упоминания в карточках; отдельной посадки нет.
  - «gas» встречается на страницах сушилок, но отдельной посадки «secadora industrial a gas» нет.
- Конкуренты с отдельными посадками под эти запросы:
  - Electrolux держит Ads-посадку «Lavadoras industriales eficientes» (`?gad_source=1`): [electroluxprofessional.com/es/lavadoras-comerciales/](https://www.electroluxprofessional.com/es/lavadoras-comerciales/?gad_source=1), по исследованию сессии sectores (`work/content/sectores/research_keywords.md`).
  - Lavatur (Хетафе) занимается арендой и продажей промышленных стиральных и сушильных машин и предлагает «Gestión Compartida» без вложений клиента: [proveedores.com/lavatur](https://proveedores.com/proveedores/lavatur-autoservicio-lavanderia/).

### Inferences
- Распределение приоритетов в CSV: A — 968, B — 602, C — 445. A — коммерческий или транзакционный интент под ассортимент LamaLux, годный для Ads и SEO уже сейчас. B — информационный запрос с бизнес-интентом, ниша без подсказок, конкуренты, гео или зависимость от данных клиента. C — постпродажа, техническая информация, вне ассортимента, минус-кандидаты.
- Посадку /sectores/lavanderia-autoservicio/ стоит дотюнить под формулировки «maquinaria lavandería autoservicio» (18), «lavadora industrial para autoservicio» (16), «maquinaria lavandería automática» (15). Нужен синоним «automática».
- На страницы семейств (/maquinas/lavadoras-industriales/, /secadoras-industriales/) стоит добавить «para empresas y negocios». Это частые фразы (28 и 18), и подходящей посадки под них, кроме семейств, нет.

### Gaps
- Не проверялся текст каждой страницы /sectores/: колонка existing_page показывает, что страница есть, но не то, что фраза в ней раскрыта.
- Другая сессия продолжает добавлять страницы. Сверка сделана на момент 14.11.2026 и показала, что сайт пересобирался прямо во время работы.

## 4. Каких страниц не хватает (приоритетная таблица)

### Takeaway
Восемь страниц уровня A закрывают самый частый коммерческий спрос без посадки:
1. Посадка «lavadoras con monedero».
2. /precios/.
3. Гид «cuánto cuesta montar una lavandería».
4. Посадка газовых сушилок.
5. Мостовые страницы на 20/15/30 кг.
6. /financiacion/.
7. «Sin franquicia / llave en mano».
8. «Lavadora profesional / semi industrial».

Часть из них зависит от данных клиента: цены «desde», рентинг, малая машина.

### Cited Findings
Таблица. «Оценка» — сумма появлений фраз кластера в списках подсказок; фразы и доказательства в CSV, колонка proposed_page.

| # | URL (предложение) | Главный запрос | Интент | Приоритет | Почему (оценка, фраз в CSV) |
|---|---|---|---|---|---|
| 1 | /maquinas/lavadoras-con-monedero/ (+ сушилки с монетоприёмником) | lavadora de monedas / lavadora industrial con monedero | транзакционный | **A** | 108 фраз, оценка 237: lavadora monedas precio (19), lavadora monedas (10), comprar lavadora industrial con monedero (5), … 20 kg con monedero (5). Сейчас есть только гид по оплате. LamaLux продаёт монеты/QR/карту/приложение. [сид](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+de+monedas) |
| 2 | /precios/ (или /maquinas/precios/) | lavadora industrial precio / secadora industrial precios | транзакционный | **A** (после цен «desde» от клиента) | 33 фразы, оценка 131: secadora industrial precios (31), secadoras industriales precios (19), lavadoras industriales precios (14), baratas (10). У конкурентов есть гиды с вилками ([Gavinox](https://gavinox.es/blog/lavado/lavadora-industrial-precio-guia-de-costes-y-opciones-disponibles)). |
| 3 | /guias/cuanto-cuesta-montar-una-lavanderia-autoservicio/ | cuánto cuesta montar una lavandería (pequeña/automática/en España) | коммерческий | **A** | 48 фраз, оценка 208: самые частые вопросы ниши (25/24/23/21). В гиде como-montar нет раздела о стоимости. Конкуренты ([Infoautónomos](https://www.infoautonomos.com/blog/montar-lavanderia-autoservicio/), [Electrolux](https://www.electroluxprofessional.com/es/montar-lavanderia-autoservicio/)) ставят этот вопрос в H2. Связать с квизом и /franquicia/rentabilidad/. |
| 4 | /maquinas/secadoras-industriales-a-gas/ | secadora industrial a gas / secadoras industriales de gas | коммерческий | **A** | 29 фраз, оценка 96: de gas (18), gas (15), de ropa a gas (9), a gas natural (7), a gas precio (5). Сейчас есть только информационный гид «gas o eléctrica». |
| 5 | /maquinas/lavadora-industrial-20-kg/ | lavadora industrial 20 kg (precio) | коммерческий | **A** | 25 фраз, оценка 49 (по всем «20 kg» — 74). Такой модели нет: страница сравнивает LX16-W и LX22-W на реальных данных. Риск doorway, если писать без своих данных. |
| 6 | /maquinas/secadora-industrial-20-kg/ и /secadora-industrial-15-kg/ | secadora industrial 20 kg precio / 15 kg precio | коммерческий | **A** | 20 кг: оценка 29 (11+5+5…); 15 кг: оценка 27 (13+12). Ближайшие модели: LX19/LX22-DS и LX16-DS. |
| 7 | /maquinas/lavadora-industrial-15-kg/, /…-30-kg/, /…-25-kg/; /secadora-industrial-25-kg/, /…-30-kg/ | lavadora industrial 15 / 30 / 25 kg (precio) | коммерческий | B | Оценки 33 / 20 / 19 и 18 / 8. Альтернатива — одна страница «por capacidad» или блоки «¿Buscas 15/20/30 kg?» на семействах. Также писать «12 kg» на LX13 (оценка 29). |
| 8 | /financiacion/ (renting, leasing, alquiler) | lavadoras industriales renting / renting maquinaria lavandería | транзакционный | **A** при подтверждении клиентом, иначе не делать | 29 фраз, оценка 53: renting (7), alquiler maquinaria lavanderia autoservicio (4), lavadora industrial renting (4). На сайте 0 упоминаний «renting». Конкурент Lavatur работает через аренду и «gestión compartida» ([proveedores.com](https://proveedores.com/proveedores/lavatur-autoservicio-lavanderia/)). |
| 9 | /guias/lavanderia-autoservicio-con-o-sin-franquicia/ + /lavanderia-llave-en-mano/ | montar lavandería autoservicio sin franquicia / lavandería llave en mano | коммерческий | **A** | 8+2 фраз, оценка 27+3: montar lavandería autoservicio sin franquicia (9), lavandería autoservicio sin franquicia (4). LamaLux поставляет независимым и параллельно ведёт свою франшизу Flander, поэтому может честно сравнить оба пути. H3 «¿Con franquicia o sin franquicia?» у [Infoautónomos](https://www.infoautonomos.com/blog/montar-lavanderia-autoservicio/). |
| 10 | /maquinas/lavadoras-profesionales/ (малая категория) | lavadora profesional (precio) / lavadora semi industrial / secadora industrial pequeña | коммерческий | **A** при появлении малой машины, иначе B (вести на LX13) | 74 фразы, оценка 191: secadora industrial pequeña (26), lavadora profesional precio (20), lavadora profesional lavanderia (15), lavadora industrial 9 kg precio (7). Ждём 5-ю категорию (SMALL_WASHER) от клиента. |
| 11 | /guias/lavadora-industrial-segunda-mano-o-nueva/ | lavadora/secadora industrial segunda mano | транзакционный (б/у) | B | 126 фраз, оценка 429 — самый частый модификатор: secadora industrial segunda mano (26), lavadora … para lavanderia segunda mano (20), lavadora monedas segunda mano (19). LamaLux продаёт новое. Нужен SEO-гид «nueva con 3 años de garantía vs usada»; в Ads — минус. Если у клиента есть демо- или восстановленные машины, страница становится A. |
| 12 | /guias/marcas-de-lavadoras-industriales/ | marcas / fabricantes de lavadoras industriales en España | коммерческий | B | 26 общих фраз + 115 брендовых: fabricantes … en España (3), marcas … en España (3), lavadora profesional lg (16), alliance laundry españa (9–10), secadora industrial girbau (7). Конкурентная кампания в Ads без товарных знаков в тексте. [сид](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=marcas+de+lavadoras+industriales) |
| 13 | /guias/plan-de-negocio-lavanderia-autoservicio/ | plan de negocio lavandería autoservicio (pdf) | информационный | B | Около 12 фраз: plan de negocio … pdf (5), plan de negocio lavandería autoservicio (5), lavandería autoservicio proyecto (4). Подходит как лид-магнит: шаблон или калькулятор. |
| 14 | /servicio-tecnico/ (сервис + запчасти) | servicio técnico / reparación / repuestos lavadoras industriales | транзакционный (постпродажа) | C (SEO), минус в Ads | 127 фраз, но низкая частота: reparación (5), repuestos (3). Делать, только если есть сеть техников по Испании. Сейчас есть только /guias/garantia-y-servicio-tecnico-lamalux/. |
| 15 | /guias/lavadora-industrial-o-domestica/ | lavadora industrial vs doméstica | информационный | C/B | 4 фразы. Помогает отсечь бытовой трафик (MediaMarkt в выдаче) и объяснить ценность. |
| 16 | Блок или страница «secadora industrial con bomba de calor» | secadora industrial con bomba de calor | коммерческий | B (если есть в линейке) | 3 фразы, оценка 23 (10+8+5). Проверить у клиента; иначе минус. |
| 17 | Ниши без страниц: hospitales/sanitario (сейчас /sectores/clinicas-y-fisioterapia/), bomberos/EPI | lavadoras industriales para hospitales | коммерческий | C | 5+4. Нужна barrera sanitaria и тендеры, это вне ассортимента. Сессия sectores отклонила bomberos. |

### Inferences
- Страницы 1–6 и 9 можно делать сразу на данных из каталога.
- /precios/, /financiacion/ и малая категория (10) зависят от ответов клиента: цены «desde», наличие рентинга, малая машина. В `ВОПРОСЫ_КЛИЕНТУ.md` это уже частично стоит.
- Секонд-хенд — самый массовый модификатор. Для Ads это главный «слив» бюджета, если не добавить минус.

### Gaps
- Нет данных, какие из этих URL реально дадут конверсии. Нужна проверка в Keyword Planner и тестовые группы Ads.
- Не проверено, продаёт ли клиент б/у или демо-машины, есть ли тепловой насос, работает ли с рентинговыми компаниями.

## 5. Ловушки Google Ads: минус-слова (кандидаты)

### Takeaway
Главные источники пустого трафика:
1. Потребители, которые ищут, где постирать (lavandería autoservicio + город, cerca de mí, reseñas).
2. Бытовая техника («… para casa / para el hogar»: 39 и 34 списка).
3. Чужие товары, называемые «lavadora/secadora industrial»: детали, посуда, фен, зерно.
4. Секонд-хенд.
5. Постпродажа.
6. Латинская Америка и португальский язык.
7. Вакансии.
8. Покупка готового бизнеса (traspaso).

### Cited Findings
Примеры из подсказок (оценка в скобках):
- **Потребители, ищущие прачечную**: lavandería autoservicio cerca de mí (6), … cerca de mí ubicación (4), … más cercana (3), … 24 horas cerca de mí (3), lavandería autoservicio + город (vigo 4; madrid, málaga, bilbao, oviedo, granada, valladolid, zaragoza, usera, torrevieja — по 3), … reseñas / fotos (3), … hay que llevar detergente (6), … cómo funciona (5), … cuánto tarda (3), lavandería autoservicio precio(s) (6–7, двусмысленно), cuánto cuesta lavar un edredón. Названия сетей: la colada, speed queen reseñas, lavafresh, iwash, open wash. Источник: [«lavanderia autoservicio»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavanderia+autoservicio). Кандидаты в минус: «cerca», «cerca de mí», «más cercana», «abierta», «horario», «reseñas», «fotos», «cómo funciona», «cómo usar», «cómo lavar», «detergente», «edredón», «precio por kilo», «precio lavado», «cuánto tarda»; названия сетей (кроме конкурентной кампании).
- **Бытовое**: secadora industrial para casa (39), lavadora industrial para el hogar (34), montar lavandería en casa (20), lavadora y secadora industrial para casa (8), carga superior (3), aliexpress (3), alibaba (2), mediamarkt (2), integrable, integrada, inox; samsung, lg, whirlpool, bosch, balay, indesit без «industrial/profesional»; lidl, hipercor; «gran capacidad». Источник: [«lavadora industrial para»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+para). Кандидаты: «para casa», «hogar», «en casa», «doméstica», «carga superior», «integrable», «integrada», «gran capacidad», «portátil», «mini», «camping» (бытовой контекст), бытовые бренды и ритейлеры. Осторожно: «lavadora para casa rural» — B2B, «casa rural» в минус не добавлять. LG Giant/Titan профессиональные — решить отдельно.
- **Другой товар**: lavadora industrial para piezas (28), lavadora de platos industrial (5), secadora industrial de mano (4, сушилка для рук), para tenis/zapatillas (4), para cabello (3), granos/café/cacao/alimentos/serigrafía (3), alfombras (3), a vapor para autos (3), de pisos (2, поломоечная машина), uniforme tintorería (5). Кандидаты: «piezas», «platos», «vajilla», «lavavajillas», «de mano», «manos», «cabello», «pelo», «granos», «café», «cacao», «alimentos», «frutas», «serigrafía», «alfombras», «zapatillas», «tenis», «pisos», «autos», «coches», «hidrolavadora», «presión», «ultrasonidos». Источник: [«lavadora industrial p»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+p).
- **Секонд-хенд** (если клиент не продаёт б/у): segunda mano (до 26), usada/usadas, ocasión (12), wallapop (3), milanuncios (3), «2 mano», seminueva, antigua. Источник: [«secadora industrial segunda mano»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=secadora+industrial+segunda+mano).
- **Постпродажа**: reparación (5), repuestos, recambios, servicio técnico, manual / manuales pdf (Girbau, Unimac, IPSO, Primus, Domus, Speed Queen), error, no centrifuga, no calienta, banda, correa, motor, placa, rodamientos, termostato, quemador, diagrama.
- **Покупка готового бизнеса**: lavandería autoservicio traspaso (4), en venta (3), se vende (2), «traspaso + город» (Madrid, Valencia, Alicante, Málaga, Zaragoza, Vigo…). Источник: [«lavanderia autoservicio traspaso»](https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavanderia+autoservicio+traspaso). Как отдельную аудиторию «купить vs открыть с нуля» можно использовать только в SEO.
- **Вакансии и курсы**: lavanderías trabajo (5), ofertas de empleo (4), empleo (3), ilunion lavanderías empleo, curso lavandería, cuánto gana una empleada de lavandería. Кандидаты: «empleo», «trabajo», «ofertas de trabajo», «curso», «sueldo», «empleada», «ilunion». Осторожно: «ropa de trabajo» — B2B.
- **ЛатАм и португальский**: México, Perú, Colombia, Chile, Argentina, Ecuador, Guatemala, Venezuela, Mercado Libre, Home Depot, Coppel, Liverpool, Sodimac, «lavarropas», «pesos», «costo», «valor»; португальские «quanto custa», «franquia», «preço», «lavanderia self service sem». Плюс гео-таргетинг только на Испанию. Подсчёт ЛатАм-признаков приведён в разделе 1.
- **Услуга прачечной вместо оборудования**: servicio de lavandería para hoteles / empresas, laundryempresas, lavandería industrial cerca de mí, lavandería para hoteles + город (Madrid 4, Málaga 3, Valencia 3). Кандидаты: «servicio de lavandería», «recogida», «a domicilio», «cerca de mí».
- **Вне ассортимента**: barrera sanitaria (5), planchadora / calandra, EPI bomberos, ёмкости 50–300 кг.
- Сессия sectores уже собрала общий список минус-слов, он совпадает с этими группами: `work/content/sectores/research_keywords.md`, раздел «Negativas generales».

### Inferences
- «Lavandería autoservicio» без модификатора — смешанный и в основном потребительский запрос. Для Ads в нишевой кампании брать только сочетания с «montar», «abrir», «maquinaria», «máquinas», «franquicia», «cuánto cuesta montar», «proveedores».
- «Precio» в связке с «lavandería autoservicio» двусмысленен: клиент спрашивает цену стирки, владелец — что поставить в прайс (гид precios-de-una-lavanderia-autoservicio). В Ads его лучше исключить или брать только точное соответствие с «montar».
- «Opiniones» исключать нельзя: «franquicia lavandería opiniones» и «montar lavandería autoservicio opiniones» — это инвесторский интент.

### Gaps
- Минус-слова — кандидаты по подсказкам. Окончательный список собирается по отчёту «Поисковые запросы» после 1–2 недель кампании.
- Не проверено, как Google Ads в Испании матчит «lavadora industrial» на бытовые машины: брать ли «lavadora industrial» в широком соответствии или только во фразовом.
