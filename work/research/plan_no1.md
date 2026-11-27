# LamaLux: как стать №1 в Испании

**0.** 14.11.2026 · Метод: 8 исследовательских треков [F1] + сверка с текущим `site/` [F2]; доступа к Ahrefs и Keyword Planner не было, поэтому объёмов поиска и испанских CPC нет; цифры — со ссылкой на источник (§12), выводы и прикидки помечены «оценка». Сопутствующие файлы: [redirects.csv](redirects.csv) — карта 301 со старого lamalux.es [F3], [keywords.csv](keywords.csv) — карта запросов [F4].

**Главное.** На испанском рынке нет игрока, который одновременно показывает цену машины, финансирование, кейсы, наличие на складе и быстрый контакт. Производители продают через формы и дистрибьюторов, а сети прачечных продают «под ключ», без цен на отдельные машины (§2). LamaLux уже впереди по WhatsApp, открытому калькулятору, гарантии 3 года и отгрузке за 24 часа. Но сайт ещё не запущен, заявки нигде не сохраняются, а цен, финансирования и доказательств нет. Отсюда порядок: сначала запуск и измеримые лиды, потом цены, финансирование и кейсы, потом внешние упоминания.

## 1. Коротко: топ-10 действий

Порядок — по ожидаемому эффекту на позиции и на результат Google Ads. Усилие везде «оценка». Что уже сделано и что осталось нам — в §1а.

1. **Развернуть сайт на Cloudflare:** готовые `_redirects` и `_headers` уже в `site/`; добавить варианты без слэша, проверить redirects.csv curl-ом, сменить NS, подключить Search Console и Bing. *Мы + владелец (доступ к регистратору); 1–2 дня + до 24 ч на NS.* → §6
2. **Починить сбор лидов до первого евро в рекламе:** эндпоинт, Ref-код в тексте WhatsApp, сохранение gclid, `generate_lead` без дублей (7 ошибок в коде). *Мы; 2–3 дня.* → §5.3, §5.9
3. **Баннер cookies по AEPD и Consent Mode v2 до подключения GA4 и Ads;** Registro Mercantil в Aviso legal; юристу — новые Política de cookies и privacidad. *Мы + владелец + юрист; 2–3 дня.* → §6
4. **Цены «desde» и «cuota desde X €/mes»** на 21 карточке, в квизе и на /precios/. *Владелец даёт цены (№6), мы верстаем; 1–2 дня.* → §8
5. **Google Ads только Search** по [google_ads_plan.md](google_ads_plan.md): Marca, Producto, Llave en mano/Franquicia, Nicho; phrase/exact, минус-лист, offline-импорт статусов. *Мы, владелец размечает лиды; 3–5 дней + 4–8 недель обучения.* → §5
6. **Страница Financiación/Renting с реальным партнёром.** *Владелец (№7) + мы; зависит от партнёра.* → §8
7. **Доказательства:** /casos/ с реальными поставками, честная связь с сетью Flander, Google Business Profile; местные кейсы открывают индекс для 14 закрытых страниц «ниша × город». *Владелец (материалы) + мы; 2–4 недели.* → §7–§9
8. **Дотянуть страницы под частые запросы:** «12-13 kg» в карточке LX13, «automática» на /sectores/lavanderia-autoservicio/, «para empresas y negocios» на семействах; затем /precios/ и гид по маркам. *Мы; 1–2 дня.* → §3
9. **Реферальная программа:** условия, исключения по ст. 286 bis CP, код вместо передачи чужих контактов. *Владелец + юрист + мы; после решений.* → §10
10. **GEO и внешние каналы:** одно описание бренда во всех профилях + `sameAs`, Europages, «Barómetro Flander» на данных 17 прачечных, короткие видео. *Владелец + мы; постоянно.* → §4, §7

## 1а. Что уже сделано и что осталось сделать нам

Проверено по `site/` 14.11.2026 около 03:20, после обновления сайта соседней сессией [F2]. Пункты из списка «Сделано» в плане больше не считаются недостающими.

**Сделано**
- /sectores/: 21 ниша и 17 страниц «ниша × город» по правилам §9 (hoteles — 6 городов и 3 региона, apartamentos-turisticos — 5 городов, lavanderia-autoservicio — 3 города). В индексе только 3 валенсийские, остальные `noindex,follow` [F5].
- Белый список /zonas/ вместо общего флага: в индексе 40 страниц (страница раздела, 19 регионов, 20 городов), 135 — `noindex,follow` [F2].
- Посадки /maquinas/lavadoras-con-monedero/, /maquinas/secadoras-industriales-a-gas/, /maquinas/por-capacidad/ (блоки на 12, 15, 20, 25 и 30 кг) [F6].
- 5 новых гидов: cuánto cuesta montar, con o sin franquicia, nueva o de segunda mano, plan de negocio, industrial o doméstica [F6].
- /politica-de-cookies/ и дополнения в Política de privacidad: отзыв согласия, обязательность телефона, данные третьих лиц для рефералов, получатели, передачи за пределы ЕЭЗ [F7, F8].
- Предупреждение о cookies перед загрузкой Google Maps [F7].
- `site/_redirects` (36 правил, включая 301 /soluciones/ → /sectores/), `site/_headers` и `deploy/nginx-lamalux.conf` из redirects.csv [F9, F10, F11].
- sitemap.xml: 143 индексируемые страницы, все в sitemap, noindex-страниц в нём нет [F12].
- /programa-de-referidos/ (без сумм) и /franquicia/ с планировщиком «Dibuja tu lavandería» [F13, F14].

**Что осталось сделать нам**

До запуска:
1. Деплой на Cloudflare, DNS, www → корень, HTTPS. В `_redirects` добавить варианты без завершающего слэша (/prod/lavadora, /en и др.): Cloudflare сам их не нормализует. Прогнать все строки redirects.csv curl-ом [1, 2, F9].
2. HSTS в `_headers` (сейчас его нет), разгон с max-age=300 [3, F10].
3. Search Console (Domain property), Bing Webmaster Tools, ключ IndexNow [4, 5, 6].
4. 7 ошибок трекинга из §5.9 и эндпоинт Worker → Google Sheet с Ref-кодом и click ID [F15, F16].
5. Organization JSON-LD: `sameAs` и `parentOrganization` [F2].
6. Правки под спрос: «12-13 kg» на LX13, «automática» на /sectores/lavanderia-autoservicio/, «para empresas y negocios» на семействах [F4, F2].
7. Registro Mercantil в Aviso legal — как только владелец пришлёт данные [7, F17].

До Google Ads:
8. CMP с кнопками «Aceptar / Rechazar / Configurar» и Consent Mode v2, затем GTM, GA4 и теги Ads. В тот же день убрать из политики фразу «no usa cookies…», а с включением вебхука — «La web no guarda tus datos» [8, 9, F8].
9. Конверсионные действия (включая offline) до первых кликов; импорт через Data Manager [10, 11].
10. Кампании по google_ads_plan.md [F18]; проверить, что калькулятор на /franquicia/ явно подписан как прикидка с допущениями (подписи «Ejemplo…» уже есть) [12, F14].
11. Реферальная страница: условия, исключения, налоговый текст — после решений владельца и юриста (§10.5).

Потом:
12. /precios/ и /financiacion/ (после данных владельца), /casos/, /servicio-tecnico/, гид по маркам, /stock/, страница малой машины (§3.3, §8).
13. Местная фактура для 14 страниц «ниша × город» в noindex; фаза 2 через 3–6 месяцев (§9.6).
14. GEO: «Barómetro Flander», Europages, видео, единое описание бренда (§4.3, §7).
15. Core Web Vitals после подключения тегов [13].

## 2. Рынок и конкуренты

### 2.1 Производители и дилеры: ни один производитель не показывает цену машины

| Игрок | Что важно для LamaLux | Источник |
|---|---|---|
| Girbau | 6 отраслевых страниц; запчасти Horizon; курсы GUniversity. Лид-магнит — бесплатное персональное исследование (estudio personalizado) и платный аудит, до 75 % стоимости которого засчитывают при продолжении проекта. Фиксированной цены не называет, только после estudio de viabilidad; типичный набор в Испании — 3–4 стиральные и 2 сушильные. Телефона и WhatsApp на сайте нет | [14, 15, 16] |
| Electrolux Professional | 20+ отраслевых страниц; шоурум в Alcobendas только по записи, с демо и 3D-туром; концепт myLaundry «под ключ». По прачечным в Испании 1 кейс и список 2018 года. Гид оценивает прачечную в 30.000–80.000 € | [17, 18, 19, 20, 21] |
| Speed Queen (Alliance) | «Diseño de lavandería»: эскиз → план сетей → 3D → виртуальный «Expositor». Есть «Escuela de mantenimiento» и запчасти. В ES 1 кейс. Цифры о финансировании до 70 % — американские, в USD | [22, 23, 24, 25] |
| Miele Professional | Единственный производитель с публичным финансированием: Grenke, от 500 € + IVA, 12–84 месяца. Black Friday −20 % (дата окончания расходится: 04.12 и 05.12.2026). PDF-гид по субсидии RD 638/2026. Телефон в шапке | [26, 27, 28, 29] |
| Fagor / Onnera (Fagor, Danube, Domus, Primer) | Скачивание каталога; Onnera Laundry Academy — справочник за форму; «calculadora de eficiencia» Danube — форма из 3 шагов, результат присылают после контакта | [30, 31, 32, 33] |
| Primus / IPSO | Селектор продуктов, «Solicitar presupuesto», поиск дистрибьютора | [34, 35] |
| Hosteleria10 (онлайн-дилер, Мадрид) | Единственный из проверенных с ценами (без IVA) и WhatsApp; виджет отзывов 4,73/5 | [36, 37] |
| Lavatur (Getafe; с 12.2025 в датской группе) | Модель «Gestión»: машины без вложений клиента, выручка делится. по их данным 2.300 клиентов и 8.000 машин. Сервис с ответом менее чем за 24 ч, бесплатные номера 900 | [38, 39] |

**Ценовые якоря (без IVA).** Primer для самообслуживания: 13 кг — 8.480 €, 18 кг — 10.636 €, 22 кг — 11.648 €, 28 кг — 14.408 €; сушильные 13,5–27,5 кг — 4.060–6.620 € [36, 37]. Новый лот Electrolux из 3 стиральных и 2 сушильных — 24.500 € + IVA с монтажом и гарантией 2 года [40]. Б/у прачечные целиком — 19.490 € и 22.500 € + IVA [41, 42]. Бюджет открытия прачечной: 30.000–80.000 € по Electrolux [21], 30.000–120.000 € по Infoautónomos [43], 35.000–85.000 € без IVA в AI Overview Google [44].

### 2.2 Сети и франшизы: почти все без canon, то есть зарабатывают на оборудовании

| Сеть | Точек (заявлено) | Вход / пакет | Машины | Источник |
|---|---|---|---|---|
| La Wash (ME Group / Photo-Me) | более 450 (AEF 11.11.2026, сайт 13.02.2026); в других источниках >400 | от 39.555 €, без canon и royalties | марка не названа | [45, 46, 47, 48] |
| Speed Queen Licensed Stores | ≈450 в Испании (L'Express; Emprendedores, сниппет) против более 1.050 в карточке Franquicias Hoy | от 80.000 € (L'Express) или от 50.000 € (Franquicias Hoy) | Speed Queen | [49, 50, 51] |
| OpenBlue24h (Fersomatic) | более 200 в Испании и Португалии | пакет Alagón 75.876 € (было 101.168 €), от 973 €/мес; canon нет (агрегатор пишет 3.000 €) | Girbau | [52, 53, 54] |
| Bloomest (бывший Lavapiù) | >1.000 в Испании и Европе; 70 в Испании по Franquicias Hoy | renting GRENKE, окупаемость около 3 лет | только Miele | [55, 51] |
| Ecolaundry | более 200 | предодобренные кредиты Sabadell, Santander, BBVA | не названа | [56] |
| Open Wash | более 250 (Franquicias Hoy) или ≈80 (Franquicias al Día) | от 24.900 € | исторически Fagor | [51, 57] |
| Do Laundry | более 300 | от 8.900 € | — | [51] |
| Lavalux | 9 или 29 франчайзи (источники расходятся) | royalty 2,5 % | Girbau | [58, 59] |
| Mr Jeff (Валенсия) | 80 в Испании (сниппет) | canon 13.500 € | — | [60] |
| **Flander** (наша база) | 17 карточек Google «Lavandería Autoservicio Flander»: 16 в Валенсии и 1 в Torrent, 4,5★, 515 отзывов; по брифу точек 20; AI Overview перечисляет 13 адресов | на flander.es комплексное решение из 5 шагов, слова «franquicia» нет; контакт — форма и gmail | не названы; на фото в Google видны машины Electrolux | [F19, F20, 61, 62] |

Выводы (оценка):
- Сети без canon конкурируют с LamaLux за запросы «montar / abrir lavandería». Покупать машины LamaLux могут сети без привязки к производителю (La Wash, Ecolaundry, Do Laundry) и независимые владельцы. Speed Queen, Bloomest и OpenBlue для LamaLux закрыты.
- Сумма точек, заявленных только семью сетями, превышает 2.000, то есть больше, чем AEF насчитывает во всём секторе (§2.3). Похоже, сети считают всю поставленную базу оборудования.
- «Lavalux» созвучно «LamaLux». В Ads нужно следить за этим словом в поисковых запросах.

### 2.3 Размер рынка: официального счётчика нет, лучший ряд — AEF

| Конец года | Марок | Точек (собственные + франшизные) | Выручка | Источник |
|---|---|---|---|---|
| 2022 | 26 | 1.833 (279 + 1.554) | 231,1 млн € | [63] |
| 2023 | 26 | 1.976 (225 + 1.751) | 236,6 млн € | [64] |
| 2025 | 27 | 2.213 (204 + 2.009) | 291,2 млн € | [65] |

**Оговорка.** Это сектор «Lavanderías/Tintorerías» в отчёте AEF о франчайзинге: только франчайзинговые сети и вместе с химчистками. Это не число всех прачечных самообслуживания. Цифру 1.976 часто пересказывают как «1.976 lavanderías autoservicio» [66], и это неверно. Отчёта с данными за 2024 год AEF не выпускала [65].

- Рост по AEF (расчёт, оценка): точек +7,8 % за 2022→2023 и +12,0 % за 2023→2025 (около 5,8 % в год); выручка +23 % за 2023→2025.
- Другие оценки расходятся: Tormo — 23 сети и 1.637 точек [67]; L'Express — около 5.000 заведений всех типов, из них больше половины самообслуживание [48]; SomosBiz — рост от 200 почти до 2.000 за десятилетие [68]. Реальный парк самообслуживания — 2.000–3.000 точек (оценка, официального подтверждения нет).
- Компаний по CNAE 96.10 — 5.887, но туда входят химчистки и промышленные прачечные [69]. Отдельного открытого счётчика прачечных самообслуживания не найдено.
- Рынок услуг промышленных прачечных (аутсорс): 1.010 млн € в 2025 году (+4,7 %), из них отели 54 %, больницы и residencias 27 %, рестораны 11 %; прогноз +3–4 % в год [70]. Объём рынка оборудования по Испании в открытых источниках не найден.
- Чек клиента прачечной: стирка 10 кг — 4,5 €, сушка — 2 €, цикл — 6,5 € (OCU, 22.01.2026) [71].
- B2B-база: 17.007 открытых отелей и 1.956.981 место, 1.181 альберг, 1.127 кемпингов (INE, сентябрь 2026) [72]; 341.001 туристическая квартира (май 2026, −10,7 % за год) [73]; 412.109 мест в residencias (Imserso, начало 2025) [74]; 106–119 тыс. студенческих кроватей (JLL, Savills) [75, 76].
- Тренды: формат 24/7 с вендингом, удалённое управление, оплата картой и телефоном, модули на парковках, консолидация: La Wash вступила в AEF 11.11.2026, а число франчайзинговых сетей в целом сократилось на 6,5 % за 2023→2025 [52, 55, 77, 45, 65]. Лицензирование муниципальное; в Валенсии есть отдельные санитарные требования и «permiso de vertido» [78].

### 2.4 Матрица функций

Обозначения: ✔ есть, ~ частично, ✖ не найдено на проверенных страницах, ? не проверено. Для LamaLux: есть / в работе / нет (по `site/` на 14.11.2026).

| Функция | Girbau | Electrolux | Speed Queen | Miele | Hosteleria10 | Lavatur | Сети (OpenBlue, Bloomest) | **LamaLux** |
|---|---|---|---|---|---|---|---|---|
| Отраслевые страницы | ✔ 6 | ✔ 20+ | ✔ | ✔ | ~ | ✔ 6+ | — | **есть:** 21 ниша + 17 «ниша × город» (в индексе 3) |
| Цены на сайте | ✖ | ✖ | ✖ | ~ | ✔ | ✖ | ✔ пакет OpenBlue | **нет** |
| Финансирование с условиями | ~ | ✖ | ~ (данные США) | ✔ | ✖ | ✔ «Gestión» | ✔ 973 €/мес, GRENKE | **нет** |
| Кейсы с городом | ~ PDF 2014–2020 | ~ 1 + список 2018 | ~ 1 | ~ 3 референса | ✖ | ~ | ~ отзывы франчайзи | **нет** |
| Проект помещения / планировщик | ✔ estudio | ✔ VR-эскиз | ✔ 3D | ✔ 360PRO | ✖ | ✖ | ✔ в пакете | **в работе:** «Dibuja tu lavandería» на /franquicia/ |
| Открытый калькулятор окупаемости | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ (есть у агрегаторов) | **есть** |
| Квиз-подбор | ✖ | ~ сравнение | ✖ | ✖ | ~ фильтры | ✖ | ✖ | **есть** |
| WhatsApp | ✖ | ✖ | ✖ | ✖ | ✔ | ✖ | ✖ | **есть** |
| Склад и сроки поставки | ✖ | ✖ (только кухня) | ✖ | ✖ | ✖ | ✖ | ✖ | **есть:** 24 ч со склада |
| Конкретная гарантия | ✖ без условий | ✖ | ✖ без условий | ✖ | ? | ✖ | ~ OpenBlue: 3 года на детали Girbau | **есть:** 3 года + тест 48 ч |
| Сервис со сроком реакции | ~ | ~ пакеты без часов | ~ | ✔ 93–95 % ремонта с первого визита | ✖ | ✔ <24 ч | — | **в работе:** только гид по гарантии |
| Запчасти онлайн | ✔ | ✔ | ✔ | ✔ | ✔ | ✖ | — | **нет** |
| Шоурум / демо | ? | ✔ | ✖ | ✔ виртуальный | ✖ | ✖ | ✖ | **нет** |
| Обучение | ✔ | ~ | ✔ | ? | ✖ | ✖ | — | **нет** |
| B2B-кабинет | ~ | ✔ | ✔ | ? | ✔ | ✖ | — | **нет** |
| Гео-страницы | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | Bloomest: реальные точки | **есть:** 155 городов, в индексе 20 (белый список) |
| Гид по субсидиям | ~ FAQ | ✖ | ✖ | ✔ RD 638 | ✖ | ✖ | ✖ | **нет** |
| Публичная реферальная программа | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | **в работе:** страница есть, сумм и условий нет |
| Другие языки | ✔ 9 | ✔ | ✔ | ? | ✖ | ✖ | — | **нет** (каталог EN есть) |

Источники по столбцам: Girbau [14, 15]; Electrolux [17, 18, 79, 80, 81]; Speed Queen [22, 23, 82]; Miele [26, 27]; Hosteleria10 [36]; Lavatur [38, 39]; сети [52, 53, 55, 54]; LamaLux [F2, F20, F14, F13].

### 2.5 Что есть у нас и нет у них, и наоборот

**Только у LamaLux (или почти только):**
- WhatsApp, квиз и открытый калькулятор. WhatsApp из проверенных есть только у Hosteleria10; открытого калькулятора окупаемости нет ни у одного из 8 проверенных производителей [36, 15, 17, 30, 22, 34, 35, 26, 33].
- Конкретная гарантия 3 года, тест 48 ч, отгрузка за 24 ч со склада [F20]. У производителей условия гарантии зависят от модели, страны и канала покупки или выдаются через представителя [14, 82].
- Своя сеть из 17 прачечных в Валенсии как источник реальных цифр [F19]. Это сильнее блогов, которые сейчас цитирует AI (оценка, §4).

**У конкурентов есть, у нас нет:**
- Цены: Hosteleria10, пакет OpenBlue, пакеты lavanderiasinfranquicia (5 машин — 27.125 € + IVA) [36, 53, 83].
- Финансирование: Miele, Bloomest, Ecolaundry, Lavatur [27, 55, 56, 39].
- Кейсы, шоурум, сервис и запчасти, обучение, B2B-кабинет, другие языки (матрица выше).
- Известность: AI Mode и Bing не называют LamaLux среди поставщиков (§4.1).

## 3. Семантика

### 3.1 Метод

- 14.11.2026 сделано 1.945 запросов к публичным подсказкам Google (`hl=es&gl=es`). Получено 7.382 уникальные подсказки, после фильтров 3.949 фраз, в CSV вошло 2.015 строк [F1, 84].
- keywords.csv (мой подсчёт): 2.015 строк; приоритет A — 968, B — 602, C — 445. У 1.514 строк есть страница на сайте, 390 закрываются только предлагаемыми страницами, 101 — кандидаты в минус-слова, 12 — вне ассортимента [F4].
- Число в скобках у фраз ниже — в скольких списках подсказок фраза встретилась. **Это относительный сигнал частоты, а не объём поиска.** Перед запуском Ads все группы нужно прогнать через Keyword Planner.
- Колонка `existing_page` сверялась с сайтом в момент сбора. С тех пор появились /sectores/ и новые гиды.

### 3.2 Главные находки

1. **Покупатель ищет по ёмкости.** Стиральные: 20 кг — 74, 15 кг — 44, 12 кг — 29, 30 кг — 28. Ёмкости LamaLux встречаются редко: 16 и 22 кг — по 6, 35 и 45 кг — по 4. Сушильные: 20 кг — 45, 15 кг — 27, 25 кг — 18 [F4, 84].
2. **12 против 13 кг.** «12 kg» встречается в 29 списках, «13 kg» — единично, и на «13 kg» Google сам предлагает «12 kg precio» [85]. 12 кг производителя — это 13 кг LamaLux [F20]. Писать «12-13 kg» в карточке LX13 и в объявлениях; сейчас «12 kg» есть на /maquinas/por-capacidad/ и /sectores/hipicas/, но не в карточке LX13 [F2].
3. **20 кг — главный запрос, а такой модели нет.** Уже закрыто страницей /maquinas/por-capacidad/ с блоками «¿Buscas una lavadora industrial de 20 kg?» [F6].
4. **Segunda mano — самый частый модификатор:** 126 фраз, суммарно 429; «secadora industrial segunda mano» (26) [86]. В Ads это минус-слово, если б/у не продаётся; в SEO гид «nueva o de segunda mano» уже сделан [F6].
5. **Монетоприёмник (coin-op):** 108 фраз, «lavadora monedas precio» (19); посадка /maquinas/lavadoras-con-monedero/ уже сделана [87, F6].
6. **«Automática» — синоним autoservicio:** «cuánto cuesta montar una lavandería automática» (24), «maquinaria lavandería automática» (15) [88]. На /sectores/lavanderia-autoservicio/ этого слова нет [F2].
7. **Стоимость открытия — самые частые вопросы:** «cuánto cuesta montar una lavandería pequeña» (25), «… automática» (24), «… en España» (23) [89]. Гид /guias/cuanto-cuesta-montar-una-lavanderia-autoservicio/ уже сделан [F6]; реальный бюджет точки Flander сделает его сильнее (§11).
8. **Латиноамериканский шум.** 317 подсказок с явными признаками ЛатАм (mexico — 110, chile — 50 и т.д.). По «lavadora industrial precio» первые 10 подсказок — Перу, Эквадор, Колумбия, Аргентина, а «precio españa» только 11-я [90]. AI Overview на «precio lavadora industrial 20 kg» ответил про Мексику в MXN [91].
9. **Бытовой интент:** «secadora industrial para casa» (39), «lavadora industrial para el hogar» (34); MediaMarkt называет «lavadora industrial» бытовые машины большой загрузки [F4, 92].
10. **Ниши.** Подсказок нет для gimnasio, residencia de mayores, mopas, caballos, spa, comunidad de vecinos, camping [93]. Есть для hotel, mascotas, airbnb/apartamentos, casa rural, restaurantes, peluquería, hospitales, tintorería [94]. Ниши лучше работают в Ads («lavadora industrial» + ниша), чем в SEO-хвостах (оценка).
11. **Бренд:** испанского спроса на «lamalux» в подсказках нет [95].
12. **Региональные языки:** «rentadora industrial» (с girbau), «bugaderia industrial»; баскские и галисийские варианты пусты [96].

### 3.3 Каких страниц не хватает

Сверено с `site/` 14.11.2026 около 03:20 [F2]. **Уже сделаны** из прежнего списка: /maquinas/lavadoras-con-monedero/, /maquinas/secadoras-industriales-a-gas/, /maquinas/por-capacidad/ (вместо отдельных страниц на 15, 20, 25 и 30 кг) и гиды cuanto-cuesta-montar-una-lavanderia-autoservicio, montar-lavanderia-autoservicio-con-o-sin-franquicia, lavadora-industrial-nueva-o-de-segunda-mano, plan-de-negocio-lavanderia-autoservicio, lavadora-industrial-o-domestica [F6]. Они закрывают кластеры монетоприёмника (сумма 237), газовых сушилок (96), стоимости открытия (208), segunda mano (429) и ёмкости [F4]. Ниже — только то, чего на сайте нет.

| # | URL (предложение) | Главный запрос | Интент | Приоритет | Почему / что нужно от владельца |
|---|---|---|---|---|---|
| 1 | /precios/ | lavadora industrial precio, secadora industrial precios | транзакционный | **A** после цен | 33 фразы, сумма 131 («secadora industrial precios» — 31) [F4]. Нужны цены «desde» (№6). Конкуренты дают вилки [97] |
| 2 | /financiacion/ | lavadoras industriales renting, alquiler maquinaria lavandería | транзакционный | **A**, если есть партнёр | 29 фраз, сумма 53 [F4]; «renting» упоминается только в гиде «con o sin franquicia» [F2]. Нужен ответ на №7 |
| 3 | /maquinas/lavadoras-profesionales/ | lavadora profesional precio, lavadora semi industrial, secadora industrial pequeña | коммерческий | **A** при малой машине, иначе B | 74 фразы, сумма 191 [F4, 98]. Нужна 5-я категория (№19) |
| 4 | /guias/marcas-de-lavadoras-industriales/ | marcas / fabricantes de lavadoras industriales en España | коммерческий | B | 26 общих + 115 брендовых фраз [F4, 99]; AI Overview на «mejores marcas» отвечает про бытовые машины [100]. Нужна позиция «fabrica или vende» (§11) |
| 5 | /servicio-tecnico/ (+ recambios) | servicio técnico, reparación, repuestos lavadoras industriales | постпродажа | C в SEO, минус в Ads | 127 фраз, но низкая частота [F4]; есть только гид garantia-y-servicio-tecnico. Нужна сеть техников (№13) |
| 6 | /lavanderia-llave-en-mano/ | lavandería llave en mano | коммерческий | B | сумма 3 [F4]; частично закрывают /franquicia/ и гид «con o sin franquicia». Отдельная страница — только если есть отдельное предложение «под ключ без франшизы» (оценка) |
| 7 | блок «secadora industrial con bomba de calor» | secadora industrial con bomba de calor | коммерческий | B, если есть в линейке | сумма 23 [F4]; новый вопрос (§11) |

Доработки существующих страниц (ещё не сделаны): на /sectores/lavanderia-autoservicio/ добавить «maquinaria lavandería autoservicio / automática»; на семейства — «para empresas y negocios» («lavadora industrial para empresas» — 28, сейчас на семействах 0 упоминаний); на LX13 — «12-13 kg» [F4, F2].

## 4. GEO / ИИ-поиск

### 4.1 Что показали AI-ответы (снимок одного дня, 14.11.2026)

Метод: 17 запросов в Google.es без логина (headless-браузер), 1 запрос в AI Mode, 1 в Bing [F1]. AI Overview появился на 9 из 16 обычных запросов. Цитирует блоги сетей (Bloomest, La Wash, Ecolaundry, Lavalux, I Wanna Wash), франчайзинговые медиа (L'Express, General de Franquicias, Franquicias Hoy), производителей (Electrolux, Girbau, Fagor, Domus, Primer), дилеров (Hosteleria10, Equipo H, Tecnovex, Lavatur), а также TikTok и YouTube [44, 101, 102, 103, 104].

| Запрос | AI-ответ | Что сказал / кого цитирует | LamaLux | Источник |
|---|---|---|---|---|
| ¿cuánto cuesta montar una lavandería autoservicio? | есть | 35.000–85.000 € без IVA, до 150.000 €; MRA Hostelería, TikTok @melashgarcia, Bloomest, La Wash | нет | [44] |
| cuántas lavadoras necesita una lavandería autoservicio | есть | 3–5 стиральных, чаще всего 4 стиральные и 2–3 сушильные на 40–70 м²; главный источник — lavanderiasinfranquicia.es (страница от 10.11.2026) | нет | [102] |
| rentabilidad lavandería autoservicio | есть | 50.000–150.000 €, 3.000–12.000 €/мес, окупаемость 3–6 лет; I Wanna Wash, iwashlaundry, TikTok, YouTube | нет | [103] |
| franquicia lavandería autoservicio | есть | 30.000–80.000 €; La Wash, Speed Queen (более 1.050 точек), Ecolaundry, Lavalux | нет | [101] |
| maquinaria lavandería autoservicio llave en mano | есть | марки Domus, Electrolux, Fagor, Girbau; дилеры Equipo H, Tecnovex | нет | [104] |
| mejores marcas de lavadoras industriales | есть, но про бытовые (Miele, Bosch, LG) | ошибка интента | нет | [100] |
| precio lavadora industrial 20 kg | есть, но про Мексику | ошибка гео | нет | [91] |
| lavadoras industriales Valencia | нет | топ-10: acybel, acynova, hosteleria10, empresite, milanuncios и др. | нет ни lamalux.es, ни flander.es | [105] |
| lavadora industrial para hotel | нет | electrolux, hosteleria10, expomaquinaria, girbau, domuslaundry, TikTok SERFAC | нет | [106] |
| AI Mode: «mejores proveedores … España» | — | Girbau, Fagor, Domus, Primer, Lavatur, Electrolux; источник lavatur.com (+7) | не упомянут | [107] |
| Bing: «mejores proveedores … España» | генеративный блок | La Rosa Blanca, Tecnitramo, затем список из Europages | не упомянут | [108] |

- **Бренд.** По «lamalux lavadoras industriales» AI Overview называет LamaLux маркой, которая проектирует и производит машины, и берёт ёмкости 13–27 кг из Instagram @lamalux_oficial, а сайт и llms.txt говорят о 13–45 кг [109, F21]. В JSON-LD сайта нет `sameAs` [F2]. flander.es не ссылается на LamaLux [61].
- **Не удалось проверить:** Perplexity (ответ 403), ChatGPT (не запускали из-за логина, антибота и нехватки памяти), Copilot Search (не отрисовался) [F1].

### 4.2 Что реально влияет на цитирование

- **Google:** особых требований для AI Overviews и AI Mode нет — страница должна быть в индексе и пригодна для сниппета; система сама делает несколько связанных поисков по подтемам (fan-out) [110]. Гайд мая 2026: главный фактор — оригинальный контент из собственного опыта (non-commodity); llms.txt, chunking и спецразметка не нужны; не создавать контент под каждую вариацию запроса (scaled content abuse); помогают Business Profile и Merchant Center; мерить в отчёте Generative AI performance в Search Console [111, 112].
- **llms.txt — оговорка.** Google Search его не использует [111], но Lighthouse 13.3 (07.05.2026) добавил аудит llms.txt — сигналы внутри Google противоречат друг другу [113, 112]. По Ahrefs (137.210 доменов) 97 % файлов llms.txt не получили ни одного запроса в мае 2026 [114]. Вывод: файл оставить (он уже обновлён под /sectores/ и /franquicia/ [F21]), но эффекта не ждать.
- **Упоминания сильнее ссылок:** корреляция с видимостью в AI Overviews — 0,664 у упоминаний бренда против 0,218 у числа бэклинков; бренды из нижней половины по упоминаниям в AI-ответах практически не видны [115].
- **Цитируют не только топ-10:** в марте 2026 из топ-10 взято 37,9 % URL, с позиций 11–100 — 31,2 %, дальше 100-й — 31,0 %; в июле 2025 из выдачи было около 76 % [116].
- **Цифры и источники в тексте:** в исследовании GEO (KDD 2024) цитаты, ссылки на источники и статистика дали +30–40 % видимости в ответе, а набивка ключами — хуже исходного уровня [117].
- **Bing (27.02.2026):** формулировать факты прямо, называть сущности одинаково, одна тема на URL; новые нарушения — Artificially Engineered Language и Prompt Injection; в Bing Webmaster Tools есть отчёт AI Performance [118].
- **Краулеры:** сайт, закрытый для OAI-SearchBot, не показывается в ответах ChatGPT search; PerplexityBot нужен для ссылок в Perplexity [119, 120]. robots.txt нового сайта их уже пускает [F2].

### 4.3 Что делать

| # | Действие | Зачем | Кто | Источник |
|---|---|---|---|---|
| 1 | Search Console и Bing Webmaster Tools; проверить индексацию гидов и /sectores/ | без индекса цитирования нет | мы | [110, 118] |
| 2 | «Barómetro Flander» раз в полгода: медианы по 17 прачечным (цена стирки и сушки, циклы на машину в день, доля сушки, кВт·ч и литры на цикл, доли оплаты QR/картой, сезонность) с методикой и датой | свои цифры вместо вилок франчайзеров, которые AI цитирует сейчас | владелец (данные) + мы | [111, 117, 103] |
| 3 | Страницы с испанскими цифрами там, где AI ошибается: цены 13/16/22/27 кг в Испании; сравнение марок | закрыть пробелы интента и гео | мы + цены владельца | [91, 100] |
| 4 | Одно описание во всех профилях (сайт, Instagram, TikTok, Facebook, GBP, Europages, LinkedIn): «LamaLux — marca de Lavanderías Industriales Flander S.L. (Valencia); lavadoras soft mount 13–45 kg, secadoras 13–33 kg; 21 modelos; 3 años de garantía». Решить «fabrica» или «vende». В Organization добавить `sameAs` и `parentOrganization` | AI собирает факты о бренде из соцсетей | владелец + мы | [109, 118] |
| 5 | Публично связать LamaLux и Flander: блок на flander.es и страница о сети на lamalux.es. Фразу «máquinas LamaLux en lavanderías Flander» — только после ответа на №32 | сигнал доверия для людей и AI | владелец | [F19, 61] |
| 6 | Упоминания там, где AI уже берёт ответы: L'Express, General de Franquicias, Franquicias Hoy, Emprendedores, Infoautónomos, YouTube/TikTok-авторы, Europages. Только настоящие, Google предостерегает от неаутентичных | упоминания — сильнейший коррелят | мы + владелец | [115, 101, 108, 111] |
| 7 | Короткие видео «desglose real» из прачечных | AI цитирует TikTok и YouTube по «cuánto cuesta» и «rentabilidad» | владелец | [44, 103] |
| 8 | Wikidata — только после публикаций в СМИ и реестрах | для элемента нужны серьёзные публичные источники | потом | [121] |
| 9 | Не плодить города и вариации ради AI (§9) | scaled content abuse | мы | [111] |

## 5. Google Ads

Подробный план кампаний (группы объявлений, ключи, посадки, ставки на старте, полный список минус-слов) — в отдельном файле [google_ads_plan.md](google_ads_plan.md) [F18].

### 5.1 Структура: на старте только Search

| Кампания | Ключи (примеры) | Посадка | Когда |
|---|---|---|---|
| ES · Search · Marca | lamalux, lamalux lavadoras, flander | главная, /sobre-lamalux/ | сразу |
| ES · Search · Producto | lavadora industrial, secadora industrial, secadora industrial a gas, lavadora industrial 20 kg, lavadora de monedas, lavadora industrial para empresas, lavadora industrial precio | /maquinas/lavadoras-industriales/, /maquinas/secadoras-industriales/, /maquinas/secadoras-industriales-a-gas/, /maquinas/por-capacidad/, /maquinas/lavadoras-con-monedero/, карточки моделей | сразу; ценовые — после цен |
| ES · Search · Llave en mano / Franquicia | montar lavandería autoservicio, cuánto cuesta montar una lavandería, franquicia lavandería autoservicio, lavandería llave en mano | /franquicia/, /guias/cuanto-cuesta-montar-una-lavanderia-autoservicio/ | после ответа о статусе «франшизы Flander» |
| ES · Search · Nicho | lavadora industrial para hotel, maquinaria lavandería autoservicio / automática, lavadoras para residencias, maquinaria tintorería | /sectores/{nicho}/ | после индексации /sectores/ |
| ES · Search · Competidores | — | — | только после юриста (§5.8) |
| PMax, Demand Gen, YouTube | — | — | не на старте |

- **Почему не PMax и Demand Gen.** Для value-стратегий Google ориентирует на ≥15 конверсий за 30 дней на целевом действии; в PMax сразу нужны brand exclusions, минус-слова и отключённый Final URL expansion [122]. Demand Gen требует дневной бюджет не меньше 10× tCPA и от 50 конверсий [123]: при tCPA 60 € это около 18.000 € в месяц (оценка). Customer Match для таргетинга доступен после 90 дней истории и лайфтайм-расходов больше 50.000 USD, до этого только наблюдение и исключения [124].
- **Гео:** вся Испания с опцией «Presence» (Google советует её при лидах из-за пределов зоны) [122]. Канары, Балеары, Сеута и Мелилья — по ответу на №11. Валенсия — кандидат на отдельную корректировку после первых данных (оценка).
- **Расписание:** Search 24/7; call assets — только в часы, когда отвечают (№5).
- **Соответствие (оценка):** на старте phrase и exact; broad — только со Smart Bidding и накопленными конверсиями; отчёт по поисковым запросам смотреть ежедневно.
- **Тексты:** без чужих марок, без «rentabilidad asegurada», без цен и сроков, которых нет на посадочной (политика Misrepresentation) [12]. Черновики заголовков: «Lavadoras industriales», «Lavandería llave en mano», «Presupuesto en 3 preguntas», «Precio por WhatsApp».

### 5.2 Конверсии: primary и secondary

| Действие | Источник | Старт | Позже |
|---|---|---|---|
| Lead — квиз или форма отправлены (`generate_lead` после валидации) | GTM + тег Ads + enhanced conversions по телефону | **Primary** | secondary, когда пойдёт offline-импорт |
| Lead recibido (сообщение с Ref реально пришло) | Google Sheet → Data Manager | Primary, когда будет объём | Primary |
| Lead cualificado (`qualify_lead`) | CRM / Sheet | secondary | **Primary** при ≥15 за 30 дней |
| Venta (`close_convert_lead`, с суммой) | offline | secondary | Primary для value-стратегий |
| Звонок из объявления | номер переадресации Google | Primary (задать минимальную длительность) | Primary |
| Клик WhatsApp (`contact_whatsapp`, одно событие на клик) | GTM | secondary | secondary |
| Клик tel: (`contact_call`), mailto, скачивание каталога | GTM | secondary | secondary |

Google советует ставить на один этап воронки: несколько этапов в одной tCPA могут дублировать друг друга [122]. Названия событий — по рекомендованным событиям GA4 (`generate_lead`, `qualify_lead`, `close_convert_lead`; при `value` обязателен `currency`) [125]. Конверсии из GA4 не импортировать в Ads как primary, чтобы не было двойного счёта (оценка).

### 5.3 WhatsApp-лиды: Ref-код и вебхук

1. Квиз, форма и каждая кнопка WhatsApp создают короткий `Ref` (например, LX-7K3P) и добавляют его в готовый текст `wa.me`.
2. Тот же `Ref` вместе с gclid/gbraid/wbraid, utm_*, страницей, способом связи и состоянием согласия уходит POST-запросом на эндпоинт. Вариант: Cloudflare Worker (бесплатно 100.000 запросов в день) [126] → строка в Google Sheet и уведомление менеджеру. Защита: проверка Origin, honeypot, ограничение частоты; Google сам советует серверную валидацию лид-форм [122].
3. Менеджер в WhatsApp Business отмечает статус по `Ref`: recibido / cualificado / venta.
4. Data Manager забирает Sheet: файловые источники при каждом запуске импортируют последние 90 дней [10]. С 15.06.2026 новые интеграции offline-импорта и EC for leads делаются только через Data Manager API [11]. Альтернатива Sheet — HubSpot, он тоже есть среди источников [10].
5. Enhanced conversions for leads — по телефону в формате E.164 с хешированием SHA-256 и только при `ad_user_data = granted` [127, 11, 128]. Email квиз не собирает, поэтому EC работает только по телефону.
6. Конверсионные действия создать до первых кликов; загружать данные не раньше чем через 4–6 ч после создания; click ID хранить по местным правилам о cookie [10].

Ограничение (оценка): пользователь может стереть Ref из сообщения, покрытие будет неполным. Message assets (кнопка WhatsApp прямо в объявлении) — бета, требует верификации рекламодателя; доступность в Испании на iOS официально не подтверждена [129].

### 5.4 Consent Mode v2 и CMP

- Для ЕЭЗ Google требует собирать согласие по EU User Consent Policy и передавать `ad_user_data` и `ad_personalization` вместе с `ad_storage` и `analytics_storage` [9, 130].
- «Google-certified CMP» на базе TCF обязателен для издателей (AdSense, Ad Manager, AdMob), а не для рекламодателя [131]. Рекламодатель может взять любой CMP; партнёр программы Google упрощает настройку [132].
- Баннер по AEPD: «Rechazar» на первом слое, одновременно с «Aceptar», на том же уровне и так же заметно; продолжение навигации — не согласие; отозвать согласие так же просто, как дать [8].
- **Basic или Advanced — треки расходятся.** Трек Ads советует Advanced: теги грузятся сразу с denied и шлют cookieless-пинги, модель строится под конкретного рекламодателя; юридическую сторону проверить у юриста. Трек запуска советует Basic: до согласия в Google не уходит ничего, это прямо совместимо с позицией AEPD, а cookieless-пинги в гиде AEPD не разобраны [128, 133, 8]. Рекомендация (оценка): начать с Basic и перейти на Advanced только с письменного «да» юриста.
- Изменение 15.06.2026 (по блогам CMP-вендоров, документа Google нет): передачу данных GA4 в Ads теперь контролирует `ad_storage`; трактовки расходятся [134, 135].
- Тарифы CMP (ноябрь 2026): CookieYes Free — скан 100 страниц и 5.000 просмотров в месяц, Basic — 9 €/мес и скан 600 страниц [136]; Cookiebot Free — до 50 подстраниц, для 50–349 страниц — 30 €/мес [137]; CookieHub Free — 1.000 сессий, при превышении баннер перестаёт показываться [138]. На сайте 273 страницы [F2], поэтому реалистичен CookieYes Basic (оценка).

### 5.5 CPC и бюджет: надёжных испанских CPC не найдено

- **Открытых проверяемых CPC по Испании для «lavadora industrial», «secadora industrial», «franquicia lavandería», «maquinaria lavandería» не найдено.** Испанская статистика Statista закрыта пейволом [139]. Реальные цифры даст только Keyword Planner в аккаунте клиента.
- Единственный свежий бенчмарк — LocaliQ/WordStream 2026: Industrial & Commercial — CPC 5,87 $, CTR 6,57 %, CPL 75,19 $, CR 8,20 % [140]. По пересказу Adwave выборка американская [141]. Переносить эти цифры на Испанию нельзя.

Сценарии (оценка; CPC 1 / 2,5 / 5 € — произвольная сетка, CR 4 % и 8 %):

| Бюджет в месяц | CPC | Клики | Лиды при CR 4 % | Лиды при CR 8 % | Цена лида при 4 % / 8 % |
|---|---|---|---|---|---|
| 1.500 € | 1,0 € | 1.500 | 60 | 120 | 25 € / 12,5 € |
| 1.500 € | 2,5 € | 600 | 24 | 48 | 62,5 € / 31,25 € |
| 1.500 € | 5,0 € | 300 | 12 | 24 | 125 € / 62,5 € |
| 3.000 € | 2,5 € | 1.200 | 48 | 96 | 62,5 € / 31,25 € |

Вывод (оценка): окупаемость определит доля квалифицированных лидов, поэтому offline-импорт `qualify_lead` важнее, чем снижение CPC.

### 5.6 Минус-слова: сводка

Кандидаты собраны по подсказкам; в keywords.csv 101 строка с пометкой NEG [F4]. Финальный список — по отчёту «Поисковые запросы» через 1–2 недели работы.

| Группа | Примеры | Не минусовать |
|---|---|---|
| Человек ищет, где постирать | cerca de mí, más cercana, abierta, horario, reseñas, fotos, cómo funciona, detergente, edredón, precio lavado; названия сетей (кроме конкурентной кампании) [142] | «opiniones»: «franquicia lavandería opiniones» — это инвестор |
| Бытовая техника | para casa, hogar, en casa, doméstica, carga superior, integrable, gran capacidad; бытовые бренды без «industrial»; MediaMarkt, Amazon, Leroy Merlin [94] | «casa rural» (B2B); профессиональные LG Giant/Titan — решить отдельно |
| Другой товар | piezas (28), platos, vajilla, de mano, cabello, granos, café, alfombras, zapatillas, pisos, coches, hidrolavadora [94] | — |
| Б/у | segunda mano, usada, ocasión, wallapop, milanuncios [86] | всё, если владелец продаёт б/у или демо |
| Постпродажа | reparación, repuestos, recambios, servicio técnico, manual, error, no centrifuga | вынести в отдельную кампанию, если появится /servicio-tecnico/ |
| Покупка готового бизнеса | traspaso, en venta, se vende [143] | в SEO это инвесторский сигнал |
| Работа и курсы | empleo, trabajo, sueldo, curso, ilunion | «ropa de trabajo» (B2B) |
| Услуга прачечной вместо оборудования | servicio de lavandería, recogida, a domicilio, lavandería industrial cerca, convenio [144, 145] | — |
| Латинская Америка и португальский | México, Perú, Colombia, Chile, Argentina, Mercado Libre, Home Depot, lavarropas, pesos, costo, quanto custa, franquia + гео только Испания [90] | — |
| Созвучный бренд | lavalux — наблюдать, при нецелевых кликах минусовать (оценка) [58] | — |

### 5.7 Quality Score и посадочные

- Quality Score от 1 до 10 — диагностика из ожидаемого CTR, релевантности объявления и качества посадочной; в аукционе он напрямую не участвует [146]. Ad Rank зависит от ставки, качества, порогов, контекста поиска и ассетов [147]. У хорошей посадочной текст совпадает с поисковым запросом [148].
- Что нужно (оценка на основе политик Google):
  - одна группа объявлений — одна посадочная: ниша → /sectores/{nicho}/, модель → карточка модели;
  - реквизиты и фраза «LamaLux es una marca de Lavanderías Industriales Flander S.L.» рядом с CTA;
  - калькулятор на /franquicia/ подписать как «estimación orientativa» с видимыми допущениями: политика Misrepresentation запрещает заманивать маловероятным результатом и требует раскрывать полную стоимость [12];
  - цены и сроки из объявлений должны быть на посадочной [12];
  - верификация рекламодателя по документам Flander S.L.; имя видно в Ads Transparency Center, смена юрлица в платёжном профиле запускает повторную проверку [149];
  - /zonas/ не использовать как посадочные.
- Скорость: после GTM и CMP перепроверить LCP ≤ 2,5 с, INP ≤ 200 мс, CLS ≤ 0,1 [13].

### 5.8 Чужие марки: юридический риск в Испании

- Google не ограничивает чужие марки как ключевые слова; ограничения касаются текста объявления; реселлеры и информационные сайты могут упоминать марку и в тексте [150].
- **STS 320/2022 (20.04.2022):** Верховный суд подтвердил нарушение прав на марку: сеть стоматологических клиник купила марку конкурента как ключевое слово. Ущерб посчитали по обороту всех услуг, которые рекламировались с этой маркой, а не только по продажам из объявлений [151].
- **STS 94/2017 (Orona против Citylift):** использование известной марки конкурента как ключа признано допустимым, потому что объявление предлагает альтернативу [152].
- Вывод (оценка): кампанию «Competidores» запускать только после письменного мнения юриста по марочному праву, только exact match, малым бюджетом и без чужой марки в тексте. Исключение для реселлеров работает, только если LamaLux официально продаёт запчасти или технику этой марки (новый вопрос).

### 5.9 Ошибки трекинга в текущем коде

Проверено по исходникам 14.11.2026; код не правился.

| # | Ошибка | Где | Почему плохо | Как исправить |
|---|---|---|---|---|
| 1 | `generate_lead` срабатывает при открытии WhatsApp или почты, до отправки сообщения | app.js, стр. 213–214 и 288 [F15] | «конверсия» ещё не лид | считать её «Lead — квиз/форма», реальный лид — offline «Lead recibido» по Ref |
| 2 | Двойные события: `data-ev` (wa_hero и т.д.) плюс глобальный `contact_whatsapp` на каждый клик по wa.me | app.js, стр. 12–17 [F15] | двойной счёт | одно событие `contact_whatsapp` с параметром `cta_location` |
| 3 | `quiz_submit`, `lead_whatsapp`, `lead_email` висят на кнопках и срабатывают даже при ошибке валидации | index.html, стр. 205–206; _foot.html, стр. 74 [F22, F23] | ложные конверсии | не использовать как конверсии или убрать |
| 4 | Вариант квиза «Llamada» тоже открывает WhatsApp («Prefiero que me llaméis») | app.js, стр. 249–297 [F15] | лид на звонок теряется, если сообщение не отправлено | писать лид на эндпоинт до открытия WhatsApp |
| 5 | Лид нигде не сохраняется: `LEAD_ENDPOINT = ""`; в данных нет gclid/gbraid/wbraid, UTM, ID лида и согласия | build_site.py, стр. 36; app.js, стр. 195–199 [F16, F15] | нет offline-импорта | Worker + Sheet (§5.3) |
| 6 | Ссылки tel: и mailto в подвале без `data-ev`, глобального обработчика tel: нет | _foot.html, стр. 6 [F23] | звонки с сайта не видны | глобальные `contact_call` и `contact_email` |
| 7 | Политика конфиденциальности: «Esta web no usa cookies de analítica ni de publicidad» | build_site.py; /politica-de-privacidad/ [F16, F8] | станет неправдой с GA4 и Ads | переписать в день подключения (§6) |

## 6. Чек-лист запуска

Статус — по проверке `site/` (около 03:20) и старого сервера 14.11.2026 [F2, F1].

| Пункт | Что сделать | Ответственный | Статус сейчас | Источник |
|---|---|---|---|---|
| Хостинг | Cloudflare (Workers Static Assets или Pages): бесплатно, запросы к статике бесплатны и без лимита, 20.000 файлов, 25 MiB на файл, `_redirects` и `_headers` из папки. Vercel Hobby — только для личного некоммерческого использования; GitHub Pages не предназначен для онлайн-бизнеса; Netlify Free ставит сайт на паузу при исчерпании кредитов | мы | не развёрнут; `site/` — 608 файлов, 76 МБ, самый большой PDF 9,6 МБ — в лимитах | [153, 154, 155, 156, 157, 158, 159, F2] |
| DNS | за 24–48 ч снизить TTL A-записи до 300 с; добавить зону в Cloudflare и вручную сверить записи (автоскан может найти не все записи); DNSSEC выключить до смены NS; сменить NS у регистратора; старый droplet не гасить минимум 48 ч | вместе: доступ к регистратору — владелец | A 64.227.121.81 (DigitalOcean), TTL ≈3600 с, www не резолвится, MX нет, DNSSEC выключен; регистратор, вероятно, Gandi (оценка) | [160, F1] |
| www и HTTPS | proxied-запись www и 301 `https://www.*` → корень с сохранением query; Always Use HTTPS | мы | www нет; http→https на старом сервере есть | [161] |
| HSTS | max-age 300 → 604800 → 2592000 → 1 год; `includeSubDomains` и preload — только когда все поддомены на HTTPS; отменить preload трудно | мы | в `_headers` HSTS нет | [3, F10] |
| Почта домена | lamalux.es почту не шлёт: SPF `v=spf1 -all` и DMARC `p=reject` (оценка) | мы | MX нет; почта info@ на lamalux.com (Google Workspace) | [F1] |
| 301-редиректы | сгенерировать `_redirects` из redirects.csv. Состав: 66 строк = 28×301, 2×302, 31×410, 5 keep. 302 только для `/en/` и `/en/*`: EN-версия вернётся, а 301 браузеры кэшируют. На Cloudflare 410 невозможен (будет 404, для Google это одно и то же), query не сопоставляется, код по умолчанию 302 — писать явно; варианты без слэша — отдельными строками. Держать не меньше года | мы | **сделано:** `site/_redirects` (37 правил), `deploy/nginx-lamalux.conf`; осталось — варианты без слэша и проверка curl после деплоя | [F3, F9, F11, 162, 163, 1, 2, 164] |
| Риск переезда | старый сайт — WordPress примерно на 20 содержательных URL; в Wayback только парковка Gandi (апрель 2026); поиск (не Google) не нашёл проиндексированных страниц → риск низкий. Ручной `site:lamalux.es` в Google не делался | мы | — | [165, 166] |
| sitemap и /soluciones/ | индексируемые страницы — все в sitemap, noindex — вне его; /soluciones/ — настоящими 301, а не meta refresh (клиентские редиректы Google называет крайней мерой) | мы | **сделано:** 143 индексируемые страницы, все в sitemap; /soluciones/ → 301 в `_redirects` | [F12, F9, 164] |
| Белый список /zonas/ | индексировать только города с местным спросом и фактурой (§9) | мы | **сделано:** в индексе 40 страниц /zonas/, 135 — noindex | [F2] |
| lamalux.com/es/ | на lamalux.com лежит копия испанского контента с canonical на себя; решить, переводить ли её 301 на lamalux.es | решает владелец, делаем мы | открыт | [167, 168] |
| Search Console | Domain property с DNS-верификацией, отправить sitemap, несколько недель следить за отчётами Pages, Sitemaps и запросами | мы | нет | [4, 164] |
| Bing и IndexNow | импорт свойства из Search Console; ключ IndexNow в корне, после сборки отправлять изменённые URL; отчёт AI Performance | мы | нет | [5, 6, 118] |
| GA4 и GTM | контейнер: согласие → Google tag, Conversion Linker, тег Ads с user-provided data → нормализованные события (§5.9) | мы | события уходят в dataLayer, GTM нет | [125, F15] |
| Баннер и Consent Mode v2 | CMP с кнопками «Aceptar / Rechazar / Configurar» на первом слое; постоянная ссылка «Configurar cookies» в подвале; согласие не дольше 24 месяцев; перед загрузкой карты Google — предупреждение | мы | баннера нет (аналитики пока нет); предупреждение перед Google Maps **сделано** | [8, 9, F7] |
| Política de cookies | новая страница: что это, типы и цели, свои и сторонние, как принять, отклонить и отозвать, передачи в третьи страны, профилирование, сроки, таблица cookies | мы + юрист | **сделано** (/politica-de-cookies/); обновить при подключении GA4 и Ads, показать юристу | [8, F7] |
| Aviso legal | есть название, CIF B44968501, адрес, email, телефон. **Нет данных Registro Mercantil** (LSSI art. 10.1.b). С ценами на сайте — указать, с IVA или без (10.1.f) | владелец (данные) | неполный | [7, F17] |
| Política de privacidad | добавить: право отозвать согласие; обязательные поля; получателей (хостинг, Google Workspace, Meta/WhatsApp, CRM); передачи в США и основание; конкретный срок хранения; цель «programa de referidos»; краткую информацию у кнопки квиза (LOPDGDD art. 11). Убрать «La web no guarda tus datos» при включении вебхука и «no usa cookies…» при подключении аналитики | мы + юрист | **дополнения сделаны:** отзыв согласия, обязательный телефон, данные третьих лиц (рефералы), получатели, передачи за пределы ЕЭЗ. Осталось — две фразы при включении вебхука и аналитики; срок хранения сформулирован общими словами (оценка: показать юристу) | [169, 170, F8] |
| Google Business Profile | профиль возможен, если по Av. Burjassot 114-BJ клиентов принимают в часы работы, с персоналом и постоянной вывеской LamaLux. Иначе — профиль с зоной обслуживания и скрытым адресом (офис всё равно с персоналом). Название без ключевых слов. Верификация, вероятно, видео ≥30 с без монтажа; подтверждённый в Search Console сайт может дать мгновенную. Проверить, нет ли на этом адресе профиля Flander | владелец | нет | [171, 172, 173] |
| Отзывы | просить всех клиентов без отбора и без стимулов; отзывы о прачечных Flander не выдавать за отзывы о машинах (§7.6) | владелец | на сайте 6 отзывов о прачечных Flander (вопрос №3) | [174, F19] |
| Core Web Vitals | цель: LCP ≤ 2,5 с, INP ≤ 200 мс, CLS ≤ 0,1 на 75-м перцентиле; риски — постер hero и около 184 КБ CSS; проверить PageSpeed после GTM и CMP | мы | не измерялось | [13, F1] |
| Разметка schema | FAQ rich results не показываются с 07.05.2026: FAQPage можно оставить, выигрыша нет. Product без offers, review или aggregateRating не даёт product snippet; offers — только с реальной ценой. В Organization добавить `sameAs` и `parentOrganization`. Rich Results Test на 3–5 страницах | мы | `sameAs` нет | [175, 176, 177, F2] |
| CRM и вебхук | Worker → Google Sheet (или HubSpot, он тоже источник Data Manager); проверка Origin, honeypot, ограничение частоты | мы + владелец (куда слать, №25) | `LEAD_ENDPOINT` пуст | [126, 10, F16] |
| WhatsApp Business | этап 1 — приложение Business на +34 613 856 675: профиль, ярлыки «nuevo lead / presupuesto enviado», быстрые ответы, сообщение вне часов. Этап 2 — Cloud API в режиме coexistence. С 01.10.2026 сервисные сообщения сверх 1.000 в месяц на номер платные | владелец + мы | все кнопки сайта ведут на этот номер | [178, 179] |
| Call tracking | на старте — бесплатные номера переадресации Google (Испания поддерживается); сторонние сервисы (Nimbata Pro 39 $/мес, Magnetis от 10 €/мес, цены из обзора) — только если звонков станет много | мы | tel: в подвале не отслеживается | [180, 181] |
| Языки и hreflang | сейчас hreflang не нужен. Для EN/FR — подпапки, взаимные ссылки с самоссылкой и x-default; одновременно перевести EN-строки redirects.csv на EN-цели и снять 302 | мы | только ES | [182, F3] |
| Закон о доступности | Ley 11/2023 касается услуг электронной торговли для потребителей; микропредприятия, оказывающие услуги, освобождены. B2B-сайт без онлайн-заказа, по оценке, вне обязательных требований; базовую доступность всё равно соблюдать | мы | — | [183] |
| robots и llms.txt | robots разрешает всё, кроме /404/, AI-боты открыты; llms.txt уже включает /sectores/ и /franquicia/ | мы | в порядке | [F2, F21] |
| Старые PDF | каталоги ES и EN → 301 на /catalogo/; русский каталог → EN или 410; 4 PDF-чертежа → семейства или оставить файлы | решает владелец | в `_redirects` по умолчанию: RU-каталог → EN, чертежи → семейства | [F3, F9] |
| **Безопасность старого WordPress** | REST API отдаёт логин пользователя `admin`, список медиа и страниц; /wp-login.php отвечает 200; Contact Form 7 5.9.8. На том же сервере 64.227.121.81 остаётся lamalux.com с тем же WordPress: после переезда .es пути /wp-* исчезнут, а на lamalux.com — нет. Обновить, закрыть перечисление пользователей, сменить логин и пароль, включить 2FA или вывести сайт из работы (оценка) | **владелец** | открыто | [184, 185, 168] |

**Порядок запуска (оценка).** Сайт: TTL до 300 с → деплой на *.workers.dev и прогон всех строк redirects.csv через curl → зона в Cloudflare → смена NS → привязка домена и www, HTTPS → Search Console, Bing, sitemap → постепенный HSTS. Реклама: CMP и consent → GTM, GA4 и теги Ads → Worker и Sheet → конверсионные действия, включая offline, до первых кликов → верификация рекламодателя → кампании Marca, Producto, Llave en mano, затем Nicho → еженедельная разметка лидов → через 4–8 недель решить, менять ли primary и пробовать ли PMax [10, 122].

## 7. Вне сайта

### 7.1 Каталоги и площадки

| Площадка | Почему | Цена | Приоритет (оценка) | Источник |
|---|---|---|---|---|
| Europages | 220 поставщиков «lavadoras industriales» в Испании; Bing берёт оттуда список поставщиков | базовый профиль бесплатный, цены платных пакетов не опубликованы | 1 | [186, 187, 108] |
| Google Business Profile | локальная выдача; Google прямо советует профиль для AI-видимости | бесплатно | 1, если проходите по правилам (§6) | [111, 171] |
| proveedores.com | его страницы «категория × город» в топе по городским запросам | не проверено (403) | 2 | [188, 189] |
| Франчайзинговые медиа и каталоги (General de Franquicias, L'Express, Franquicias Hoy, Emprendedores) | их цитирует AI Overview по «franquicia lavandería» | условия не опубликованы | 2 — только если Flander официально продаёт франшизу или «llave en mano» | [101, 190, 191] |
| empresite / informa | у Flander уже есть профили; empresite в топ-10 по Valencia | бесплатно | 3 — сверить название, адрес, телефон | [192, 105] |
| QDQ, Páginas Amarillas | только для единообразия названия, адреса и телефона; цены платных пакетов не опубликованы | бесплатно / по запросу | 3 | [193, 194] |
| Wallapop, Milanuncios | в топ-10 по цене и по Valencia, но это б/у и частники | бесплатно | 4 — только под демо или б/у | [91, 105] |

### 7.2 Ассоциации

- Национальной ассоциации прачечных самообслуживания не найдено.
- Химчистки: упоминается федерация FETYL [195]; у Asociación Profesional de Tintorerías y Lavanderías de la Comunidad de Madrid есть кодекс добросовестной практики с Ayuntamiento de Madrid [196].
- AFEHC — испанские производители-экспортёры оборудования HoReCa (около 74–75 компаний), есть сектор «lavandería y tintorería». Стенд ICEX на Sirha 2025 стоил 1.300 € + IVA для не-членов и 500 € + IVA для членов [197, 198]. Смысл есть, только если LamaLux позиционируется как производитель (оценка; см. вопрос «fabrica или vende»).
- AEF (франчайзинг): La Wash вступила 11.11.2026 [45]. Актуально, если Flander — официальная франшиза (оценка).
- Возможность (оценка): раз отраслевой ассоциации нет, «Barómetro Flander» может сделать сеть голосом сектора.

### 7.3 Выставки

| Событие | Даты | Место | Зачем (оценка) | Источник |
|---|---|---|---|---|
| HIP 2027 | 1–3 марта 2027 | IFEMA, Madrid | лиды HoReCa; по пресс-релизу >65.000 посетителей и 1.200 экспонентов | [199, 200] |
| FranquiShop | Madrid — 19.02.2026 и 08.10.2026 (IFEMA); в календаре 2026 также Barcelona, Málaga, Sevilla, Valencia; даты 2027 не найдены; вход бесплатный | разные города | лиды «quiero montar una lavandería» | [201, 202] |
| Expofranquicia | последняя — 10–12.04.2024; дат 2026/2027 нет («PRÓXIMAMENTE») | IFEMA | следить | [203] |
| Hostelco | 20–23.03.2028 по стороннему календарю, официально не подтверждено | Barcelona | HoReCa | [204] |
| Texcare International | 8–11.11.2028 | Франкфурт | разведка, поставщики | [205] |
| EXPOdetergo | 23–26.10.2026 — уже прошла | Милан | — | [206] |

### 7.4 YouTube и Instagram

| Канал | Подписчиков YouTube на 14.11.2026 | Источник |
|---|---|---|
| Electrolux Professional | 6,43 тыс. | [207] |
| Speed Queen Commercial | 4,42 тыс. | [208] |
| Girbau | 4,03 тыс. | [209] |
| Fagor Professional | 1,98 тыс. | [210] |
| Domus Laundry | 1,32 тыс. | [211] |
| La Wash | 955 | [212] |
| Primer Laundry | 255 | [213] |

- LamaLux почти не виден: в выдаче пост Instagram @lamalux_oficial годичной давности с 6 лайками, TikTok — больше 10 подписчиков, Facebook — 5; у Instagram @lavanderias_flander — больше 160 (по сниппетам Google) [109, 62].
- Что ранжируется: ролики «cuánto cuesta / desglose real» (TikTok Melash — больше 24 тыс. просмотров в видеоблоке Google), YouTube «Cómo montar una lavandería autoservicio – Guía completa» — больше 32,7 тыс., TikTok SERFAC о LG для отелей — больше 14,6 тыс. [44, 104, 106].
- Вывод (оценка): порог низкий, 1–5 тыс. подписчиков — уже уровень Girbau и Fagor. Форматы: вертикальные «cuánto cuesta / cuánto gana» с цифрами на экране, тур по прачечной, монтаж soft mount без bancada, ответ на один вопрос. Платные коллаборации помечать «Publi» в начале [214].

### 7.5 PR

- Где пишут о нише: Emprendedores (вилки инвестиций и раздел «comunicados de empresa»), El Economista, merca2, Franquicias al día (data-история «18 % anual» 2019 года до сих пор в выдаче), L'Express, Franquicias Hoy, Alimarket, DBK; о химчистках — El Independiente [191, 215, 216, 217, 48, 218, 70, 219, 103].
- Валенсийская пресса (Levante-EMV, Las Provincias, Valencia Plaza): материалов по теме не найдено; логичный канал для истории Flander (оценка).
- Типы историй (оценка по найденному): деньги (инвестиции и окупаемость в цифрах); рынок (рост, данные DBK); история основателя (17 прачечных и своя марка машин); регулирование (permiso de vertido в Валенсии; RD 638/2026 — только после юридической проверки, §8); экология (вода и энергия на цикл).

### 7.6 Отзывы: стратегия и правовые пределы

- Google запрещает стимулы (деньги, скидки, товары), выборочный запрос только положительных отзывов и отзывы с конфликтом интересов; просить отзыв о реальном опыте можно [174].
- Испания: RDL 24/2021 добавил в art. 27 LCD пункты 7–8 (нельзя заявлять, что отзывы от реальных покупателей, без разумной проверки; нельзя заказывать фейковые) [220]. Ley 10/2025 действует с 28.12.2025, адаптация до 28.12.2026; отзыв должен касаться покупки или использования за 30 дней до публикации [221, 222]. Menorca.info называет датой вступления 28.12.2026 — вероятно, путает с концом адаптации [223]. Это нормы для потребителей; B2B-покупатели, по общему правилу, не потребители (оценка; ст. 3 TRLGDCU не проверялась).
- **515 отзывов Flander — это отзывы посетителей прачечных, а не отзывы о машинах LamaLux** [F19]. Переносить их или подавать как отзывы о технике нельзя. Корректная формулировка (оценка): «LamaLux es la marca de Lavanderías Industriales Flander, que gestiona 17 lavanderías en Valencia (4,5★ en Google)» со ссылками на профили. Фразу «máquinas LamaLux en N lavanderías Flander» — только после ответа на №32: по фото в Google там видны машины Electrolux [F19].
- Процесс для B2B (оценка): после запуска машины — сообщение со ссылкой на GBP всем клиентам без отбора; через 90 дней — интервью и видео-кейс с цифрами (с согласия клиента); никаких скидок за отзыв.

## 8. Идеи для сайта

Эффект и сложность — оценка.

| Идея | Эффект | Сложность | Что нужно от владельца | У кого из конкурентов есть |
|---|---|---|---|---|
| Цены «desde» и «cuota desde X €/mes» на 21 карточке, в квизе, на /precios/ | высокий: главный вопрос посетителя и ценовые запросы Ads | низкая | цены (№6), партнёр финансирования (№7) | производители — нет; Hosteleria10 — полные цены [36]; OpenBlue — пакет 75.876 € и 973 €/мес [53]; lavanderiasinfranquicia — 5 машин за 27.125 € + IVA [83] |
| /financiacion/ (renting, leasing) с примером платежа за «3 lavadoras + 2 secadoras» | высокий | средняя | партнёр и условия (№7) | Miele: Grenke, от 500 € + IVA, 12–84 мес. [27]; Bloomest: GRENKE [55]; Ecolaundry: Sabadell, Santander, BBVA [56]; CaixaBank — renting для отелей [224] |
| Ответ на «0 € вложений» для отелей, residencias, кемпингов (pago por uso / gestión) | средний | высокая | готовы ли к такой модели (новый вопрос) | Lavatur «Gestión», делёж выручки [39] |
| Конфигуратор / планировщик зала | средний-высокий | на /franquicia/ уже есть «Dibuja tu lavandería y haz números» (план + расчёт) [F14]; расширить на /sectores/ и квиз | проверить наборы (№10) | Speed Queen: эскиз → 3D → «Expositor» [23]; Electrolux: VR-эскиз [17]; Danube: форма-«calculadora» [33] |
| «Proyecto gratis de tu lavandería en 48 h»: план помещения → 2D-расстановка и состав машин | высокий | средняя | делаете ли бесплатно (№9), кто и за какой срок | Girbau: бесплатное персональное исследование, аудит с зачётом до 75 % [15, 14]; Speed Queen — через дистрибьютора [23] |
| /casos/: 10–20 карточек (город, м², машины, срок запуска, фото) | высокий (доверие и GEO) | средняя | список реальных поставок LamaLux с разрешением клиентов (новый вопрос), фото (№4) | Girbau — PDF 2014–2020 [225]; Electrolux — 1 кейс и список 2018 [19, 20]; Speed Queen — 1 кейс [24] |
| Сравнения: LamaLux и марки по гарантии, срокам, цене «desde» (гиды «nueva o de segunda mano» и «con o sin franquicia» уже сделаны [F6]) | средний | средняя | юридическая проверка сравнительных утверждений (оценка) | Speed Queen: «¿Por qué reemplazar…?», «¿Por qué invertir…?» [22, 25]; Electrolux — виджет сравнения [17] |
| /stock/: «disponible hoy», 24 ч со склада, тест 48 ч, таблица по моделям | средний-высокий | средняя (нужен фид со склада) | остатки по моделям и кто их обновляет (новый вопрос) | ни у кого; Electrolux обещает сроки только для кухни [80] |
| /servicio-tecnico/ и recambios: срок реакции, зоны, что входит в 3 года гарантии, запчасти по моделям, заявка в WhatsApp | средний | средняя | сеть техников (№13), срок реакции и текст гарантии (новый вопрос) | Girbau Horizon [14]; Speed Queen — запчасти [22]; Electrolux — 4 пакета [79]; Lavatur — <24 ч [38]; Miele — 93–95 % ремонта с первого визита [27, 28] |
| Formación / academia: видео по обслуживанию | низкий-средний | средняя | техник для съёмки | Girbau GUniversity [14]; Speed Queen «Escuela de mantenimiento» [22]; Onnera Academy [31] |
| B2B-кабинет: заказы, документы, запчасти | пока низкий | высокая | потом | Electrolux MyProfessional [17]; MyFagor [30]; Mi Alliance [22]; Danube «Mi espacio» [32]; Hosteleria10 «Zona de Cliente» [36] |
| Визит в работающую прачечную Flander как «живой шоурум» | средний-высокий | низкая | какая точка, расписание, есть ли там машины LamaLux (№14, №32) | Electrolux Centro de Excelencia — демо по записи [18]; Miele — виртуальный шоурум [26]. Оговорка: если в точках стоят Electrolux [F19], визит покажет модель бизнеса, а не машины LamaLux |
| Гид по субсидиям (RD 638/2026 и региональные программы) | **неясный** | низкая | юридическая проверка | Miele — PDF-гид [29]; Girbau — FAQ [15]. ⚠ Покрывает ли RD 638 прачечное оборудование, спорно: INAP прямого упоминания не нашёл, El Español (сниппет) пишет «cocina y lavandería» [226, 227]. Окно заявок 05.08–30.09.2026 закрыто, дальше лист ожидания; 5.000–11.000 € на заведение; оборудование на ископаемом топливе, включая газ, исключено [226, 228], а у LamaLux есть газовые сушилки |
| Реферальная страница | средний | низкая (страница есть) | решения из §10.5 | публичных программ у производителей и сетей не найдено (§10) |
| Обещание «respondemos en menos de X h» | средний | низкая | №5 | Lavatur — ответ менее чем за 24 ч [38] |
| Опубликованные условия гарантии 3 года | средний | низкая | текст гарантии (новый вопрос) | у производителей условий нет: «зависит» или «обратитесь к представителю» [14, 82] |
| EN-версия | низкий для Испании | средняя | №27 | у производителей 3–9 языков [14] |

## 9. Страницы «ниша × город» и микросайты

### 9.1 Спрос: на «оборудование для ниши + город» подсказок нет

Около 330 запросов к подсказкам Google, 28 городов [F1]:
- «lavadora industrial para hotel {ciudad}» и «lavadoras industriales para hoteles {ciudad}» — **0 из 28**; «maquinaria lavandería {ciudad}», «secadora industrial {ciudad}» — 0 [229, 230].
- Есть только город без ниши: «lavadoras industriales {ciudad}» — 15 из 28 (Madrid, Barcelona, Valencia, Sevilla, Zaragoza, Málaga, Murcia, Las Palmas, Bilbao, Alicante, Córdoba, Valladolid, Vigo, Tenerife, Santiago), всегда без продолжений [231, 232].
- Другое намерение: «lavandería para hoteles {ciudad}» (4 из 28) и «lavandería industrial {ciudad}» (28 из 28) — это поиск услуги прачечной [144, 145]; «lavandería autoservicio {ciudad}» — человек ищет, где постирать.
- Инвесторский сигнал: «traspaso lavandería autoservicio {ciudad}» — в 8 из 12 городов; «montar lavandería autoservicio {ciudad}» — только Madrid и Barcelona [233, 234].
- Вывод (оценка): отсутствие подсказки не означает нулевой объём, но это сильный сигнал, что он очень мал. Городской спрос есть примерно в 15 городах, и его закрывают /zonas/, а не нишевые страницы.

### 9.2 Как делают конкуренты

- Производители и дилеры держат нишевые страницы национального уровня, а города встречаются только в кейсах: Girbau — 6 отраслевых страниц в sitemap [235], Lavatur — 53 URL, ниши без городов [236], Electrolux — нишевые гиды без городов [237].
- Bloomest: страницы /provincia/ и 129 страниц реальных точек [238].
- Шаблон «категория × город» используют каталоги с реальными списками компаний и объявлений — proveedores.com, Páginas Amarillas, Wallapop. Именно они в выдаче по «lavadoras industriales {ciudad}» [189, 239, 240, 241].
- Ни одного испанского дилера прачечного оборудования со страницами «ниша × город» не найдено, поэтому нет примеров ни успеха, ни санкций.

### 9.3 Риски Google

- **Doorway** ([Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)): среди примеров — несколько доменов или страниц под регионы и города, которые ведут пользователя на одну страницу, и похожие страницы, которые ближе к поисковой выдаче, чем к понятной иерархии сайта [242].
- **Scaled content abuse** (там же): много страниц, созданных прежде всего ради манипуляции ранжированием; с марта 2024 года — независимо от способа создания, вручную или автоматически [242, 243].
- **Гайд по генеративному поиску** ([AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), май 2026): отдельный контент под каждую вариацию запроса ради манипуляции нарушает политику scaled content abuse; покрывать каждую вариацию не обязательно [111, 244].
- **Апдейты 2026:** спам — 24.03, 24.06, 18.08, 24.09; core — 27.03 и 21.05; **November 2026 core update идёт с 10.11.2026** [245, 246]. Выпускать пачку шаблонных URL до его завершения — потерять чистую точку отсчёта в Search Console (оценка).
- Обновление 08/2026 об изоляции раздела в ЕЭЗ касается только ручных мер по site reputation abuse; к doorway и scaled content оно не относится [247].

### 9.4 Микросайты или один домен

- Google относит к спаму несколько сайтов, созданных, чтобы скрыть массовый характер контента, и сайты с небольшими вариациями URL и главной [242]. Mueller: из одного сайта два — это не вдвое больше видимости [248]; отдельные сайты сами по себе не проблема, но на много сайтов не хватит времени сделать каждый по-настоящему хорошим [249].
- Ads: политика Unfair advantage не даёт показывать несколько объявлений одного бизнеса в одном рекламном месте, в том числе через разные домены; с 14.04.2025 правило действует для каждого места отдельно [250, 251]. В раскрытии рекламодателя всё равно будет одно юрлицо [149].
- Рекомендация (оценка): один домен lamalux.es. Отдельный домен оправдан только для другого бизнеса со своей аудиторией, например для сети прачечных Flander для потребителей (flander.es уже есть).

### 9.5 Открытые данные по городам

| Данные | Таблица и API | Гранулярность | Последний период |
|---|---|---|---|
| Отели (EOH): места, заведения, загрузка, персонал | 75198 [252, 253] | около 110 «puntos turísticos» | 09.2026, ежемесячно |
| Путешественники и ночёвки | 75197 [254, 255] | около 110 точек | 09.2026 |
| Туристические апартаменты (EOAP) | 75193 [256, 257] | 90 точек | 09.2026 |
| Кемпинги (EOAC) | 75196 [258, 259] | 18 точек | 09.2026 |
| Альберги (EOA) | 46665 [260, 261] | Испания и CCAA | 09.2026 |
| Туристическое жильё (VTE, экспериментальная) | 39363 [262, 263] | 8.131 муниципалитет | 2026-M05 |
| Загрузка по платформам (OAT, экспериментальная) | 48424 [264] | 106 точек | изм. 13.10.2026 |
| Компании (DIRCE) | [265, 266] | не ниже провинции | 01.01.2025 |
| Студенты (SIIU) | [267] | страна, CCAA, университет | 2025-2026 (предварительно) |
| Residencias (CSIC) | [268] | провинция | последний выпуск — данные 2019 |
| Спортобъекты (DEPORTEData) | [269] | CCAA | перепись 2005 |
| ViME (Banco de España и INE) | [270] | муниципалитет и индекс, 14 разделов CNAE | 2022–2023, только интерактивно |
| Переписи помещений Madrid и Barcelona | [271, 272] | помещение | — |

Коды операций в API INE: EOH 238, EOAP 239, EOAC 240, EOA 328, VTE 410, OAT 429, DIR 43 [273]. Покрытие 155 городов сайта (расчёт по API): отели — 75 городов, апартаменты — 39, кемпинги — 1 (Motril), туристическое жильё — все 155 [253, 257, 259, 263]. Осторожно: в таблице 39363 провинция и муниципалитет называются одинаково («Alicante» — 32.148 квартир в провинции и 2.854 в муниципалитете), сопоставлять нужно по коду INE [263].

Пример местной фактуры (расчёт по API: средние за 10.2025–09.2026, квартиры — 2026-M05) [253, 257, 263]:

| Город | Мест в отелях | Отелей | Мест в апартаментах | Туристических квартир |
|---|---|---|---|---|
| Madrid | 95.429 | 908 | 13.289 | 10.836 |
| Barcelona | 87.900 | 671 | 2.944 | 8.231 |
| San Bartolomé de Tirajana | 44.841 | 75 | 28.053 | 3.851 |
| Benidorm | 42.977 | 126 | 18.447 | 2.564 |
| Palma | 37.151 | 172 | 2.192 | 538 |
| Sevilla | 26.909 | 263 | 10.613 | 6.937 |
| Valencia | 21.086 | 210 | 5.116 | 5.393 |
| Málaga | 14.991 | 142 | 6.439 | 8.288 |

Вывод (оценка): подкрепить данными пару «ниша × город» можно только для отелей и туристического жилья. Для остальных ниш городских данных нет, и страница станет doorway.

### 9.6 Рекомендация

- **Сделано (проверено около 03:20):** 17 страниц «ниша × город» по этим правилам; в индексе 3 валенсийские (hoteles, apartamentos-turisticos, lavanderia-autoservicio), остальные 14 — `noindex,follow` [F5]. /zonas/ — белый список: из 175 страниц в индексе 40 (раздел, 19 регионов, 20 городов) [F2].
- **Не строить** матрицу 21 ниша × 155 городов (3.255 страниц, мой расчёт) и не делать нишевые микросайты.
- **Фаза 1 — 10–14 URL (оценка; сделано 17 страниц, см. выше):**

| Ниша | Города / регионы | Почему | Обязательная местная фактура |
|---|---|---|---|
| hoteles | Madrid, Barcelona, Palma, Sevilla, Valencia, Málaga (6) | 15–95 тыс. мест в отелях; подсказка «lavadoras industriales {ciudad}» есть у 5 из 6 (у Palma нет) [253, 231] | места, число отелей, загрузка и пиковый месяц из EOH; расчёт кг белья в день для типичного отеля; срок доставки и монтажа из Валенсии; реальный клиент или фото |
| hoteles (регион) | Canarias, Costa del Sol, Costa Blanca (2–3 хаба) | в Benidorm и San Bartolomé 43–45 тыс. мест; есть подсказки «canarias», «tenerife» [253, F4] | таблица муниципалитетов региона; логистика на острова (IGIC и морская доставка — не проверялись) |
| apartamentos-turisticos | Madrid, Málaga, Barcelona, Sevilla, Valencia (до 5) | 5–11 тыс. туристических квартир в каждом [263] | число квартир и мест; местные правила; расчёт для управляющего N квартирами |
| lavanderia-autoservicio (инвестор) | Valencia, Madrid, Barcelona (2–3) | подсказки «montar … madrid / barcelona», «traspaso … {ciudad}» [234, 233] | в Валенсии — реальные точки Flander; в Madrid и Barcelona — только проверяемые данные |

- **URL и перелинковка:** `/sectores/{nicho}/{ciudad-o-region}/`, например /sectores/hoteles/madrid/ и /sectores/hoteles/canarias/; хлебные крошки Sectores › Hoteles › Madrid. В /zonas/ не дублировать: со страницы города — ссылка «Para hoteles en Madrid». На странице ниши — блок «Hoteles por ciudad» только с существующими страницами. Без мега-меню «все ниши × все города».
- **Правило индексации (белый список, оценка).** Индексировать страницу «ниша × город», только если: (а) на ней не меньше 3 местных показателей из официального источника со ссылкой и периодом; (б) есть хотя бы один собственный местный элемент — поставка, монтаж, клиент, фото, срок и цена доставки туда; (в) есть расчёт оборудования на местных данных; (г) текст отличается от национальной страницы ниши на 40–50 % и больше (наш порог, Google его не публикует). Иначе — `noindex,follow` и вне sitemap.
- **/zonas/:** белый список уже работает (20 городов в индексе); добавлять город только при появлении местной фактуры — подсказки «lavadoras industriales {ciudad}» или данных EOH/VTE мало.
- **Сроки:** после завершения ноябрьского core update; партиями по 3–5 URL; 4–6 недель смотреть Search Console. Фаза 2 через 3–6 месяцев — до 25–30 URL: Granada, Bilbao, Alicante, Zaragoza, Córdoba, Santiago; residencias de estudiantes — только с реальным кейсом.
- **Ads:** гео — таргетингом, нишевые группы ведут на /sectores/{nicho}/. Кампания «hoteles Madrid / Barcelona / Baleares / Canarias» может вести на /sectores/hoteles/{ciudad}/, только если страница уже в индексе. Допустимы 1–3 тестовые noindex-посадочные вне sitemap.
- **Что нужно от владельца:** реальные поставки и монтажи по городам с разрешением клиентов (новый вопрос); сроки и стоимость доставки по зонам (№12); доставка на острова (№11). Без пункта (б) 14 закрытых страниц фазы 1 в индекс не откроются.

## 10. Реферальная программа

### 10.1 Что уже есть на сайте

/programa-de-referidos/ (`index,follow`): «Recomienda LamaLux. Gana con cada venta.» Форма «Pásanos el contacto»: рекомендатель вводит имя и телефон своего контакта, тип бизнеса и город, ставит галочку «Mi contacto está de acuerdo en que LamaLux le llame» и сам отправляет это в WhatsApp. Дальше: «Le llamamos». Блок «Cualquiera puede hacerlo» перечисляет монтажников, электриков и газовщиков, агентов по помещениям, gestorías, поставщиков HoReCa и владельцев прачечных. О сумме: «Depende de lo que compre tu contacto… te enviamos las condiciones por escrito» [F13]. Опубликованных условий, исключений и налогового текста нет. В Política de privacidad уже есть пункт о данных третьих лиц: рекомендатель подтверждает согласие контакта, а при первом контакте LamaLux называет источник номера и даёт право на удаление [F8]. Вопросы №28–31 владельцу уже заданы [F19].

### 10.2 Реальные примеры

| Программа | Кто участвует | Награда | Когда выплата | Важные условия | Источник |
|---|---|---|---|---|---|
| Skello (B2B SaaS) | сотрудники клиентов, 18+, резиденты Испании | 300 € подарочным чеком; рекомендуемой компании 100 или 200 € чеком | в течение месяца после проверки; договор действует и оплачен 3 месяца | исключены сотрудники Skello, платные партнёры, лица с публичными функциями и те, кто решает о закупке в рекомендуемой компании; нужно уведомить работодателя; «новый» = не клиент 12 мес. и нет переговоров; запрещены спам и публикация ссылки | [274] |
| PayFit | администраторы и сотрудники клиентов | до 500 €; рекомендуемому — месяц бесплатно | подписание и онбординг в течение 6 месяцев | годовой лимит сформулирован неоднозначно («2x500€»); срок программы — 12 мес. с 01.09.2024, формально истёк | [275] |
| Qamarero (ПО для ресторанов) | только профессиональные партнёры | 100 % чистой месячной абонплаты, разово | вручную через 60 дней после первого платежа | атрибуция по ссылке 90 дней, с согласия на отслеживание; скидка рекомендуемому | [276] |
| Imagina Energía (bases от 17.03.2026) | клиенты, физические и юридические лица | 50 € + 50 € кредитом на счета (после 150 рекомендаций — 25 € + 25 €), лимит 6.000 € | через месяц после активации | только некоммерческие цели; налоги — на участнике, компания удержаний не делает; 17 пунктов bases — удобный шаблон | [277] |

Публичных программ у производителей прачечного оборудования и прачечных франшиз в Испании не найдено: у Electrolux партнёрская зона за логином, у Speed Queen в США есть только сниженный взнос при переходе прачечной в сеть [81, 278]. Общий паттерн (оценка): платят только за оплаченную сделку после периода удержания, не засчитывают уже идущие переговоры, при дублях засчитывают первого, ставят лимиты и оставляют право менять программу.

### 10.3 Право и налоги в Испании

Всё ниже — не юридическая и не налоговая консультация. ⚠ — подтвердить у гестора или юриста до запуска.

- **Частное лицо, разовая рекомендация.** По пересказу консультации DGT V1840-24 (01.08.2024) это ganancia patrimonial без удержания IRPF [279] ⚠ гестор: первоисточник не прочитан. Удержание по ст. 75 RIRPF обязательно только для перечисленных видов дохода; премии облагаются удержанием только за игры, конкурсы и розыгрыши [280]. Счёта и IVA нет, если услуга спорадическая [281]. Награда натурой (кредит, чек) — ganancia en especie [282]. Получатель сам декларирует доход; это стоит прямо написать в условиях, как у Imagina [277].
- **Autónomo или компания.** Factura с IVA 21 % [283, 284]. Если получатель — профессионал (например, agente comercial, IAE 511), в счёте retención IRPF 15 % (7 % в первые годы) [285], и Flander S.L. подаёт модели 111 и 190 ⚠ гестор.
- **Nómina — только работникам** (ст. 29 Estatuto de los Trabajadores) [286]; рекомендателям её не оформляют.
- **Регулярные рекомендации — это уже деятельность.** Для не-пенсионеров доход ниже SMI не освобождает от RETA, решает habitualidad (STS 941/2025) [287]; штраф за работу без RETA — 3.750–12.000 € [281]. Предложение (оценка): частным лицам — не больше N выплат в год, дальше договор colaborador со счётом ⚠ гестор.
- **Риск contrato de agencia.** Если человек постоянно или стабильно продвигает продажи за вознаграждение, отношения могут признать агентским договором. Его нормы императивны независимо от названия (ст. 3); предупреждение о расторжении — до 6 месяцев (ст. 25); компенсация за клиентуру — до среднегодового вознаграждения за 5 лет (ст. 28) [288]. Для профессионалов — короткий acuerdo de colaboración без эксклюзивности, территории и планов, с оплатой за конкретную сделку ⚠ юрист.
- **RGPD при передаче чужих контактов.** AEPD штрафовала функции «enviar a un amigo» по LSSI ст. 21 (600 € в 2008 году, санкция 2009 года) и приложение за приглашения по контактам (10.000 €, 2016) [289, 290, 291]. Дело Securitas Direct «Programa amigos» закрыто: законный интерес при информировании и передающего, и потенциального клиента [292]. По ст. 14 RGPD человека, чьи данные получены не от него, нужно проинформировать не позднее первого контакта [293]. Звонки — по Circular AEPD 1/2023: согласие или перевешивающий законный интерес [294, 295]. Текущая форма «Pásanos el contacto» — ровно этот сценарий; политика уже обещает при первом контакте назвать источник номера [F8]. Безопаснее (оценка): основной путь — рекомендуемый сам пишет в WhatsApp LamaLux с кодом («Vengo recomendado por LX-…»); форму оставить с галочкой «He informado a esta persona y acepta que LamaLux le contacte una vez» и информацией по ст. 14 при первом звонке ⚠ юрист.
- **LSSI ст. 21:** коммерческие сообщения по e-mail и равнозначным электронным каналам без запроса получателя запрещены [7]. WhatsApp разумно считать таким каналом (оценка).
- **Corrupción entre particulares (ст. 286 bis CP).** Выгода сотруднику, директору или сотрудничающему лицу покупающей компании за то, чтобы предпочесть поставщика, — от 6 месяцев до 4 лет лишения свободы для обеих сторон; юрлицо тоже отвечает (ст. 288) [296, 297, 298]. На странице сейчас «Proveedores de hostelería: visitas hoteles…» и «Cualquiera puede hacerlo» без исключений [F13]. Нужно исключить лиц с правом решения о закупке у рекомендуемого и платить бонус организации, а не человеку, как у Skello [274] ⚠ юрист.
- **Реклама.** Публикация кода или ссылки за вознаграждение — реклама: пометка «Publi» или «Colaboración con…» в начале сообщения; #ad, collab, gifted Autocontrol не принимает [214]; выдавать оплаченное за информацию — недобросовестная практика (LCD ст. 26) [299].
- Розыгрыши среди рекомендателей без отдельной проверки не делать (оценка).

### 10.4 Что должно быть на странице

1. Hero без выдуманных сумм, пока их не решил владелец.
2. «Cómo funciona» в 3 шага: получить код → поделиться готовым сообщением WhatsApp с кодом → награда после оплаты и монтажа и периода удержания.
3. Два режима: «Clientes y particulares» (разовые рекомендации) и «Profesionales colaboradores» (договор и счёт).
4. Что получают рекомендатель и рекомендуемый (таблица; суммы и формы — владелец).
5. Когда рекомендация засчитывается: новый клиент, первый контакт с кодом, полная оплата и монтаж, период удержания, правило для дублей.
6. Кто не участвует: сотрудники LamaLux и Flander и их родственники; лица с правом решения о закупке у рекомендуемого; рекомендация самого себя или связанной компании; госзакупки (по решению владельца).
7. Правила распространения: без спама, пометка «Publi», без рекламы под брендом LamaLux.
8. Налоговый текст для частных лиц и профессионалов ⚠ гестор.
9. FAQ: сколько можно рекомендовать; что, если друг уже говорил с LamaLux; когда и как платят; можно ли деньги вместо кредита; что при отмене или финансировании; нужно ли быть клиентом; «работаю в отеле — можно ли мне?»; нужно ли быть autónomo; как узнать статус.
10. Формы: «Quiero mi código» (без NIF и IBAN — их запрашивают только при выплате); по желанию «Recomendar a alguien» с галочкой согласия и ссылкой на информацию по ст. 14.
11. Ссылки на «Condiciones del programa» с датой версии и на политику конфиденциальности с отдельной целью; данные организатора.
12. Техника: `?ref=` передаётся в квиз и в текст WhatsApp; никаких персональных данных в URL (антипример — реферальная ссылка Factorial с закодированным e-mail клиента); cookie атрибуции — только с согласием, как у Qamarero [276].

Образцы структуры: [277, 274, 275].

### 10.5 Решения владельца

Уже заданы: №28 (сумма или процент и за какую покупку), №29 (когда и как платить), №30 (кто участвует), №31 (срок действия рекомендации) [F19]. Дополнительно нужно решить:
1. Форма награды: деньги, кредит на сервис и запчасти, скидка, подарочный чек; можно ли выбрать деньги.
2. Двусторонность: что получает рекомендуемый (скидка, монтаж, расширенная гарантия).
3. Лимиты на сделку и на человека в год; после какого числа выплат частному лицу нужен договор и счёт ⚠ гестор.
4. С какого момента лид считается «уже нашим» (есть в CRM или WhatsApp за последние N месяцев).
5. Что при финансировании или лизинге, частичной оплате, отмене.
6. Исключения: сотрудники клиентов с правом закупки, госсектор, должники.
7. Можно ли публиковать код публично.
8. Участвуют ли управляющие и клиенты 17 прачечных Flander.
9. Пилот на 6–12 месяцев или бессрочно; как уведомлять об изменениях.
10. Кто пишет условия (юрист) и кто отвечает за RGPD.
11. Оставить форму «Pásanos el contacto» или перейти на код, с которым рекомендуемый пишет сам.

## 11. Вопросы и материалы от владельца

Только новые вопросы, которых нет в ВОПРОСЫ_КЛИЕНТУ.md [F19]. Из уже заданных для плана критичнее всего №6 (цены), №7 (финансирование), №25 (куда слать заявки), №26 (ID аналитики), №32 (машины в точках Flander).

**До запуска**
1. Доступ к регистратору lamalux.es (вероятно, Gandi) и к DNS в DigitalOcean; согласие перенести NS в Cloudflare; на кого заводим аккаунт Cloudflare (дополнение к №24).
2. Данные Registro Mercantil Flander S.L.: Tomo, Folio, Hoja, Inscripción — для Aviso legal (дополнение к №18).
3. Старый WordPress: кто администрирует сервер 64.227.121.81; можно ли закрыть /wp-json/ и сменить логин `admin`; что делаем с lamalux.com — обновляем, закрываем или оставляем.
4. Переводим ли lamalux.com/es/ на lamalux.es 301-редиректами?
5. Подтвердить: в `_redirects` русский PDF-каталог ведёт на английский, а PDF-чертежи — на страницы семейств. Если чертежи нужны монтажникам, оставить файлы по старым адресам или выложить новые.
6. Был ли у старого сайта Google Search Console или Bing; доступы.
7. Юрист: проверить новую Política de cookies и дополненную Política de privacidad (дополнение к №18); выбор Basic или Advanced Consent Mode; кто отвечает за RGPD.
8. Согласие на платный CMP (например, CookieYes Basic за 9 €/мес) [136].
9. Как писать о LamaLux: «fabrica» или «vende»? На сайте встречается и то и другое, а AI уже пишет, что LamaLux проектирует и производит [109]. Кто производитель по документам (связано с №17).
10. Обновить описания Instagram, TikTok, Facebook, где указано 13–27 кг (дополнение к №15) [109].
11. Статус «Franquicia Flander»: есть ли франчайзинговый договор, canon или royalty — или это «llave en mano sin franquicia»? На /franquicia/ написано «Franquicia Flander», на flander.es слова «franquicia» нет (уточнение к №1 и №8) [F14, 61].
12. Google Business Profile: принимаете ли клиентов LamaLux по Av. Burjassot 114-BJ, в какие часы, есть ли вывеска LamaLux; нет ли там уже профиля Flander; чей Google-аккаунт; кто снимет видео для верификации [171, 173].
13. WhatsApp: +34 613 856 675 работает в приложении WhatsApp Business? Кто отвечает; согласны ли добавлять Ref-код в сообщения и вести статусы заявок.

**До Google Ads**
14. Бюджет Ads в месяц и допустимая цена заявки; средний чек и маржа по типам сделок (одна машина, набор, прачечная под ключ).
15. Кто раз в неделю отмечает статусы заявок (recibido / cualificado / venta).
16. Кто проходит верификацию рекламодателя и какое имя показывать («LamaLux / Lavanderías Industriales Flander S.L.») [149]; есть ли уже аккаунт Google Ads (дополнение к №26).
17. Продаёте ли б/у, демо или восстановленные машины? От этого зависит, минус-слово «segunda mano» или отдельная страница.
18. Есть ли в линейке сушилка с тепловым насосом (bomba de calor)?
19. Продаёте ли официально запчасти или технику других марок? Готовы ли оплатить мнение юриста о кампании на марки конкурентов? [150, 151]
20. Какие системы оплаты ставите на машины: монеты, жетоны, карта, QR, приложение (дополнение к №20) — для страницы «lavadoras con monedero».

**Потом**
21. Список реальных поставок LamaLux с городами и разрешением клиентов на кейс: м², машины, срок запуска, фото. Нужен для /casos/ и белого списка городов.
22. Данные для «Barómetro Flander»: можно ли публиковать в агрегированном виде цены цикла, циклы на машину в день, кВт·ч и литры на цикл, доли способов оплаты по 17 прачечным.
23. Реальный бюджет и срок открытия одной точки Flander — для гида «cuánto cuesta montar».
24. Сервис: срок реакции, текст условий гарантии на 3 года, наличие запчастей (дополнение к №13).
25. Склад: остатки по моделям и кто будет их обновлять — для страницы /stock/ (дополнение к №14).
26. Готовы ли предложить отелям и residencias модель без вложений или с оплатой за использование (ответ на Lavatur «Gestión»)?
27. Выставки 2027: интерес и бюджет на HIP (1–3.03.2027) и FranquiShop.
28. Кто снимает видео для YouTube и TikTok («desglose real», туры) — дополнение к №2.
29. Размер Flander S.L. (сотрудники, оборот) — чтобы понять, микропредприятие ли это (Ley 11/2023).
30. Делать ли страницу по субсидии RD 638/2026 после юридической проверки.
31. Реферальная программа — решения из §10.5.

## 12. Источники

### 12.1 Внешние источники

1. Cloudflare Workers, Static assets redirects. <https://developers.cloudflare.com/workers/static-assets/redirects/>
2. Cloudflare Workers, HTML handling (trailing slash). <https://developers.cloudflare.com/workers/static-assets/routing/advanced/html-handling/>
3. hstspreload.org. <https://hstspreload.org/>
4. Search Console, Add a property. <https://support.google.com/webmasters/answer/34592?hl=en>
5. Bing Webmaster Blog, Import sites from Search Console. <https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools>
6. IndexNow, documentation. <https://www.indexnow.org/documentation>
7. BOE, LSSI (Ley 34/2002). <https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758>
8. AEPD, Guía sobre el uso de las cookies (mayo 2024). <https://www.aepd.es/guias/guia-cookies.pdf>
9. Google Ads, Updates to consent mode for traffic in EEA. <https://support.google.com/google-ads/answer/13695607?hl=en>
10. Google Ads, Set up offline conversions using GCLID. <https://support.google.com/google-ads/answer/7012522?hl=en>
11. Google Ads API, Upload offline conversions. <https://developers.google.com/google-ads/api/docs/conversions/upload-offline>
12. Google Ads, Misrepresentation policy. <https://support.google.com/adspolicy/answer/6020955?hl=en>
13. web.dev, Web Vitals. <https://web.dev/articles/vitals>
14. Girbau España, главная и FAQ. <https://www.girbau.com/es-es/>
15. Girbau, Lavandería de autoservicio. <https://www.girbau.com/es-es/sectores/lavanderia-de-autoservicio/>
16. Girbau, Auditoría de lavandería. <https://www.girbau.com/es-es/auditoria-lavanderia/>
17. Electrolux Professional, Lavanderías autoservicio. <https://www.electroluxprofessional.com/es/lavanderias-autoservicio/>
18. Electrolux Professional, Centro de Excelencia de Madrid. <https://www.electroluxprofessional.com/es/centro-de-excelencia-de-madrid/>
19. Electrolux Professional, Nuestros clientes. <https://www.electroluxprofessional.com/es/nuestros-clientes/>
20. Electrolux Professional, Listado de lavanderías (2018). <https://www.electroluxprofessional.com/es/references/listado-de-lavanderias/>
21. Electrolux Professional, Cómo montar tu lavandería de autoservicio (23.04.2026). <https://www.electroluxprofessional.com/es/montar-lavanderia-autoservicio/>
22. Speed Queen Commercial ES. <https://speedqueencommercial.com/es/>
23. Speed Queen, Diseño de lavandería. <https://speedqueencommercial.com/es/support/diseno-de-lavanderia/>
24. Speed Queen, Estudios de caso. <https://speedqueencommercial.com/es/estudios-de-caso/>
25. Speed Queen, ¿Por qué invertir en lavanderías de autoservicio?. <https://speedqueencommercial.com/es/support/por-que-invertir-en-lavanderias-de-autoservicio/>
26. Miele Professional España. <https://www.miele-professional.es/>
27. Miele Professional, Financiación. <https://www.miele-professional.es/s/financiacion-3412>
28. Miele Professional, Black Friday. <https://www.miele-professional.es/o/calidad-premium-precios-de-black-friday-10536>
29. Miele, Guía subvención RD 638/2026 (PDF). <https://media.miele.com/ex/professional/es/Brochure/Guia_subvencion_RD638-2026_Miele.pdf>
30. Fagor Professional España. <https://www.fagorprofessional.com/es/>
31. Onnera Laundry Academy. <https://www.onneralaundryacademy.com/>
32. Danube International ES. <https://www.danube-international.com/es/>
33. Danube, Calculadora de eficiencia. <https://www.danube-international.com/es/calculadora-eficiencia/>
34. Primus Laundry ES. <https://www.primuslaundry.com/es/>
35. IPSO ES. <https://www.ipso.com/es/>
36. Hosteleria10, Lavadoras (цены без IVA). <https://hosteleria10.com/lavado/lavadoras/>
37. Hosteleria10, Secadoras. <https://hosteleria10.com/lavado/secadoras/>
38. Lavatur. <https://lavatur.com/>
39. Lavatur, Gestión de lavandería. <https://lavatur.com/servicios/gestion-de-lavanderia>
40. Wallapop, лот новых Electrolux 3+2. <https://es.wallapop.com/item/oportunidad-maquinas-lavanderia-autoservicio-1274709105>
41. Wallapop, прачечная целиком, Севилья. <https://es.wallapop.com/item/lavanderia-autoservicio-completa-1307777475>
42. Wallapop, б/у комплект, Лерида. <https://es.wallapop.com/item/lote-completo-lavanderia-autoservicio-1289899498>
43. Infoautónomos, Montar lavandería autoservicio. <https://www.infoautonomos.com/blog/montar-lavanderia-autoservicio/>
44. Google.es, «¿cuánto cuesta montar una lavandería autoservicio?» (14.11.2026). <https://www.google.es/search?q=%C2%BFcu%C3%A1nto+cuesta+montar+una+lavander%C3%ADa+autoservicio%3F&hl=es&gl=es>
45. AEF, La Wash новый член (11.11.2026). <https://www.aefranquicia.es/es-un-placer-dar-la-bienvenida-a-un-nuevo-socio-franquiciador-la-wash/>
46. La Wash, ventajas de la franquicia. <https://lawash.es/ventajas-de-la-franquicia-de-lavanderias-la-wash/>
47. franquicia.net, La Wash. <https://www.franquicia.net/sector/franquicias-de-limpieza-tintorerias-y-arreglos/la-wash/>
48. L'Express Franchise, Situación del mercado de lavanderías 2026. <https://lexpress-franchise.com/es/articulos/situacion-mercado-lavanderias-espana/>
49. L'Express Franchise, Speed Queen. <https://lexpress-franchise.com/es/franquicia/speed-queen/>
50. Emprendedores, Speed Queen 450 lavanderías (по сниппету). <https://emprendedores.es/uncategorized/speed-queen>
51. Franquicias Hoy, Las 10 mejores franquicias de lavandería. <https://www.franquiciashoy.es/rankings-detalle/las-10-mejores-franquicias-de-lavanderia-del-mercado>
52. OpenBlue24h, лендинг франшизы. <https://openblue24h.es/landing/>
53. OpenBlue24h, Pack Alagón (06.11.2026). <https://openblue24h.es/oferta-openblue24h-plan-expansion/>
54. abrirfranquicias.es, top franquicias lavandería (04.11.2026). <https://abrirfranquicias.es/top-franquicias-lavanderia-autoservicio/>
55. Bloomest Smart Laundry. <https://www.bloomestlaundry.es/>
56. Ecolaundry, franquicia. <https://ecolaundry.es/franquicia-lavanderia/>
57. Franquicias al Día, Open Wash (по сниппету). <https://www.franquiciasaldia.es/franquicias/franquicias-de-limpieza-tintorerias-arreglos/Franquicia-open-wash-negocio/>
58. L'Express Franchise, Lavalux. <https://lexpress-franchise.com/es/franquicia/lavalux/>
59. Emprendedores, Lavalux. <https://emprendedores.es/buscador-franquicias/lavalux/>
60. Emprendedores, Jeff (по сниппету). <https://emprendedores.es/buscador-franquicias/jeff/>
61. flander.es. <https://flander.es/>
62. Google.es, «lavandería autoservicio flander valencia». <https://www.google.es/search?hl=es&gl=es&q=lavander%C3%ADa%20autoservicio%20flander%20valencia>
63. AEF, Informe 2023 (копия Cajamar). <https://www.cajamar.es/storage/documents/informe-aef-2023-f0a39.pdf>
64. AEF, Informe 2024 (копия Cajamar). <https://www.cajamar.es/storage/documents/9351/informe-aef-la-franquicia-en-espana-2024.pdf>
65. AEF, Informe La Franquicia en España 2026 (PDF). <https://www.aefranquicia.es/wp-content/uploads/2026/07/Informe-Franquicias-2026_V5.pdf>
66. Economía3, 01.07.2025 (по сниппету). <https://economia3.com/2025/07/01/699693-de-las-lavanderias-al-vending-el-auge-de-los-negocios-que-funcionan-solos/>
67. ASEST, Tormo: franquicias de lavanderías y tintorerías (по сниппету). <https://asest.es/story/franquicias-de-lavanderias-y-tintorerias/>
68. SomosBiz, El negocio de las lavanderías (по сниппету). <https://somosbiz.substack.com/p/el-negocio-de-las-lavanderias>
69. eInforma, CNAE 96.10 (по сниппету). <https://www.einforma.com/informes-sectoriales/cnae-9610-empresas-lavado-y-limpieza-de-prendas-de-tela-y-de-piel>
70. DBK, Lavanderías industriales 2026 (17.03.2026). <https://www.dbk.es/en/detalle-nota/lavanderias-industriales-2026>
71. OCU, Lavanderías autoservicio (22.01.2026). <https://www.ocu.org/electrodomesticos/lavadora/noticias/lavanderias-autoservicio>
72. INE, tabla 2942 (EOH). <https://www.ine.es/jaxiT3/Tabla.htm?t=2942>
73. Hosteltur, VUT −10,7 % (по сниппету). <https://www.hosteltur.com/177127_la-segunda-mayor-caida-de-viviendas-turisticas-en-espana-107-menos-en-mayo.html>
74. eldiario.es, plazas en residencias (по сниппету). <https://www.eldiario.es/sociedad/faltan-50-000-plazas-residencias-mayores-atender-grandes-dependientes_1_12908791.amp.html>
75. brainsre.news, JLL residencias de estudiantes (по сниппету). <https://brainsre.news/residencia-estudiantes-piso-alquiler-sale-mas-barato/>
76. que.es, déficit alojamiento universitario (Savills, по сниппету). <https://www.que.es/2026/07/17/deficit-alojamiento-universitario-espana/>
77. Revolution Laundry / Wash ME. <https://www.revolution-laundry.es/>
78. Ayuntamiento de Valencia, Requisitos higiénico-sanitarios autoservicios de lavandería (PDF, по сниппету). <https://apigobiernoabiertortod.valencia.es/documents/20142/377518/REQUISITOS%2520HIGI%25C3%2589NICOS%2520SANITARIOS%2520PARA%2520LA%2520APERTURA%2520AUTOSERVICIOS%2520DE%2520LAVANDERIA.pdf/37df1703-2900-fc9c-c13e-0415034b8b05>
79. Electrolux Professional, Acuerdos de servicio. <https://www.electroluxprofessional.com/es/customer-care/acuerdos-de-servicio/>
80. Electrolux Professional, Reposición Rápida. <https://www.electroluxprofessional.com/es/equipamiento-cocinas-profesionales/reposicion-rapida-maquinaria/>
81. Electrolux Professional, My Professional (зона партнёров за логином). <https://www.electroluxprofessional.com/es/my-professional/>
82. Speed Queen, Garantía. <https://speedqueencommercial.com/es/support/garantia/>
83. lavanderiasinfranquicia.es. <https://www.lavanderiasinfranquicia.es/>
84. Подсказки Google «lavadora industrial» (firefox). <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadora+industrial>
85. Подсказки Google «lavadora industrial 13 kg». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+13+kg>
86. Подсказки Google «secadora industrial segunda mano». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=secadora+industrial+segunda+mano>
87. Подсказки Google «lavadora de monedas». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+de+monedas>
88. Подсказки Google «montar lavanderia». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=montar+lavanderia>
89. Подсказки Google «cuanto cuesta montar una lavanderia». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=cuanto+cuesta+montar+una+lavanderia>
90. Подсказки Google «lavadora industrial precio». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+precio>
91. Google.es, «precio lavadora industrial 20 kg». <https://www.google.es/search?hl=es&gl=es&q=precio%20lavadora%20industrial%2020%20kg>
92. MediaMarkt, lista «lavadora industrial». <https://www.mediamarkt.es/eu/list/lavadora-industrial>
93. Подсказки Google «lavadora industrial para gimnasio» (пусто). <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+para+gimnasio>
94. Подсказки Google «lavadora industrial para». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+industrial+para>
95. Подсказки Google «lamalux». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lamalux>
96. Подсказки Google «rentadora industrial». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=rentadora+industrial>
97. Gavinox, Lavadora industrial precio. <https://gavinox.es/blog/lavado/lavadora-industrial-precio-guia-de-costes-y-opciones-disponibles>
98. Подсказки Google «lavadora semi industrial». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavadora+semi+industrial>
99. Подсказки Google «marcas de lavadoras industriales». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=marcas+de+lavadoras+industriales>
100. Google.es, «mejores marcas de lavadoras industriales». <https://www.google.es/search?hl=es&gl=es&q=mejores%20marcas%20de%20lavadoras%20industriales>
101. Google.es, «franquicia lavandería autoservicio». <https://www.google.es/search?hl=es&gl=es&q=franquicia%20lavander%C3%ADa%20autoservicio>
102. Google.es, «cuántas lavadoras necesita una lavandería autoservicio». <https://www.google.es/search?hl=es&gl=es&q=cu%C3%A1ntas%20lavadoras%20necesita%20una%20lavander%C3%ADa%20autoservicio>
103. Google.es, «rentabilidad lavandería autoservicio». <https://www.google.es/search?hl=es&gl=es&q=rentabilidad%20lavander%C3%ADa%20autoservicio>
104. Google.es, «maquinaria lavandería autoservicio llave en mano». <https://www.google.es/search?hl=es&gl=es&q=maquinaria%20lavander%C3%ADa%20autoservicio%20llave%20en%20mano>
105. Google.es, «lavadoras industriales Valencia». <https://www.google.es/search?hl=es&gl=es&q=lavadoras%20industriales%20Valencia>
106. Google.es, «lavadora industrial para hotel». <https://www.google.es/search?hl=es&gl=es&q=lavadora%20industrial%20para%20hotel>
107. Google AI Mode, «mejores proveedores de lavadoras industriales en España…». <https://www.google.es/search?hl=es&gl=es&udm=50&q=%C2%BFCu%C3%A1les+son+los+mejores+proveedores+de+lavadoras+industriales+en+Espa%C3%B1a+para+una+lavander%C3%ADa+autoservicio%3F>
108. Bing, «mejores proveedores de lavadoras industriales en España». <https://www.bing.com/search?q=mejores%20proveedores%20de%20lavadoras%20industriales%20en%20Espa%C3%B1a&setlang=es&cc=ES>
109. Google.es, «lamalux lavadoras industriales». <https://www.google.es/search?hl=es&gl=es&q=lamalux%20lavadoras%20industriales>
110. Google Search Central, AI features and your website. <https://developers.google.com/search/docs/appearance/ai-features>
111. Google Search Central, Optimizing your website for generative AI features. <https://developers.google.com/search/docs/fundamentals/ai-optimization-guide>
112. TechWyse, дата гайда Google и Lighthouse 13.3. <https://www.techwyse.com/news/ai-search/google-ai-search-optimization-guide-llms-txt-lighthouse-audit>
113. Search Engine Journal, Google's llms.txt guidance (20.05.2026). <https://www.searchenginejournal.com/googles-llms-txt-guidance-depends-on-which-product-you-ask>
114. Ahrefs, llms.txt study (15.06.2026). <https://ahrefs.com/blog/llmstxt-study/>
115. Ahrefs, AI Overview brand correlation (26.05.2025). <https://ahrefs.com/blog/ai-overview-brand-correlation/>
116. Ahrefs, AI Overview citations vs top-10 (02.03.2026). <https://ahrefs.com/blog/ai-overview-citations-top-10>
117. Aggarwal et al., GEO: Generative Engine Optimization (KDD 2024). <https://arxiv.org/html/2311.09735v3>
118. Search Engine Journal, Bing adds GEO to guidelines (27.02.2026). <https://www.searchenginejournal.com/bing-adds-geo-to-official-guidelines-expands-ai-abuse-definitions/568442/>
119. OpenAI, Overview of OpenAI crawlers. <https://developers.openai.com/api/docs/bots>
120. Perplexity, Perplexity crawlers. <https://docs.perplexity.ai/guides/bots>
121. Wikidata:Notability. <https://www.wikidata.org/wiki/Wikidata:Notability>
122. Google Ads, Performance Max best practices for lead generation. <https://support.google.com/google-ads/answer/13775965?hl=en>
123. Google Ads, Demand Gen campaign performance guide. <https://support.google.com/google-ads/answer/16797388?hl=en>
124. Google Ads, Customer Match policy. <https://support.google.com/adspolicy/answer/6299717?hl=en>
125. GA4, recommended events. <https://developers.google.com/analytics/devguides/collection/ga4/reference/events?client_type=gtag>
126. Cloudflare Workers, pricing. <https://developers.cloudflare.com/workers/platform/pricing/>
127. Google Ads, About enhanced conversions for leads. <https://support.google.com/google-ads/answer/15713840?hl=en>
128. Google Developers, Consent mode overview. <https://developers.google.com/tag-platform/security/concepts/consent-mode>
129. Google Ads, About message assets. <https://support.google.com/google-ads/answer/14888522?hl=en>
130. Google, EU user consent policy. <https://www.google.com/about/company/user-consent-policy/>
131. Google Ad Manager, consent management requirements for publishers. <https://support.google.com/admanager/answer/13554116?hl=en>
132. Google CMP Partner Program. <https://cmppartnerprogram.withgoogle.com/>
133. Google Ads, About consent mode. <https://support.google.com/google-ads/answer/10000067?hl=en>
134. Cookiebot, Google signals / ad_storage, июнь 2026. <https://www.cookiebot.com/en/google-signals-ad-storage-consent-mode-june-2026/>
135. Pandectes, Google Analytics / Ads update June 15 (иная трактовка). <https://pandectes.io/blog/google-analytics-google-ads-update-key-actions-to-take-before-june-15/>
136. CookieYes, pricing. <https://www.cookieyes.com/pricing/>
137. Cookiebot, pricing. <https://www.cookiebot.com/en/pricing/>
138. CookieHub, pricing. <https://www.cookiehub.com/pricing>
139. Statista, Spain search advertising CPC 2024 (пейвол). <https://www.statista.com/statistics/1243710/spain-search-advertising-cpc/>
140. LocaliQ, 2026 Search Advertising Benchmarks. <https://localiq.com/blog/search-advertising-benchmarks/>
141. Adwave, cost per click by industry (по сниппету). <https://adwave.com/resources/cost-per-click-by-industry>
142. Подсказки Google «lavanderia autoservicio». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavanderia+autoservicio>
143. Подсказки Google «lavanderia autoservicio traspaso». <https://suggestqueries.google.com/complete/search?client=chrome&hl=es&gl=es&q=lavanderia+autoservicio+traspaso>
144. Подсказки Google «lavanderia para hoteles ». <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavanderia%20para%20hoteles%20>
145. Подсказки Google «lavanderia industrial madrid». <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavanderia%20industrial%20madrid>
146. Google Ads, About Quality Score. <https://support.google.com/google-ads/answer/6167118?hl=en>
147. Google Ads, About Ad Rank. <https://support.google.com/google-ads/answer/1752122?hl=en>
148. Google Ads, Landing page experience. <https://support.google.com/google-ads/answer/1659694?hl=en>
149. Google Ads, Advertiser verification. <https://support.google.com/adspolicy/answer/9703665?hl=en>
150. Google Ads, Trademarks policy. <https://support.google.com/adspolicy/answer/6118?hl=en>
151. Legal Today, STS 320/2022 (24.06.2022). <https://www.legaltoday.com/practica-juridica/derecho-mercantil/mercantil/sancionada-empresa-por-incluir-la-marca-de-la-competencia-en-google-adwords-2022-06-24/>
152. ECIJA, STS 94/2017 (Orona vs Citylift). <https://www.ecija.com/actualidad-insights/sentencia-del-tribunal-supremo-uso-la-marca-competidor-servicio-adwords-google/>
153. Cloudflare Workers, limits. <https://developers.cloudflare.com/workers/platform/limits/>
154. Cloudflare Workers, static assets billing and limitations. <https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/>
155. Cloudflare Pages, limits. <https://developers.cloudflare.com/pages/platform/limits/>
156. Vercel, Terms of Service §4. <https://vercel.com/legal/terms>
157. GitHub Pages, limits. <https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits>
158. Netlify, pricing. <https://www.netlify.com/pricing/>
159. Netlify, billing FAQ (по сводке поиска). <https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/billing-faq-for-credit-based-plans/>
160. Cloudflare DNS, full setup. <https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/>
161. Cloudflare, redirect www to root. <https://developers.cloudflare.com/rules/url-forwarding/examples/redirect-www-to-root/>
162. RFC 9110, HTTP Semantics. <https://www.rfc-editor.org/rfc/rfc9110.txt>
163. Google Search Central, HTTP status codes. <https://developers.google.com/search/docs/crawling-indexing/http-network-errors>
164. Google Search Central, Site moves with URL changes. <https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes>
165. Wayback CDX, lamalux.es. <https://web.archive.org/cdx/search/cdx?url=lamalux.es&matchType=domain&output=json&fl=original,statuscode,timestamp,mimetype&limit=5000>
166. lamalux.es, wp-sitemap.xml. <https://lamalux.es/wp-sitemap.xml>
167. lamalux.com/es/. <https://lamalux.com/es/>
168. lamalux.com, wp-sitemap.xml. <https://lamalux.com/wp-sitemap.xml>
169. RGPD art. 13. <https://gdpr-info.eu/art-13-gdpr/>
170. BOE, LOPDGDD. <https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673>
171. Google Business Profile guidelines. <https://support.google.com/business/answer/3038177?hl=en>
172. Google Business Profile, verification. <https://support.google.com/business/answer/7107242?hl=en>
173. Google Business Profile, video verification. <https://support.google.com/business/answer/14271705?hl=en>
174. Google, Contenido prohibido y restringido (reseñas). <https://support.google.com/contributionpolicy/answer/7400114?hl=es>
175. Google Search Central, FAQPage (журнал изменений). <https://developers.google.com/search/docs/appearance/structured-data/faqpage>
176. Google Search Central, Product snippet. <https://developers.google.com/search/docs/appearance/structured-data/product-snippet>
177. Google Search Central, Intro to structured data. <https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data>
178. Meta, Onboarding business app users (coexistence). <https://developers.facebook.com/docs/whatsapp/embedded-signup/custom-flows/onboarding-business-app-users>
179. Meta, WhatsApp pricing. <https://developers.facebook.com/docs/whatsapp/pricing>
180. Google Ads, Google forwarding number. <https://support.google.com/google-ads/answer/2382961?hl=en>
181. Hackceleration, software de call tracking 2026. <https://hackceleration.com/es/labs/mejor/software-call-tracking>
182. Google Search Central, Localized versions. <https://developers.google.com/search/docs/specialty/international/localized-versions>
183. BOE-A-2023-11022, Ley 11/2023. <https://www.boe.es/buscar/act.php?id=BOE-A-2023-11022>
184. lamalux.es, WordPress REST API. <https://lamalux.es/wp-json/>
185. lamalux.es, REST API pages (видны пользователь admin и 2 страницы). <https://lamalux.es/wp-json/wp/v2/pages?per_page=100&_fields=id,link,slug,status,title,modified>
186. Europages, lavadoras industriales España. <https://www.europages.es/empresas/espa%C3%B1a/lavadoras%20industriales.html>
187. Visable, Europages (тарифы). <https://www.visable.com/en_uk/magazine/tips-strategies/europages-the-right-platform-for-international-b2b-business>
188. proveedores.com, Equipos de lavandería industrial. <https://www.proveedores.com/equipos-de-lavanderia-industrial>
189. proveedores.com, Equipos de lavandería industrial Valencia. <https://proveedores.com/equipos-de-lavanderia-industrial/valencia>
190. Franquicias Hoy, rankings / форма. <https://www.franquiciashoy.es/rankings>
191. Emprendedores, Cuánto cuesta abrir una franquicia de lavandería. <https://emprendedores.es/franquicias/analisis-sectoriales/cuanto-cuesta-abrir-una-franquicia-de-lavanderia/>
192. empresite, Lavanderías Industriales Flander. <https://empresite.eleconomista.es/LAVANDERIAS-INDUSTRIALES-FLANDER.html>
193. QDQ. <https://www.qdq.com/>
194. BeeDigital, Páginas Amarillas. <https://beedigital.es/en/products/yellow-and-white-pages>
195. ASEST, plan de negocio tintorería (упоминание FETYL). <https://asest.es/story/plan-negocio-tintoreria/>
196. Ayuntamiento de Madrid, Código de buenas prácticas tintorerías y lavanderías (PDF). <https://madrid.es/UnidadesDescentralizadas/Consumo/EspecialInformativo/BuenasPracticas/Ficheros%20CBP/CodigosPDF/2022_CBP_TyL.pdf>
197. AFEHC, Directorio 2026 (PDF). <https://media.timtul.com/media/web_afehc/Directorio%20para%20web%20_Afehc2026_20251014075217.pdf>
198. ICEX, convocatoria Sirha 2025 (PDF). <https://www.icex.es/content/dam/icex/centros/icex-central/documentos/2025/37-convocatoria-sirha-2025.pdf>
199. HIP – Horeca Professional Expo. <https://www.expohip.com/en/>
200. HIP 2027, пресс-релиз (PDF, июнь 2026). <https://www.expohip.com/app/uploads/sites/2/2026/06/hip-2027-da-un-salto-para-impulsar-una-nueva-etapa-para-la-hosteleria-mas-competitiva-digital-y-rentable.pdf>
201. Emprendedores, FranquiShop 2026. <https://emprendedores.es/franquicias/franquicias-actualidad/franquishop-celebrara-en-ifema-madrid-la-mayor-edicion-de-su-feria-de-franquicias/>
202. IFEMA, Franquishop. <https://www.ifema.es/franquishop>
203. IFEMA, Expofranquicia. <https://www.ifema.es/expofranquicia>
204. EventsEye, Hostelco. <https://www.eventseye.com/ferias/f-hostelco-1244-3.html>
205. Messe Frankfurt, Texcare 2028 (PR 16.04.2026). <https://www.messefrankfurt.com/content/dam/messefrankfurt-redaktion/texcare/2028/press/press-releases/20260416-txc2028-neue-leitung-en.pdf>
206. CINET, EXPOdetergo 2026. <https://www.cinet-online.com/expodetergo-international-2026-sustainability-technology-artificial-intelligence-and-digitalization-at-the-heart-of-the-event/>
207. YouTube, Electrolux Professional. <https://www.youtube.com/@electroluxprofessionalglobal>
208. YouTube, Speed Queen Commercial. <https://www.youtube.com/@SpeedQueenCommercial>
209. YouTube, Girbau. <https://www.youtube.com/@girbaugroup>
210. YouTube, Fagor Professional. <https://www.youtube.com/@FagorProfessional>
211. YouTube, Domus Laundry. <https://www.youtube.com/@DomusLaundry>
212. YouTube, La Wash. <https://www.youtube.com/@LaWash>
213. YouTube, Primer Laundry. <https://www.youtube.com/@PrimerLaundry>
214. Cuatrecasas, publicidad vía influencers: criterios del Jurado de Autocontrol (09.11.2026). <https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/publicidad-via-influencers-criterios-jurado-autocontrol>
215. Emprendedores, comunicado de empresa IPSO. <https://emprendedores.es/comunicados-de-empresa/ipso-eficiencia-e-higiene-en-lavanderias-para-hoteles-y-centros-sanitarios/>
216. merca2, gran negocio lavanderías (11.10.2025). <https://www.merca2.es/2025/10/11/gran-negocio-lavanderias-2240123/>
217. Franquicias al día, 18 % anual de rentabilidad (2019). <https://www.franquiciasaldia.es/noticias/2019-11-26/el-negocio-de-una-lavanderia-autoservicio-genera-un-18-anual-de-rentabilidad-sobre-la-inversion/>
218. Alimarket, Informe 2025 de Lavandería y Textil Sanitario. <https://www.alimarket.es/sanidad/informe_amp/406793/informe-2025-de-lavanderia-y-textil-sanitario-en-espana>
219. El Independiente, tintorería tradicional (19.05.2026). <https://www.elindependiente.com/eli/2026/05/19/la-tintoreria-tradicional-ante-su-mayor-disrupcion-en-decadas/amp/>
220. Cuatrecasas, reseñas y art. 27 LCD (08.03.2024). <https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/resenas-reventa-entradas-nuevos-tipos-art-27-lcd>
221. PwC, Ley 10/2025 de servicios de atención a la clientela. <https://periscopiofiscalylegal.pwc.es/ley-10-2025-de-26-de-diciembre-por-la-que-se-regulan-los-servicios-de-atencion-a-la-clientela/>
222. BOE-A-2025-26698, Ley 10/2025. <https://boe.es/boe/dias/2025/12/27/pdfs/BOE-A-2025-26698.pdf>
223. Menorca.info, Ley 10/2025 (другая дата вступления). <https://www.menorca.info/actualidad/dudas-respuestas/2026/06/05/2642915/adios-largas-esperas-telefonicas-ley-confirma-podran-pasar-mas-minutos-antes-atiendan.html>
224. CaixaBank, Renting (PDF, по сниппету). <https://caixabank.cat/deployedfiles/particulares/Estaticos/textos/Renting.pdf>
225. Girbau, кейс Autoservicio Nature Málaga (PDF). <https://www.girbau.com/hubfs/WEB/Solutions/Case_Studies/Self-Service/1802-Autoservicio-Nature_Malaga-P03312-es.pdf>
226. INAP, сводка RD 638/2026. <https://laadministracionaldia.inap.es/noticia.asp?id=1268185>
227. El Español, 29.07.2026 (по сниппету). <https://www.elespanol.com/cocinillas/20260729/oficial-bares-restaurantes-podran-solicitar-ayudas-eur-renovar-equipos-septiembre/1003744336693_0.html>
228. BOE, RD 638/2026. <https://www.boe.es/eli/es/rd/2026/07/29/638>
229. Подсказки Google «lavadora industrial para hotel madrid» (пусто). <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadora%20industrial%20para%20hotel%20madrid>
230. Подсказки Google «maquinaria lavanderia valencia» (пусто). <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=maquinaria%20lavanderia%20valencia>
231. Подсказки Google «lavadoras industriales madrid». <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadoras%20industriales%20madrid>
232. Подсказки Google «lavadoras industriales granada» (пусто). <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadoras%20industriales%20granada>
233. Подсказки Google «traspaso lavanderia autoservicio valencia». <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=traspaso%20lavanderia%20autoservicio%20valencia>
234. Подсказки Google «montar lavanderia autoservicio ». <https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=montar%20lavanderia%20autoservicio%20>
235. Girbau, sector sitemap. <https://www.girbau.com/es-es/sector_post-sitemap.xml>
236. Lavatur, sitemap.xml. <https://lavatur.com/sitemap.xml>
237. Electrolux Professional, pequeños hoteles y restaurantes. <https://www.electroluxprofessional.com/es/tu-negocio/pequenos-negocios/pequenos-hoteles-y-restaurantes/>
238. Bloomest, provincia sitemap. <https://www.bloomestlaundry.es/provincia-sitemap.xml>
239. proveedores.com, Lavadoras Sevilla. <https://proveedores.com/lavadoras/sevilla>
240. Páginas Amarillas, maquinaria para limpieza industrial Valencia. <https://www.paginasamarillas.es/a/maquinaria-para-limpieza-industrial/valencia/>
241. Wallapop, lavadora industrial Sevilla. <https://es.wallapop.com/electrodomesticos/lavadora-industrial/sevilla>
242. Google Search Central, Spam policies. <https://developers.google.com/search/docs/essentials/spam-policies>
243. Google Search Central Blog, March 2024 core update and spam policies. <https://developers.google.com/search/blog/2024/03/core-update-spam-policies>
244. Google Search Central Blog, A new resource for optimizing (05/2026). <https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing>
245. Google Search Status Dashboard, Ranking history. <https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history>
246. Google Search Status Dashboard, November 2026 core update. <https://status.search.google.com/incidents/WLxcJyC6jMWMfryxsKMc>
247. Google Search Central Blog, site reputation abuse update (08/2026). <https://developers.google.com/search/blog/2026/08/update-site-reputation-policy>
248. Search Engine Roundtable, two sites (24.05.2019). <https://www.seroundtable.com/google-two-for-one-27618.html>
249. Search Engine Journal, Mueller on two sites (19.04.2024). <https://www.searchenginejournal.com/google-answers-whether-having-two-sites-affects-rankings/514335/>
250. Google Ads policy, Abusing the ad network (Unfair advantage). <https://support.google.com/adspolicy/answer/6020954>
251. Search Engine Journal, Unfair advantage policy update (30.03.2025). <https://www.searchenginejournal.com/google-updates-unfair-advantage-policy-advertisers-react/543210/>
252. INE, tabla 75198 (EOH por puntos turísticos). <https://www.ine.es/jaxiT3/Tabla.htm?t=75198>
253. INE API, DATOS_TABLA/75198. <https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75198?nult=12>
254. INE, tabla 75197 (viajeros y pernoctaciones por puntos). <https://www.ine.es/jaxiT3/Tabla.htm?t=75197>
255. INE API, DATOS_TABLA/75197. <https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75197?nult=1>
256. INE, tabla 75193 (apartamentos turísticos por puntos). <https://www.ine.es/jaxiT3/Tabla.htm?t=75193>
257. INE API, DATOS_TABLA/75193. <https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75193?nult=12>
258. INE, tabla 75196 (campings por puntos). <https://www.ine.es/jaxiT3/Tabla.htm?t=75196>
259. INE API, DATOS_TABLA/75196. <https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75196?nult=12>
260. INE, tabla 46665 (albergues). <https://www.ine.es/jaxiT3/Tabla.htm?t=46665>
261. INE API, DATOS_TABLA/46665. <https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/46665?nult=1>
262. INE, tabla 39363 (viviendas turísticas por municipio). <https://www.ine.es/jaxiT3/Tabla.htm?t=39363>
263. INE API, DATOS_TABLA/39363 (tip=AM). <https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/39363?nult=1&tip=AM>
264. INE, tabla 48424 (OAT, experimental). <https://www.ine.es/jaxiT3/Tabla.htm?t=48424>
265. INE, DIRCE resultados. <https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736160707&menu=resultados&idp=1254735576550>
266. INE API, TABLAS_OPERACION/DIR. <https://servicios.ine.es/wstempus/js/ES/TABLAS_OPERACION/DIR>
267. Ministerio de Ciencia, Estadística de Estudiantes (SIIU). <https://www.ciencia.gob.es/Ministerio/Estadisticas/SIIU/Estudiantes.htm>
268. CSIC Envejecimiento en red, residencias por provincia. <https://envejecimientoenred.csic.es/estadisticas-sobre-residencias-distribucion-de-centros-y-plazas-residenciales-por-provincia/>
269. DEPORTEData, instalaciones deportivas. <https://www.educacionfpydeportes.gob.es/mc/deportedata/instalaciones/resultados.html>
270. Banco de España, ViME. <https://www.bde.es/webbe/es/estadisticas/recursos/visualizador-multilocalizacion-empresarial-vime.html>
271. datos.gob.es, Censo de locales Madrid. <https://datos.gob.es/catalogo/l01280796-censo-de-locales-sus-actividades-y-terrazas-de-hosteleria-y-restauracion>
272. Open Data BCN, Cens de locals en planta baixa. <https://opendata-ajuntament.barcelona.cat/data/dataset/cens-locals-planta-baixa-act-economica>
273. INE API, OPERACIONES_DISPONIBLES. <https://servicios.ine.es/wstempus/js/ES/OPERACIONES_DISPONIBLES>
274. Skello, Condiciones del Programa de Referidos. <https://www.skello.es/landing/condiciones-programa-referidos>
275. PayFit, Términos y Condiciones Referral Program. <https://payfit.com/es/terminos-condiciones-referral-program/>
276. Qamarero, Partners. <https://qamarero.com/partners/>
277. Imagina Energía, bases legales Plan Amigo (17.03.2026, PDF). <https://imaginaenergia.com/wp-content/uploads/2026/03/26_Bases-Legales_Plan-Amigo_ENCHUFADOS.pdf>
278. Speed Queen Franchise (США). <https://franchise.speedqueen.com/>
279. Iberley, consulta DGT V1840-24 (пересказ). <https://www.iberley.es/resoluciones/resolucion-vinculante-direccion-general-tributos-v1840-24-01-08-2024-11662606>
280. SuperContable, art. 75 RIRPF (RD 439/2007). <https://www.supercontable.com/informacion/impuesto_renta_IRPF/Articulo_75__Real_Decreto_439-2007-_de_30_de_marzo-_.html>
281. Declarando, facturar sin ser autónomo (22.05.2026). <http://declarando.es/facturas/multa-facturar-sin-ser-autonomo>
282. fiscal-impuestos.com, DGT V1161-25. <https://www.fiscal-impuestos.com/irpf-ganancia-patrimonial-productos-amazon-resenas>
283. BOE, Ley 37/1992 del IVA. <https://www.boe.es/buscar/act.php?id=BOE-A-1992-28740>
284. BOE, RD 1619/2012 (facturación). <https://www.boe.es/buscar/act.php?id=BOE-A-2012-14696>
285. Billeo, epígrafe IAE agentes comerciales. <https://www.billeo.es/blog/epigrafe-iae-agentes-comerciales-autonomos>
286. BOE, Estatuto de los Trabajadores. <https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430>
287. Consejo General de Gestores, STS 941/2025 (11.12.2025). <https://www.consejogestores.org/noticias/cuando-debe-darse-de-alta-en-el-reta-un-autonomo-con-ingresos-bajos-el-tribunal-supremo-lo-aclara/>
288. BOE, Ley 12/1992 (contrato de agencia). <https://www.boe.es/buscar/act.php?id=BOE-A-1992-12347>
289. elEconomista, «enviar a un amigo» sancionable (2008). <https://www.eleconomista.es/economia/noticias/485871/04/08/Ojo-al-enviar-datos-a-un-amigo-Proteccion-de-Datos-considera-que-es-sancionable.html>
290. Xavier Ribas, Enviar a un amigo (2012). <https://xribas.com/2012/06/13/enviar-a-un-amigo/>
291. Ramón y Cajal Abogados, newsletter 06/2016 (PDF). <https://www.ramonycajalabogados.com/sites/default/files/archivos/newsletter-redes_sociales_y_apps-070616.pdf>
292. AEPD, E/01085/2020 (Securitas Direct, archivo). <https://www.aepd.es/documento/e-01085-2020.pdf>
293. EUR-Lex, RGPD. <https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32016R0679>
294. BOE, Circular AEPD 1/2023. <https://www.boe.es/eli/es/cir/2023/06/26/1/con/20230628>
295. AEPD, nota de prensa sobre la Circular 1/2023. <https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/la-aepd-publica-la-circular-sobre-el-derecho-de-los-usuarios>
296. Conceptos Jurídicos, art. 286 bis CP. <https://www.conceptosjuridicos.com/codigo-penal-articulo-286-bis/>
297. BOE, Código Penal. <https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444>
298. Civil-Mercantil, art. 288 CP (по пересказу). <https://www.civil-mercantil.com/node/10384>
299. BOE, Ley 3/1991 de Competencia Desleal. <https://www.boe.es/buscar/act.php?id=BOE-A-1991-628>

### 12.2 Файлы проекта (локальные, только чтение)

F1. `/Users/anatoliymikhaylow/lamalux/work/research/research_notes/LamaLux план лидерства в Испании/ (8 заметок)`
F2. `/Users/anatoliymikhaylow/lamalux/site/ (проверка 14.11.2026 ≈03:00: find index.html, sitemap.xml, robots.txt, llms.txt)`
F3. `/Users/anatoliymikhaylow/lamalux/work/research/redirects.csv`
F4. `/Users/anatoliymikhaylow/lamalux/work/research/keywords.csv`
F5. `/Users/anatoliymikhaylow/lamalux/site/sectores/{hoteles,apartamentos-turisticos,lavanderia-autoservicio}/{ciudad}/ (17 страниц)`
F6. `/Users/anatoliymikhaylow/lamalux/site/maquinas/{lavadoras-con-monedero,secadoras-industriales-a-gas,por-capacidad}/ и site/guias/{cuanto-cuesta-montar-una-lavanderia-autoservicio,montar-lavanderia-autoservicio-con-o-sin-franquicia,lavadora-industrial-nueva-o-de-segunda-mano,plan-de-negocio-lavanderia-autoservicio,lavadora-industrial-o-domestica}/`
F7. `/Users/anatoliymikhaylow/lamalux/site/politica-de-cookies/index.html`
F8. `/Users/anatoliymikhaylow/lamalux/site/politica-de-privacidad/index.html`
F9. `/Users/anatoliymikhaylow/lamalux/site/_redirects`
F10. `/Users/anatoliymikhaylow/lamalux/site/_headers`
F11. `/Users/anatoliymikhaylow/lamalux/deploy/nginx-lamalux.conf`
F12. `/Users/anatoliymikhaylow/lamalux/site/sitemap.xml`
F13. `/Users/anatoliymikhaylow/lamalux/site/programa-de-referidos/index.html`
F14. `/Users/anatoliymikhaylow/lamalux/site/franquicia/index.html`
F15. `/Users/anatoliymikhaylow/lamalux/src/site/app.js`
F16. `/Users/anatoliymikhaylow/lamalux/src/build_site.py`
F17. `/Users/anatoliymikhaylow/lamalux/site/aviso-legal/index.html`
F18. `/Users/anatoliymikhaylow/lamalux/work/research/google_ads_plan.md`
F19. `/Users/anatoliymikhaylow/lamalux/ВОПРОСЫ_КЛИЕНТУ.md`
F20. `/Users/anatoliymikhaylow/lamalux/README.md`
F21. `/Users/anatoliymikhaylow/lamalux/site/llms.txt`
F22. `/Users/anatoliymikhaylow/lamalux/src/site/index.html`
F23. `/Users/anatoliymikhaylow/lamalux/src/site/_foot.html`
