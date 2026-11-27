# Google Ads для LamaLux: план запуска

**0.** 14.11.2026 · Основа: треки «Google Ads и трекинг» и «Семантика» [F1], keywords.csv (только выборка NEG-строк) [F2], текущий `site/` (около 03:20) [F3]. Объёмов поиска и испанских CPC нет: доступа к Keyword Planner не было, поэтому перед запуском все группы нужно прогнать через Keyword Planner в аккаунте. Числа в скобках у фраз — в скольких списках подсказок Google фраза встретилась (относительный сигнал, не объём). Прикидки помечены «оценка». Общий контекст — [plan_no1.md](plan_no1.md), §5 [F4].

## 1. Что должно быть готово до первого клика

| # | Условие | Статус 14.11.2026 | Источник |
|---|---|---|---|
| 1 | Баннер cookies по AEPD и Consent Mode v2 (`ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`) | нет баннера; Política de cookies готова | [1, 2, F5] |
| 2 | GTM, GA4, тег Ads с user-provided data; исправлены 7 ошибок трекинга (двойные события, `generate_lead` при открытии WhatsApp, tel: без событий и др.) | не сделано | [F6, F4] |
| 3 | Эндпоинт для заявок (Cloudflare Worker → Google Sheet), Ref-код в тексте WhatsApp, сохранение gclid/gbraid/wbraid | `LEAD_ENDPOINT` пуст | [F7, 3] |
| 4 | Конверсионные действия, включая offline, созданы до первых кликов; offline-данные грузить не раньше чем через 4–6 ч после создания действия; новые интеграции offline-импорта — через Data Manager | не сделано | [4, 5] |
| 5 | Верификация рекламодателя: документы Lavanderías Industriales Flander S.L.; имя видно в Ads Transparency Center | не сделано | [6] |
| 6 | Автопометка включена, GA4 связан с Ads; конверсии из GA4 не использовать как primary (двойной счёт, оценка) | не сделано | [7] |
| 7 | Посадочные доступны и в индексе (сайт на Cloudflare) | сайт не развёрнут | [F4] |

## 2. Настройки на старте

| Параметр | Значение | Почему / источник |
|---|---|---|
| Тип кампаний | только Search. PMax и Demand Gen — позже | PMax — после ≥15 конверсий за 30 дней на целевом действии [8]; Demand Gen требует дневной бюджет ≥10× tCPA и ≥50 конверсий [9] |
| Сети | только поиск Google; партнёров поиска и КМС на старте выключить (оценка) | чище данные на малом бюджете |
| Гео | вся Испания, опция «Presence» (люди, которые находятся или регулярно бывают в зоне) | Google советует её при лидах из-за пределов зоны [8]; Канары, Балеары, Сеута, Мелилья — по ответу владельца о доставке (вопрос №11) [F8] |
| Язык | испанский; каталанский — отдельным тестом (оценка) | в подсказках есть «rentadora industrial», «bugaderia industrial» [10] |
| Расписание | объявления 24/7; ассет звонка — только в часы, когда отвечают (вопрос №5) | квиз и WhatsApp работают круглосуточно [F1, F8] |
| Соответствие | phrase и exact; broad — только со Smart Bidding и накопленными конверсиями (оценка) | ЛатАм-шум и бытовой интент велики [11, 12] |
| Ставки на старте (оценка) | первые 2–4 недели — «Maximizar clics» с лимитом CPC или ручной CPC, чтобы собрать запросы и конверсии; при ≥15 конверсиях за 30 дней в кампании — «Maximizar conversiones», затем целевая цена конверсии; value-стратегии — после offline-импорта продаж | ориентир Google по объёму для value-стратегий и обучение 1–2 недели (до 6) [8]; конкретный порог для Search в источниках не найден |
| Бюджет | решает владелец (вопрос §11 №14 в plan_no1.md); испанских CPC в открытых источниках нет | единственный бенчмарк — американский: Industrial & Commercial CPC 5,87 $, CR 8,20 % [13, 14] |
| Ассеты | sitelinks: /maquinas/, /franquicia/, /guias/cuanto-cuesta-montar-una-lavanderia-autoservicio/, /sectores/; callouts только из проверяемых фактов: «3 años de garantía», «Envío en 24 h desde almacén», «48 h de prueba de carga» [F9]; ассет звонка с номером переадресации Google (Испания поддерживается) [15]; ассет WhatsApp — бета, после верификации [16] | утверждения из объявлений должны быть на посадочной [17] |

## 3. Кампании, группы, ключи, посадки

Обозначения: `[ключ]` — exact, `"ключ"` — phrase. Все посадки существуют в `site/` на 14.11.2026 [F3, F10]. Частоты — из keywords.csv и заметки по семантике [F2, F1].

### 3.1 ES · Search · Marca

| Группа | Ключи | Посадка | Примечание |
|---|---|---|---|
| LamaLux | `[lamalux]`, `"lamalux lavadoras"`, `"lamalux secadoras"` | / | испанского брендового спроса в подсказках пока нет [18]; кампания защищает бренд и отделяет брендовые конверсии |
| Flander (инвестор) | `"flander franquicia"`, `"flander llave en mano"`, `"montar lavandería flander"` (оценка) | /franquicia/ | запросы вида «lavandería autoservicio flander valencia» — потребители, ищущие адреса прачечных [19]: их не брать |

### 3.2 ES · Search · Producto

| Группа | Ключи (частота в подсказках) | Посадка |
|---|---|---|
| Lavadoras industriales | `"lavadora industrial para empresas"` (28), `"lavadoras industriales para negocio"`, `"lavadoras industriales"`, `"comprar lavadora industrial"`, `[lavadora industrial]` | /maquinas/lavadoras-industriales/ |
| Secadoras industriales | `"secadoras industriales para negocio"` (18), `"secadoras industriales"`, `[secadora industrial]` | /maquinas/secadoras-industriales/ |
| Secadoras a gas | `"secadoras industriales de gas"` (18), `"secadora industrial gas"` (15), `"secadora industrial a gas natural"` (7) | /maquinas/secadoras-industriales-a-gas/ |
| Por capacidad | `"lavadora industrial 20 kg"`, `"lavadora industrial 15 kg"`, `"lavadora industrial 12 kg"`, `"lavadora industrial 30 kg"`, `"secadora industrial 20 kg"`, `"secadora industrial 15 kg"` (20 кг — 74 появления, 15 кг — 44, 12 кг — 29) | /maquinas/por-capacidad/ |
| Модели LamaLux | `[lavadora industrial 13 kg]`, `[lavadora industrial 16 kg]`, `[lavadora industrial 22 kg]`, `[lavadora industrial 27 kg]`, `[secadora industrial 33 kg]` и т.п. | карточка модели, например /maquinas/lavadora-industrial-22-kg-lx22-w/ |
| Monedero | `"lavadora de monedas"`, `"lavadora monedas precio"` (19), `"lavadora industrial con monedero"`, `"comprar lavadora industrial con monedero"` (5) | /maquinas/lavadoras-con-monedero/ |
| Columnas | `"lavadora y secadora industrial para negocio"` (8), `"lavadora secadora industrial"` | /maquinas/columnas-lavadora-secadora/ |
| Maquinaria lavandería | `"maquinaria lavandería"`, `"maquinaria para lavandería"` | /maquinas/ |
| Precio (только после цен на сайте) | `[lavadora industrial precio]`, `[secadora industrial precio]`, `"secadoras industriales precios"` (19) | сейчас /maquinas/…; после цен — /precios/. Только exact/phrase: в «lavadora industrial precio» первые 10 подсказок — Латинская Америка [11] |

### 3.3 ES · Search · Llave en mano / Franquicia

Запускать после ответа владельца о статусе «Franquicia Flander» (plan_no1.md, §11 №11) [F4].

| Группа | Ключи (частота) | Посадка |
|---|---|---|
| Montar lavandería | `"montar lavandería autoservicio"`, `"montar lavandería automática"` (8), `"abrir lavandería autoservicio"`, `"montar lavandería"` (18) | /franquicia/ |
| Maquinaria autoservicio | `"maquinaria lavandería autoservicio"` (18), `"lavadora industrial para autoservicio"` (16), `"maquinaria lavandería automática"` (15) | /sectores/lavanderia-autoservicio/ |
| Coste de montar | `"cuánto cuesta montar una lavandería"` (pequeña — 25, automática — 24, en España — 23), `"montar lavandería precio"` (21) | /guias/cuanto-cuesta-montar-una-lavanderia-autoservicio/ |
| Franquicia | `"franquicia lavandería autoservicio"`, `"franquicia lavandería precio"` (19), `"franquicia lavandería opiniones"` | /franquicia/ |
| Sin franquicia / llave en mano | `"lavandería autoservicio sin franquicia"`, `"montar lavandería autoservicio sin franquicia"` (9), `"lavandería llave en mano"` | /guias/montar-lavanderia-autoservicio-con-o-sin-franquicia/ |
| Rentabilidad | `"lavandería autoservicio rentabilidad"`, `"lavanderías autoservicio son rentables"` (8) | /franquicia/rentabilidad/ |

Тексты для этой кампании — без обещаний дохода; калькулятор на посадочной подписан как прикидка с допущениями (политика Misrepresentation) [17].

### 3.4 ES · Search · Nicho

Нишевые фразы в подсказках редки, поэтому ниши лучше работают как «lavadora industrial + ниша» в phrase, чем как SEO-хвосты [F1]. Посадки — национальные страницы /sectores/; гео задаётся таргетингом, а не городскими страницами [F4].

| Группа | Ключи (частота) | Посадка | Старт |
|---|---|---|---|
| Hoteles | `"lavadora industrial para hotel"`, `"lavadora y secadora industrial para hotel"` (11), `"lavadora industrial para hoteles precio"` (10) | /sectores/hoteles/ | сразу |
| Apartamentos turísticos | `"lavandería para apartamentos turísticos"`, `"lavandería para airbnb"` (4) | /sectores/apartamentos-turisticos/ | тест; следить за запросами услуги |
| Residencias de mayores | `"lavadora industrial residencia"`, `"lavadoras para residencias"` | /sectores/residencias-de-mayores/ | тест |
| Tintorerías | `"maquinaria tintorería"`, `"lavadora industrial tintorería"` | /sectores/tintorerias/ | сразу |
| Lavanderías industriales | `"maquinaria lavandería industrial"` (17) | /sectores/lavanderias-industriales/ | сразу |
| Restaurantes | `"lavadora industrial restaurante"`, `"lavandería para restaurantes"` | /sectores/restaurantes-y-catering/ | тест |
| Hostels y albergues | `"lavadora industrial hostel"`, `"lavadora industrial albergue"` | /sectores/hostels-y-albergues/ | тест (подсказок нет, оценка) |
| Mascotas | `"lavadora industrial para mascotas"` (15) | /sectores/veterinarias-y-peluquerias-caninas/ | тест: часть запросов может быть бытовой (оценка) |
| Hoteles · Valencia | `"lavadora industrial para hotel"` с гео Valencia | /sectores/hoteles/valencia/ (в индексе) | по желанию; другие города — только когда страницы откроются в индекс [F11] |

Ниши без подсказок (gimnasios, peluquerías, campings, clubes, hípicas и др.) на старте не запускать [20].

### 3.5 ES · Search · Competidores — на паузе

Google разрешает чужие марки как ключевые слова, ограничивая только текст объявления [21]. Но в Испании STS 320/2022 признала такую закупку нарушением прав на марку [22], а STS 94/2017 — допустимой для известной марки, если объявление предлагает альтернативу [23]. Запускать только после письменного мнения юриста, exact match, малым бюджетом и без чужой марки в тексте (оценка).

## 4. Тексты: черновики и правила

- Заголовки (до 30 символов, оценка по лимитам RSA): «Lavadoras industriales», «Secadoras industriales», «Maquinaria para lavandería», «Lavandería llave en mano», «Presupuesto en 3 preguntas», «Precio por WhatsApp», «3 años de garantía», «Envío en 24 h desde almacén» [F1, F9].
- Описания: «Dinos tu negocio y tus m²: te proponemos el equipo y el precio por WhatsApp.» Фразу о 17 прачечных Flander писать только как факт о сети («Gestionamos 17 lavanderías en Valencia»), не намекая, что в них стоят машины LamaLux, пока владелец не ответил на №32 [F8].
- Нельзя: чужие марки, «rentabilidad asegurada», «garantizado», цены и сроки, которых нет на посадочной [17].

## 5. Конверсии

| Действие (название в Ads) | Источник | Старт | Позже |
|---|---|---|---|
| `Lead - Quiz/Form (web)` — `generate_lead` после валидации | GTM + тег Ads + enhanced conversions по телефону (E.164, SHA-256, только при `ad_user_data = granted`) | **Primary** | secondary |
| `Lead - Recibido (offline)` — сообщение с Ref реально пришло | Google Sheet → Data Manager | Primary, когда будет объём | Primary |
| `Lead - Cualificado (offline)` — `qualify_lead` | CRM / Sheet | secondary | **Primary** при ≥15 за 30 дней |
| `Venta (offline)` — `close_convert_lead`, с суммой | offline | secondary | Primary для value-стратегий |
| `Llamada - Anuncio` | номер переадресации Google | Primary (минимальную длительность задать в аккаунте) | Primary |
| `Contacto - WhatsApp clic` | GTM, одно событие на клик | secondary | secondary |
| `Contacto - Llamada clic`, скачивание каталога | GTM | secondary | secondary |

Google советует ставить на один этап воронки: несколько этапов в одной целевой цене конверсии могут дублировать друг друга [8]. Источники: [24, 5, 4, 7, 15].

## 6. Полный список минус-слов по темам

Как применять (оценка): общий список на уровне аккаунта в фразовом соответствии; исключения — на уровне кампаний; первые 2 недели смотреть отчёт «Поисковые запросы» каждый день и дополнять. Основа: заметка по семантике и 101 строка NEG в keywords.csv [F1, F2], черновик минус-слов трека Ads [F1], проверка «ниша × город» [25, 26].

| # | Тема | Минус-слова | Осторожно |
|---|---|---|---|
| 1 | Человек ищет, где постирать | cerca de mí, cerca de mi, cerca, más cercana, mas cercana, abierta, abierto, horario, horarios, 24 horas cerca, reseñas, fotos, cómo funciona, como funciona, cómo usar, cómo lavar, hay que llevar detergente, detergente, cuánto tarda, cuanto tarda, edredón, edredones, nórdico, precio lavado, precio por kilo, cuánto cuesta lavar, tarifa lavado, que es, qué es [27] | «precio» в связке с «lavandería autoservicio» двусмысленно: минусовать только «precio lavado», «precio por kilo» |
| 2 | Названия сетей и прачечных (вне конкурентной кампании) | la colada, lavafresh, iwash, open wash, el koala, esma, clean master, 123 wash, bloomest, la wash, lavandería flander valencia | — |
| 3 | Марки производителей (до мнения юриста, оценка) | girbau, electrolux, speed queen, alliance, primus, ipso, miele, fagor, domus, danube, primer, unimac, grandimpianti, imesa | фразовое «lavadora industrial» иначе захватит «lavadora industrial girbau» и т.п. |
| 4 | Бытовая техника и розница | para casa, en casa, hogar, para el hogar, doméstica, domestica, carga superior, integrable, integrada, inox, gran capacidad, portátil, mini, para campo; samsung, bosch, balay, beko, whirlpool, indesit; mediamarkt, media markt, aliexpress, alibaba, amazon, leroy merlin, carrefour, el corte inglés, lidl, hipercor [12, 28] | НЕ минусовать: «casa rural» (B2B), «pequeña» («secadora industrial pequeña» — 26, малая профессиональная машина), «profesional», «semi industrial». LG: бытовой бренд, но LG Giant/Titan — профессиональные; решить отдельно |
| 5 | Другой товар | piezas, taller, platos, vajilla, lavavajillas, cocinar, de mano, manos, cabello, pelo, granos, café, cacao, alimentos, frutas, serigrafía, alfombras, zapatillas, tenis, pisos, autos, a vapor, arena, maquinaria amarilla, hidrolavadora, presión, ultrasonidos, vestidos de novia, vestidos de fiesta, ropa de bebé, perros y gatos, secadora para perros | «coches» не минусовать, если работает ниша «lavaderos de coches»; «uniforme» — осторожно, «ropa de trabajo» это B2B |
| 6 | Б/у (если владелец не продаёт б/у или демо) | segunda mano, 2 mano, de ocasión, ocasión, usada, usadas, usado, seminueva, antigua, wallapop, milanuncios [29] | самый частый модификатор: 126 фраз, сумма 429 [F2] |
| 7 | Постпродажа | reparación, reparar, avería, averías, error, código error, no centrifuga, no calienta, servicio técnico, recambios, repuestos, manual, manuales, instrucciones, despiece, diagrama, correa, banda, motor, placa, rodamientos, termostato, quemador | если появится /servicio-tecnico/ — вынести в отдельную кампанию |
| 8 | Покупка готового бизнеса | traspaso, en venta, se vende, venta de lavandería [30] | в SEO это инвесторский сигнал |
| 9 | Работа и обучение | empleo, ofertas de empleo, oferta de trabajo, trabajo, sueldo, salario, convenio, curso, cursos, formación, empleada, ilunion | «ropa de trabajo» — B2B, не минусовать целиком «trabajo» в нишевых группах (оценка) |
| 10 | Услуга прачечной вместо оборудования | servicio de lavandería, a domicilio, recogida, recogida y entrega, alquiler de ropa, lavandería industrial cerca, laundry empresas, elis [25, 26] | «lavandería para hoteles {ciudad}» и «lavandería industrial {ciudad}» — поиск услуги |
| 11 | Латинская Америка и португальский | méxico, mexico, chile, perú, peru, colombia, ecuador, guatemala, argentina, venezuela, mercado libre, mercadolibre, home depot, coppel, liverpool, sodimac, lavarropas, pesos, costo, quanto custa, franquia, preço [11] | плюс гео только Испания; «valor» — проверить по запросам, не минусовать вслепую |
| 12 | Прочий мусор | juguete, dibujo, miniatura, wikipedia | — |
| 13 | Аренда | alquiler (только если владелец не даёт renting или аренду) | конфликтует с будущей /financiacion/ |
| 14 | Созвучный бренд | lavalux — наблюдать, при нецелевых кликах минусовать (оценка) [31] | — |

**Не минусовать:** «opiniones» в инвесторских кампаниях («franquicia lavandería opiniones», «montar lavandería autoservicio opiniones» — интент инвестора); «lavanderías autoservicio opiniones» — только как точный минус [F1, F2].

**Расхождение источников:** черновик трека Ads ставит «fichas» в потребительские минус-слова, а семантика считает «con fichas» синонимом монетоприёмника («lavadora de monedas», «con fichas», «con tarjeta», «con qr») [F1, 32]. Решение (оценка): «fichas» не минусовать, смотреть поисковые запросы. По той же причине «camping» (в семантике — бытовой контекст) не минусовать, если будет нишевая группа кемпингов.

## 7. Первые 8 недель (оценка)

1. Неделя 0: всё из §1, кампании Marca, Producto и Tintorerías/Hoteles/Lavanderías industriales; общий минус-лист.
2. Недели 1–2: ежедневно отчёт по поисковым запросам, дополнение минус-слов; проверка, что `generate_lead` и звонки считаются один раз.
3. Со 2-й недели: менеджер раз в неделю отмечает статусы по Ref в таблице; загрузка через Data Manager [4].
4. Недели 2–4: Llave en mano / Franquicia (после ответа о статусе франшизы), тестовые ниши.
5. Недели 4–8: при ≥15 конверсиях за 30 дней — смена стратегии ставок; решить, переводить ли primary на `Lead - Cualificado`; PMax — только после этого, с brand exclusions, минус-словами и отключённым Final URL expansion [8].

## Источники

### Внешние источники

1. Google Ads, Updates to consent mode for traffic in EEA. <https://support.google.com/google-ads/answer/13695607?hl=en>
2. AEPD, Guía sobre el uso de las cookies (mayo 2024). <https://www.aepd.es/guias/guia-cookies.pdf>
3. Cloudflare Workers, pricing. <https://developers.cloudflare.com/workers/platform/pricing/>
4. Google Ads, Set up offline conversions using GCLID. <https://support.google.com/google-ads/answer/7012522?hl=en>
5. Google Ads API, Upload offline conversions. <https://developers.google.com/google-ads/api/docs/conversions/upload-offline>
6. Google Ads, Advertiser verification. <https://support.google.com/adspolicy/answer/9703665?hl=en>
7. GA4, recommended events. <https://developers.google.com/analytics/devguides/collection/ga4/reference/events?client_type=gtag>
8. Google Ads, Performance Max best practices for lead generation. <https://support.google.com/google-ads/answer/13775965?hl=en>
9. Google Ads, Demand Gen campaign performance guide. <https://support.google.com/google-ads/answer/16797388?hl=en>
10. Подсказки Google «rentadora industrial». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=rentadora+industrial>
11. Подсказки Google «lavadora industrial precio». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+precio>
12. Подсказки Google «lavadora industrial para». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+para>
13. LocaliQ, 2026 Search Advertising Benchmarks. <https://localiq.com/blog/search-advertising-benchmarks/>
14. Adwave, cost per click by industry (по сниппету). <https://adwave.com/resources/cost-per-click-by-industry>
15. Google Ads, Google forwarding number. <https://support.google.com/google-ads/answer/2382961?hl=en>
16. Google Ads, About message assets. <https://support.google.com/google-ads/answer/14888522?hl=en>
17. Google Ads, Misrepresentation policy. <https://support.google.com/adspolicy/answer/6020955?hl=en>
18. Подсказки Google «lamalux». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lamalux>
19. Google.es, «lavandería autoservicio flander valencia». <https://www.google.es/search?hl=es&gl=es&q=lavander%C3%ADa%20autoservicio%20flander%20valencia>
20. Подсказки Google «lavadora industrial para gimnasio» (пусто). <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+para+gimnasio>
21. Google Ads, Trademarks policy. <https://support.google.com/adspolicy/answer/6118?hl=en>
22. Legal Today, STS 320/2022 (24.06.2022). <https://www.legaltoday.com/practica-juridica/derecho-mercantil/mercantil/sancionada-empresa-por-incluir-la-marca-de-la-competencia-en-google-adwords-2022-06-24/>
23. ECIJA, STS 94/2017 (Orona vs Citylift). <https://www.ecija.com/actualidad-insights/sentencia-del-tribunal-supremo-uso-la-marca-competidor-servicio-adwords-google/>
24. Google Ads, About enhanced conversions for leads. <https://support.google.com/google-ads/answer/15713840?hl=en>
25. Подсказки Google «lavanderia para hoteles ». <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavanderia%20para%20hoteles%20>
26. Подсказки Google «lavanderia industrial madrid». <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavanderia%20industrial%20madrid>
27. Подсказки Google «lavanderia autoservicio». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavanderia+autoservicio>
28. MediaMarkt, lista «lavadora industrial». <https://www.mediamarkt.es/eu/list/lavadora-industrial>
29. Подсказки Google «secadora industrial segunda mano». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=secadora+industrial+segunda+mano>
30. Подсказки Google «lavanderia autoservicio traspaso». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavanderia+autoservicio+traspaso>
31. L'Express Franchise, Lavalux. <https://lexpress-franchise.com/es/franquicia/lavalux/>
32. Подсказки Google «lavadora de monedas». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+de+monedas>

### Файлы проекта (локальные, только чтение)

F1. `/Users/anatoliymikhaylow/lamalux/work/research/research_notes/LamaLux план лидерства в Испании/ (8 заметок)`
F2. `/Users/anatoliymikhaylow/lamalux/work/research/keywords.csv`
F3. `/Users/anatoliymikhaylow/lamalux/site/ (проверка 14.11.2026 ≈03:00: find index.html, sitemap.xml, robots.txt, llms.txt)`
F4. `/Users/anatoliymikhaylow/lamalux/work/research/plan_no1.md`
F5. `/Users/anatoliymikhaylow/lamalux/site/politica-de-cookies/index.html`
F6. `/Users/anatoliymikhaylow/lamalux/src/site/app.js`
F7. `/Users/anatoliymikhaylow/lamalux/src/build_site.py`
F8. `/Users/anatoliymikhaylow/lamalux/ВОПРОСЫ_КЛИЕНТУ.md`
F9. `/Users/anatoliymikhaylow/lamalux/README.md`
F10. `/Users/anatoliymikhaylow/lamalux/site/maquinas/{lavadoras-con-monedero,secadoras-industriales-a-gas,por-capacidad}/ и site/guias/{cuanto-cuesta-montar-una-lavanderia-autoservicio,montar-lavanderia-autoservicio-con-o-sin-franquicia,lavadora-industrial-nueva-o-de-segunda-mano,plan-de-negocio-lavanderia-autoservicio,lavadora-industrial-o-domestica}/`
F11. `/Users/anatoliymikhaylow/lamalux/site/sectores/{hoteles,apartamentos-turisticos,lavanderia-autoservicio}/{ciudad}/ (17 страниц)`
