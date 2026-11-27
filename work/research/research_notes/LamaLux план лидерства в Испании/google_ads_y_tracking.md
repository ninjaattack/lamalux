# Google Ads и трекинг конверсий для LamaLux (Испания, B2B), состояние на 14.11.2026

Контекст: lamalux.es, статический сайт без бэкенда (241 URL в site/sitemap.xml на 14.11.2026; /sectores/ и /franquicia/ ещё в работе). Конверсии: квиз-попап, форма, кнопки WhatsApp, tel:-ссылки, PDF-каталог. Аккаунты Google Ads и Keyword Planner в этом исследовании не открывались. Даты документов Google указаны там, где их видно; у большинства справок Google даты обновления нет (только футер ©2026).

## 1. Структура кампаний: Search по нишам и продуктам, франшиза, бренд, бренды конкурентов, PMax/Demand Gen/YouTube, ремаркетинг, гео, расписание, типы соответствия, минус-слова

### Takeaway
На старте разумно запустить только Search: ниши, продукты, франшиза/llave en mano и бренд, с таргетингом «Presencia» на всю Испанию. Ставки на чужие торговые марки Google как ключевые слова не ограничивает. Но в Испании Верховный суд как минимум раз признал такую закупку нарушением (STS 320/2022), поэтому кампанию на конкурентов стоит запускать только после консультации с юристом, а марку конкурента нельзя упоминать в тексте объявления. PMax и Demand Gen требуют объёма конверсий и бюджета, которых у нового аккаунта нет: Demand Gen — бюджет не меньше 10× целевой CPA и от 50 конверсий. Customer Match для таргетинга недоступен до 90 дней истории и лайфтайм-расходов больше 50 000 USD.

### Cited Findings
**Торговые марки (политика Google)**
- Google Ads и DV360 не ограничивают использование чужих торговых марок как ключевых слов. Ограничения касаются только текста объявления, причём марка должна стоять в самом объявлении, а не только на посадочной. Марка во втором уровне домена в display URL тоже не ограничивается. — [Google Ads Trademarks policy](https://support.google.com/adspolicy/answer/6118?hl=en)
- Марку в тексте объявления могут использовать реселлеры (посадочная «primarily dedicated to selling…», включая запчасти и совместимые товары, с ценами и возможностью покупки), информационные сайты и те, кто использует слово в его обычном описательном значении. Ограничиваются объявления прямого конкурента и использование, которое вводит в заблуждение. — [Google Ads Trademarks policy](https://support.google.com/adspolicy/answer/6118?hl=en)
- Жалобы владелец марки подаёт через «Report Content On Google». Они принимаются против конкретных рекламодателей, определяемых по URL, и только в странах и отраслях, где владелец подтвердил права. Ограничение обычно распространяется на все объявления с тем же доменом второго уровня в final URL. Перед приостановкой аккаунта Google предупреждает минимум за 7 дней. — [Google Ads Trademarks policy](https://support.google.com/adspolicy/answer/6118?hl=en)

**Торговые марки (право Испании и ЕС)**
- STS 320/2022 от 20.04.2022 (Sala 1ª): Верховный суд оставил в силе решение о нарушении прав на марку против сети франчайзинговых стоматологических клиник, которая купила марку конкурента как ключевое слово. Суд сослался на дело CJEU Google France (23.03.2010): объявления не позволяли среднему пользователю понять, исходят ли услуги от владельца марки или от третьего лица, и это нарушало функцию указания происхождения. Ущерб (art. 43.5 Ley de Marcas) посчитали по обороту всех услуг, рекламировавшихся с этой марки, а не только по продажам, связанным с объявлениями. — [Legal Today, 24.06.2022](https://www.legaltoday.com/practica-juridica/derecho-mercantil/mercantil/sancionada-empresa-por-incluir-la-marca-de-la-competencia-en-google-adwords-2022-06-24/)
- STS 94/2017 (Orona vs Citylift): использование марки конкурента, по крайней мере известной («notoria o renombrada»), как ключевого слова суд признал оправданным, поскольку оно предлагает альтернативу. Суд указал, что Ley de Competencia Desleal не применяется к поведению, полностью охваченному законом о марках. STS 105/2016 (Masaltos) — первое такое дело в Испании, решённое по доктрине CJEU (Google France, Interflora). — [ECIJA, нота о STS](https://www.ecija.com/actualidad-insights/sentencia-del-tribunal-supremo-uso-la-marca-competidor-servicio-adwords-google/); [Legal Today, 2016](https://www.legaltoday.com/practica-juridica/derecho-mercantil/mercantil/el-uso-de-las-marcas-ajenas-como-keywords-en-buscadores-de-internet-a-tenor-de-la-ultima-jurisprudencia-2016-07-08/) (полные тексты в CENDOJ я не открывал)

**Performance Max для лидогенерации (Google)**
- Google рекомендует лид-цели (Contact, Submit Lead Form, Request Quote, Qualified Lead, Converted Lead), для которых действует «enhanced protections against invalid lead activity», оптимизацию на более глубокие этапы воронки и ставки только на один этап воронки: несколько этапов в одной tCPA «can be duplicative». — [Performance Max best practices for lead generation](https://support.google.com/google-ads/answer/13775965?hl=en)
- Для value-стратегий цель должна быть ближе всего к сделке и набирать не меньше 15 конверсий за 30 дней. Обучение занимает 1–2 недели, при сложной настройке или малом объёме — до 6 недель. Объявления с Ad Strength «Excellent» в среднем дают на 6% больше конверсий. — [там же](https://support.google.com/google-ads/answer/13775965?hl=en)
- Против спам-лидов Google советует квалифицирующие вопросы, reCAPTCHA и серверную валидацию. Для контроля — brand exclusions, минус-слова на уровне кампании или аккаунта, отключение Final URL expansion и исключение площадок. — [там же](https://support.google.com/google-ads/answer/13775965?hl=en)
- Гео: если приходят лиды из-за пределов целевых зон, Google советует сменить «Presence or interest» на «Presence: People in or regularly in your included locations». — [там же](https://support.google.com/google-ads/answer/13775965?hl=en)
- Мнение практиков: если больше 50% трафика или конверсий PMax приходится на брендовые запросы, стоит рассмотреть brand exclusions. Для бренда рекомендуют отдельную Search-кампанию, потому что внутри PMax нельзя задать разные ставки для бренда и небренда. — [Search Engine Land](https://searchengineland.com/performance-max-brand-exclusions-395439)

**Demand Gen / YouTube (Google)**
- Справка Demand Gen: дневной бюджет «at least 10 times your target CPA», кампании нужно «at least 50 conversions», первый месяц не вносить резких изменений, после изменения ждать 30–50 конверсий. Мелкие действия рекомендуется отслеживать как non-biddable. — [Demand Gen campaign performance guide](https://support.google.com/google-ads/answer/16797388?hl=en)
- Другие страницы Google называют для tCPA-кампаний 15× и 20× tCPA, то есть цифры у Google расходятся. Search Engine Land пишет, что Demand Gen требует больших бюджетов и может не подойти небольшим кампаниям. — по выдаче поиска: [Fix Demand Gen low budget](https://support.google.com/google-ads/answer/14718973), [Search Engine Land](https://searchengineland.com/google-demand-gen-campaigns-migration-and-best-practices-433014) (сами страницы я не открывал, цифры 15× и 20× взяты из сниппетов)

**Ремаркетинг и Customer Match**
- Customer Match: для настройки «Targeting» и ручных корректировок ставок нужны 90 дней истории в Google Ads и лайфтайм-расходы больше 50 000 USD. Любой аккаунт без нарушений политик может использовать списки только в режиме «Observation» и для исключений. Чтобы список оставался пригодным, в нём должно быть не меньше 100 участников, добавленных или обновлённых за последние 540 дней. Для EEA, UK и CH сопоставление по IP и времени не поддерживается. Нужны согласия по EU User Consent Policy и раскрытие передачи данных в политике конфиденциальности. — [Customer Match policy](https://support.google.com/adspolicy/answer/6299717?hl=en)
- Минимальный размер аудиторий для Search и YouTube снижен до 100 активных пользователей за 30 дней. — [Search Engine Roundtable](https://www.seroundtable.com/google-ads-lowers-customer-lists-40648.html); [Search Engine Land](https://searchengineland.com/google-slashes-customer-match-list-minimums-in-search-campaigns-to-100-users-455912) (вторичные источники, справку Google я не открывал)
- Если пользователь отказал в `ad_personalization`, функции ремаркетинга и персонализированной рекламы не получают данных. — [Consent mode overview (Google Developers)](https://developers.google.com/tag-platform/security/concepts/consent-mode)

**Message assets (WhatsApp в объявлениях)**
- Message assets добавляют к RSA кнопку перехода в мессенджер (WhatsApp или SMS). Работают в Search и PMax. Статус: «currently in beta», функция может быть доступна не всем аккаунтам. Требования: хорошая история соблюдения политик, подходящая вертикаль, пройденная верификация рекламодателя. Заголовок не должен упоминать мессенджер. Новым рекламодателям показы могут временно ограничивать. — [About message assets](https://support.google.com/google-ads/answer/14888522?hl=en)
- На iOS WhatsApp message ads показываются только в ограниченном списке стран (в обрезанном сниппете видны Argentina, Austria, Belgium, Brazil, Chile, Colombia, Costa Rica…). Есть ли там Испания, по официальной странице подтвердить не удалось. — [About message assets (сниппет поиска)](https://support.google.com/google-ads/answer/14888522?hl=en)
- С конца октября 2025 message assets нужно верифицировать, иначе они получают статус «desaprobados». — [DataSlayer](https://www.dataslayer.ai/es/blog/google-ads-message-assets-2025) (вторичный источник)

### Inferences
**Предлагаемая структура аккаунта** (рекомендация на основе источников выше; все названия условные)
1. `ES | Search | Marca`: lamalux, «lamalux lavadoras», flander, «lavanderías flander». Отдельная кампания нужна для защиты бренда и чтобы брендовые конверсии не размывали оценку небрендовых.
2. `ES | Search | Producto`: группы lavadora industrial / secadora industrial / lavadora-centrifugadora / (calandra и планшеры только если они есть в ассортименте). Посадочные — /maquinas/ и карточки моделей.
3. `ES | Search | Nicho`: отдельные группы autoservicio, hoteles, hostels/albergues, residencias, tintorerías (дальше по мере готовности /sectores/). Каждая группа ведёт на свою страницу сектора.
4. `ES | Search | Llave en mano / Franquicia`: «franquicia lavandería autoservicio», «montar lavandería autoservicio», «abrir una lavandería autoservicio», «lavandería autoservicio llave en mano». Посадочная — /franquicia/. Тексты без обещаний дохода (см. раздел 5).
5. `ES | Search | Competidores`: запускать только после юридической оценки (см. STS 320/2022), только exact match и отдельным малым бюджетом. В тексте объявления — только «LamaLux», без чужой марки, с явным указанием, что это другой производитель или поставщик. Если LamaLux официально перепродаёт запчасти или технику какой-то марки, действует исключение для реселлеров. Это вопрос к клиенту.
6. PMax и Demand Gen — не на старте. Подключать после того, как offline-импорт квалифицированных лидов даст хотя бы 15 конверсий за 30 дней (ориентир Google для value-стратегий; для Demand Gen нужно 50 конверсий и бюджет ≥10× tCPA). В PMax сразу включить brand exclusions, отключить Final URL expansion (иначе трафик может уйти на /guias/ и /zonas/) и подключить список минус-слов.
7. YouTube: без B2B-аудиторий и бюджета 10× tCPA для LamaLux это скорее охватный канал. Видео «máquina funcionando», которые уже запрашивают через wa_video, имеет смысл использовать как ассеты для PMax и Demand Gen позже.
8. Ремаркетинг: RLSA (списки посетителей /maquinas/ и /franquicia/ в режиме Observation с повышающими корректировками) работает только на пользователях с `ad_personalization = granted`. Customer Match в первые месяцы годится только для исключения уже купивших клиентов и для наблюдения.

**Гео и расписание** (рекомендация)
- Таргетинг на всю Испанию с опцией «Presence». Канары, Балеары, Сеуту и Мелилью включать или выделять отдельно — зависит от того, доставляет ли и монтирует ли LamaLux туда технику (вопрос клиенту). Valencia (сеть из 17 прачечных и адрес компании) — кандидат в отдельную кампанию или на повышающую корректировку после первых данных.
- Расписание: Search 24/7 (квиз и форма работают круглосуточно). Call assets показывать только в часы, когда реально отвечают на звонки (часы уточнить у клиента).

**Типы соответствия** (рекомендация для небольшого бюджета)
- На старте — phrase и exact на ядро («lavadora industrial», «secadora industrial», «maquinaria lavandería», «franquicia lavandería»). Broad подключать только вместе со Smart Bidding и после того, как накопятся конверсии (это общая практика, а не прямая цитата Google). Ежедневно просматривать search terms.

**Ключи** (испанский, черновик, без данных о частотности)
- Autoservicio: maquinaria lavandería autoservicio; lavadoras autoservicio precio; montar lavandería autoservicio; equipamiento lavandería autoservicio; lavandería autoservicio llave en mano.
- Hoteles: lavadora industrial para hotel; lavandería industrial hotel; maquinaria lavandería hotel.
- Hostels/albergues: lavadora industrial hostel; lavadora industrial albergue.
- Residencias: lavadora industrial residencia; lavandería residencia de mayores; secadora industrial residencia.
- Tintorerías: maquinaria tintorería; lavadora para tintorería; equipos de tintorería.
- Producto: lavadora industrial; lavadoras industriales; secadora industrial; secadoras industriales; lavadora industrial 20 kg (под реальные загрузки моделей LX); secadora industrial a gas; lavadora industrial precio; maquinaria de lavandería industrial.

**Общий список минус-слов** (черновик; пометка * означает, что слово нужно сверить с ассортиментом и услугами клиента)
- Потребительские и локальные: cerca de mí, cerca de mi, abierta, horario, horarios, precio lavado, cuánto cuesta lavar, lavar edredón, lavar nórdico, fichas, tarifa lavado.
- Бытовая техника: doméstica, domestica, casa, hogar, para casa, Bosch, Balay, LG, Samsung, Beko, Media Markt, Leroy Merlin, Amazon, Carrefour, El Corte Inglés.
- Б/у: segunda mano*, usada*, usadas*, ocasión*, Wallapop, Milanuncios.
- Сервис и ремонт: reparación*, reparar*, avería, error, código error, servicio técnico*, recambios*, repuestos*, piezas*, manual, instrucciones, despiece.
- Работа и обучение: empleo, trabajo, oferta de trabajo, sueldo, curso, formación, convenio.
- Прочее: juguete, dibujo, miniatura, wikipedia, qué es, detergente*, alquiler* (если нет renting).

**Тексты объявлений** (черновик; лимиты RSA — до 30 символов в заголовке и до 90 в описании; в этой сессии по справке не перепроверял; все утверждения нужно подтвердить у клиента)
- H: «Lavadoras industriales» / «Secadoras industriales» / «Maquinaria para lavandería» / «Para hoteles y residencias» / «Lavandería llave en mano» / «Presupuesto en 3 preguntas» / «Precio por WhatsApp».
- D: «Gestionamos 17 lavanderías en Valencia: sabemos qué máquina necesita tu negocio.» / «Dinos tu negocio y tus m²; te proponemos el equipo y el precio por WhatsApp.»
- Не использовать: чужие марки, «garantizado», «rentabilidad asegurada», цены и сроки, которых нет на посадочной.

### Gaps
- Официальный список стран для WhatsApp message assets (Android и iOS) с указанием Испании не получен: страница справки обрезана, статья SEL вернула 403. Доступность нужно проверить в самом аккаунте: «Recursos → Mensaje».
- Частотность и сезонность ключей по Испании не получены: нужен Keyword Planner в аккаунте клиента.
- Полные тексты STS 94/2017, 105/2016 и 320/2022 в CENDOJ не читались. Использованы юридические ноты (ECIJA, Legal Today). Нужна консультация испанского юриста по марочному праву.
- Официальную справку Google о минимальном размере аудиторий (100 пользователей) я не открывал, данные взяты из вторичных источников.
- Не проверены цифры 15× и 20× tCPA для Demand Gen (видны только в сниппетах), а также влияние YouTube на B2B-лиды в Испании.

## 2. Настройка конверсий: primary и secondary, enhanced conversions for leads, offline-импорт (GCLID/GBRAID/WBRAID), WhatsApp-лиды, звонки, call tracking в Испании, CRM и serverless-эндпоинт

### Takeaway
Сейчас на сайте нет ни одной записи лида на своей стороне: `LEAD_ENDPOINT` пуст, в payload нет gclid/gbraid/wbraid и lead ID, а `generate_lead` срабатывает в момент открытия WhatsApp, а не после реальной отправки сообщения. Минимальная рабочая схема выглядит так. Квиз и форма генерируют короткий `Ref` и вставляют его в предзаполненный текст WhatsApp. Serverless-эндпоинт пишет `Ref` вместе с click ID, UTM и состоянием согласия в Google Sheet или CRM. Менеджер отмечает «лид получен / квалифицирован / продажа». Data Manager (у него есть источник Google Sheets) импортирует эти статусы в Google Ads как offline-конверсии с enhanced conversions for leads по телефону. С 15.06.2026 новые интеграции offline-импорта через Google Ads API закрыты, нужен Data Manager.

### Cited Findings
**Что сайт пушит сейчас** (аудит кода, только чтение)
- Глобальный обработчик пушит `{event: <data-ev>, label}` при клике на любой элемент с `data-ev`, а при клике на любую ссылку `wa.me` дополнительно пушит `contact_whatsapp` с `{page}`. Получается два события на один клик по WhatsApp-кнопке (например, `wa_hero` + `contact_whatsapp`). — [src/site/app.js, строки 12–17](/Users/anatoliymikhaylow/lamalux/src/site/app.js)
- Имена `data-ev` на сайте: wa_hero, wa_header, wa_bar, wa_aside, wa_model, wa_video, wa_calc, wa_contact, wa_app, wa_page; call_header, call_contact, call_bar, call_aside, chat_call; cta_model, cta_calc, cta_bar, hero_quiz, quiz_aside, quiz_pack, quiz_page, quiz_submit, quiz_wa_again; lead_whatsapp, lead_email, mail_contact; catalog_download; path_turnkey, path_machines, home_franquicia, hero_machines, ig_flander, chat_open, chat_topic. — [src/build_site.py](/Users/anatoliymikhaylow/lamalux/src/build_site.py), [src/site/index.html](/Users/anatoliymikhaylow/lamalux/src/site/index.html), `_head.html`, `_foot.html`
- `generate_lead` пушится с `method` = whatsapp | email (форма) или quiz_whatsapp | quiz_llamada | quiz_email (квиз), только после валидации телефона (не меньше 9 цифр). Сразу после этого открывается `wa.me/?text=…` или `mailto:`. Отдельно пушатся `quiz_open` {label}, `quiz_step` {label: "negocio: …"} и `model_select` {label}. — [src/site/app.js, строки 143, 213–215, 249–297](/Users/anatoliymikhaylow/lamalux/src/site/app.js)
- `quiz_submit`, `lead_whatsapp` и `lead_email` — это `data-ev` на кнопках отправки. Они срабатывают при клике, даже если валидация потом не прошла, поэтому как конверсии не годятся. — [src/site/index.html, строки 205–206](/Users/anatoliymikhaylow/lamalux/src/site/index.html), [src/site/_foot.html, строка 74](/Users/anatoliymikhaylow/lamalux/src/site/_foot.html)
- В квизе вариант «Llamada» тоже открывает WhatsApp с текстом «Prefiero que me llaméis», поэтому лид по звонку всё равно зависит от того, отправит ли пользователь сообщение. — [app.js, строки 249–297](/Users/anatoliymikhaylow/lamalux/src/site/app.js)
- `postLead()` отправляет `{via, source, text, page, ts}` на `D.endpoint` только если он задан. `CONFIG["LEAD_ENDPOINT"] = ""`, то есть сейчас лид нигде не сохраняется, кроме WhatsApp и почты. В payload нет gclid/gbraid/wbraid, UTM, lead ID и состояния согласия. — [app.js, строки 195–199](/Users/anatoliymikhaylow/lamalux/src/site/app.js); [build_site.py, строка 36](/Users/anatoliymikhaylow/lamalux/src/build_site.py)
- tel:-ссылка в подвале и mailto в подвале не имеют `data-ev`, поэтому не отслеживаются. Глобального обработчика для `tel:` (как для `wa.me`) нет. — [src/site/_foot.html, строка 6](/Users/anatoliymikhaylow/lamalux/src/site/_foot.html)
- В политике конфиденциальности сейчас написано: «Esta web no usa cookies de analítica ni de publicidad». Перед подключением GA4 и Ads этот текст нужно изменить. — [build_site.py, строка 565](/Users/anatoliymikhaylow/lamalux/src/build_site.py)

**Offline-импорт и click ID (Google)**
- Требования к GCLID-импорту: включённая автопометка, захват `gclid` на всех страницах в cookie или local storage (пример скрипта Google хранит его 90 дней и проверяет `gclsrc`), скрытое поле в форме, сохранение в CRM (значение регистрозависимое). Google прямо пишет: «Follow local cookie consent rules». Конверсионное действие нужно создать до кликов, а загружать данные не раньше чем через 4–6 часов после его создания. — [Set up offline conversions using GCLID](https://support.google.com/google-ads/answer/7012522?hl=en)
- Источники Data Manager: Google Sheets, GCS, S3, HTTP, SFTP, Salesforce, HubSpot, BigQuery, Snowflake, MySQL, PostgreSQL и другие. Файловые источники, включая Google Sheets, при каждом запуске импортируют конверсии за последние 90 дней. Salesforce, HubSpot и БД — за 14 дней. Есть также Zapier. — [там же](https://support.google.com/google-ads/answer/7012522?hl=en)
- Поддерживаются идентификаторы `gclid`, `gbraid` и `wbraid`. Если их несколько, приоритет такой: gclid → wbraid → gbraid. Если есть только gbraid или wbraid без gclid, `user_identifiers` игнорируются. Поле `consent.ad_user_data` (GRANTED/DENIED) «highly» рекомендовано, без него конверсии могут не атрибутироваться. — [Google Ads API: offline conversions](https://developers.google.com/google-ads/api/docs/conversions/upload-offline)
- С 15.06.2026 новые реализации offline-импорта и EC for leads «must use the Data Manager API instead of the Google Ads API». Legacy developer token выводится из оборота 09.09.2026. — [там же](https://developers.google.com/google-ads/api/docs/conversions/upload-offline)
- Enhanced conversions for leads: сайт отправляет через тег хешированные email или телефон, потом через Data Manager или API загружаются те же хешированные данные и статус лида. Сопоставление идёт по данным тега и по вошедшим Google-аккаунтам. С апреля 2026 EC for web и EC for leads объединены в одну настройку, все аккаунты мигрированы. GCLID обязателен, только если тег не собирает user-provided data, но Google рекомендует передавать его всегда. — [About enhanced conversions for leads](https://support.google.com/google-ads/answer/15713840?hl=en)
- Для EC for leads нужен email (предпочтительно) или телефон. Хеширование SHA-256, телефон в формате E.164. В одной конверсии можно передать до 5 идентификаторов. — [Google Ads API: offline conversions](https://developers.google.com/google-ads/api/docs/conversions/upload-offline); [Configure the Google tag for EC for leads (сниппет)](https://support.google.com/google-ads/answer/11021502)
- При отказе в `ad_user_data` сбор персональных данных для рекламы отключается, включая хешированные first-party данные для enhanced conversions. — [Consent mode overview](https://developers.google.com/tag-platform/security/concepts/consent-mode)

**Primary и secondary**
- Google советует ставить на один этап воронки, а мелкие действия отслеживать как non-biddable: «bidding to several stages in one tCPA can be duplicative». — [PMax lead gen](https://support.google.com/google-ads/answer/13775965?hl=en); [Demand Gen guide](https://support.google.com/google-ads/answer/16797388?hl=en)

**Звонки**
- Google forwarding numbers (call reporting) доступны в Испании: страна есть в таблице стран. Какие типы номеров доступны (toll-free или local), по странице прочитать не удалось, в ячейках картинки. Номера принадлежат Google и могут быть переназначены. Если локальный номер недоступен, показывается бесплатный. — [Google forwarding number](https://support.google.com/google-ads/answer/2382961?hl=en); [About call reporting (сниппет)](https://support.google.com/google-ads/answer/2454052)
- Сторонние сервисы call tracking с номерами +34 (по сравнительному обзору 2026 года, цены надо сверять на сайтах вендоров): Nimbata — Entry бесплатно, Pro 39 $/мес, интеграция с Google Ads начиная с Pro; Magnetis (Франция) — от 10 €/мес, около 59 €/мес за 10 номеров, звонки 0,04–0,05 €/мин, интеграция с Google Ads и GA4; WhatConverts — от 30 $/мес; CallTrackingMetrics — от 79 $/мес, цена испанских номеров по запросу. — [Hackceleration, «mejor software de call tracking 2026»](https://hackceleration.com/es/labs/mejor/software-call-tracking)
- CallRail, по одному из сравнений, даёт номера только в США, Канаде, Великобритании и Австралии. — [выдача поиска (Hackceleration)](https://hackceleration.com/es/labs/mejor/software-call-tracking)

**CRM и серверная часть**
- HubSpot и Salesforce — встроенные источники Data Manager. Zoho и Pipedrive в справке Google не упоминаются. — [GCLID help](https://support.google.com/google-ads/answer/7012522?hl=en)
- Cloudflare Workers Free: 100 000 запросов в день и 10 мс CPU на вызов. Платный план — от 5 $/мес на аккаунт. — [Cloudflare Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/)

**GA4 lead-события**
- Рекомендованные GA4 события: `generate_lead` (currency, value, lead_source), `qualify_lead`, `working_lead` (lead_status), `disqualify_lead` (disqualified_lead_reason), `close_convert_lead`, `close_unconvert_lead`. Если задан `value`, `currency` обязателен (ISO 4217). Google рекомендует задавать value, если событие отмечено как key event. — [GA4 recommended events](https://developers.google.com/analytics/devguides/collection/ga4/reference/events?client_type=gtag)

### Inferences
**Матрица конверсий на старте** (рекомендация)

| Действие в Google Ads | Источник | Статус на старте | Позже |
|---|---|---|---|
| Lead — квиз или форма отправлены (`generate_lead`) | тег Google Ads через GTM + EC (телефон) | **Primary** | secondary, когда пойдёт offline-импорт |
| Lead recibido (сообщение в WA или письмо с `Ref` реально пришло) | offline: Sheet → Data Manager | Primary, как только появится объём | Primary |
| Lead cualificado (`qualify_lead`) | offline из CRM/Sheet | secondary (наблюдение) | **Primary** (tCPA/value), когда наберётся ≥15 за 30 дней |
| Venta (`close_convert_lead`, value = сумма) | offline | secondary | Primary для value-стратегий |
| Звонок из объявления (call asset, forwarding number) | Google Ads | Primary (минимальную длительность звонка выставить в аккаунте; дефолт не проверял) | Primary |
| Клик WhatsApp (`contact_whatsapp`, один на клик) | GTM | **Secondary** (клик ещё не сообщение) | secondary |
| Клик по tel: (`contact_call`) | GTM | Secondary | secondary |
| Скачивание каталога (`catalog_download`) | GTM | Secondary | secondary / аудитория |

**WhatsApp-лиды**
- В `quizText()`, `compose()` и во всех ссылках `wa.me/?text=` добавлять строку вроде «Ref: LX-7K3P» (короткий ID, сгенерированный на клиенте). Тот же `Ref` вместе с gclid/gbraid/wbraid, utm_*, landing page, `method` и состоянием согласия отправлять в `postLead()`. Пользователь может стереть текст перед отправкой, так что покрытие будет неполным. Менеджеру в WhatsApp Business нужно вносить `Ref` в CRM или Sheet, где ставится статус.
- Generic-кнопки WhatsApp, которые открывают чат без квиза, тоже стоит снабдить `Ref` и записью на эндпоинт как «wa_click». Это позволит сопоставить диалог с кликом.
- Телефон из квиза нормализовать в E.164 (+34…) и передавать в user-provided data, только если `ad_user_data = granted`. Email в квизе не собирается, поэтому EC for leads будет работать только по телефону.
- Хранить gclid/gbraid/wbraid в first-party storage — после согласия (`ad_storage`) или по позиции юриста. Google в справке по GCLID требует соблюдать локальные правила о cookie. При отказе в согласии click ID можно взять из URL посадочной (`page` = `location.href` на первой странице) и передать на эндпоинт в рамках одной сессии. Это юридический вопрос (LSSI art. 22.2 / RGPD), согласовать с юристом.

**Serverless-эндпоинт** (рекомендация)
- Вариант A: Cloudflare Worker (бесплатного лимита хватит с запасом) → запись в Google Sheet через API, а также уведомление в Telegram или email менеджеру. Sheet служит источником для Data Manager (импорт за 90 дней на каждом запуске).
- Вариант B: HubSpot Free (формы и контакты через API или Zapier) → Data Manager (HubSpot есть среди источников). Цены и лимиты HubSpot Free в этой сессии не проверялись.
- В `CONFIG["LEAD_ENDPOINT"]` поставить URL воркера. На воркере — проверка Origin, honeypot и rate-limit, чтобы отсечь спам. Google сам советует reCAPTCHA и серверную валидацию для лид-форм.

**Call tracking**
- На старте достаточно бесплатных Google forwarding numbers в call assets. Сторонний call tracking (Nimbata, Magnetis, CTM) нужен, только если звонки с сайта станут заметной долей лидов. Тогда же нужно решить, где хранить записи разговоров (RGPD).

**Click-to-WhatsApp в рекламе**
- Message asset с номером WhatsApp Business 34613856675 подключать после прохождения верификации рекламодателя и проверки доступности в аккаунте. Это бета, и в Испании доступность официально не подтверждена.

### Gaps
- Минимальная длительность звонка по умолчанию для call conversions и доступность «website call conversions» (динамическая подмена номера Google на сайте) для Испании в этой сессии не подтверждены.
- Как Google Ads отчитывается по message assets (есть ли конверсия «chat»), не выяснено: страница «How to report on message assets» не открывалась.
- Цены Nimbata, Magnetis, CTM и WhatConverts взяты из стороннего обзора, а не с прайс-страниц вендоров. Испанских call-tracking вендоров с подтверждёнными ценами не нашёл.
- Тарифы HubSpot Free, Pipedrive и Zoho, а также их нативная интеграция с Google Ads offline-импортом (кроме HubSpot как источника Data Manager) не проверялись.
- Окно загрузки offline-конверсий в днях (в Data Manager) указано только как «90 дней lookback» для файловых источников, отдельного лимита «после клика» на странице не нашёл.

## 3. Consent Mode v2 и CMP: требования для EEA, basic и advanced, четыре сигнала, требование «сертифицированного CMP», бесплатные тарифы, связь с моделированием GA4

### Takeaway
Для EEA Google требует собирать согласие по EU User Consent Policy и передавать сигналы `ad_user_data` и `ad_personalization` (вместе с `ad_storage` и `analytics_storage`) через consent mode. Без этого измерение, ремаркетинг и персонализация для EEA-трафика работают с потерями. Требование «Google-certified CMP» (на базе TCF, с 16.01.2024) касается издателей (AdSense, Ad Manager, AdMob), а не рекламодателей. Рекламодатель может взять любой CMP или собственный баннер с consent mode, хотя CMP-партнёр Google упрощает настройку. В Испании баннер должен соответствовать гайду AEPD 2023 года: кнопка «Rechazar» на первом слое, на том же уровне, что и «Aceptar». Для сайта на ~241 URL бесплатные тарифы большинства CMP ограничены по страницам или трафику.

### Cited Findings
- Рекламодатели обязаны следовать EU UCP. Чтобы продолжать использовать теги для измерения, персонализации и ремаркетинга, нужно собирать согласие пользователей из EEA и передавать сигналы в Google. Те же требования действуют при использовании данных GA4 в Google Ads. Сигналы: `ad_user_data` (согласие на передачу данных для рекламы) и `ad_personalization`. Если `allow_ad_personalization_signals` конфликтует с `ad_personalization`, персонализация отключается. Сценарий «есть баннер без consent mode»: включить consent mode в настройках Google-certified CMP или внедрить вручную. Если теги ждут взаимодействия с баннером, Google не может проверить согласие, и данные могут теряться. Статус проверяется во вкладке диагностики конверсий. — [Updates to consent mode for traffic in EEA](https://support.google.com/google-ads/answer/13695607?hl=en) (дата «март 2024» на странице не указана)
- Basic: теги заблокированы до взаимодействия с баннером, при отказе в Google не уходит ничего, даже статус согласия. Моделирование конверсий Ads в этом случае идёт по общей модели. Advanced: теги грузятся сразу с дефолтом denied, при отказе отправляются cookieless-пинги, что даёт модель под конкретного рекламодателя. Пинги содержат timestamp, user agent, referrer, признак наличия GCLID/DCLID в URL, состояние согласия и случайное число для каждой загрузки страницы. — [Consent mode overview (Developers)](https://developers.google.com/tag-platform/security/concepts/consent-mode); [About consent mode (Ads Help)](https://support.google.com/google-ads/answer/10000067?hl=en)
- Типы согласия: `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` (+ functionality/personalization/security_storage). При отказе в `ad_user_data` отключаются `user_id` и хешированные данные EC. При отказе в `ad_personalization` ремаркетинг не получает данных. Для моделирования нужен «a certain data collection threshold», конкретных чисел на странице нет. — [Consent mode overview](https://developers.google.com/tag-platform/security/concepts/consent-mode)
- Отчёт о влиянии consent mode требует как минимум 7 полных дней работы. — [About consent mode](https://support.google.com/google-ads/answer/10000067?hl=en)
- EU UCP требует: юридически действительное согласие на cookie и local storage там, где это обязательно; согласие на персонализацию; хранение записей о согласиях; понятный способ отозвать согласие; раскрытие всех сторон, получающих данные. — [Google EU user consent policy](https://www.google.com/about/company/user-consent-policy/)
- Google CMP Partner Program создана «for advertisers searching for CMP partners that are integrated with Google Consent Mode and Google Tag Manager». При этом «Nothing prevents advertisers from using a CMP that is not a partner (yet)». Gold: axeptio, clickio, consentmanager, CookieYes, Didomi, iubenda, SecurePrivacy, TrustArc, UniConsent, Usercentrics, Cookiebot, CookieFirst, CookieHub, Cookie Information, Cookie Script, Lawwwing, OneTrust, Termly и др. Silver: Complianz, Consentmo, Osano, WebToffee и др. Bronze: Clym, Sourcepoint, Webtrue. — [Google CMP Partner Program](https://cmppartnerprogram.withgoogle.com/)
- Сертифицированный CMP (критерии на базе TCF, список обновляется еженедельно) обязателен для **издателей**, которые показывают рекламу в EEA, UK и CH. Срок для EEA и UK — 16.01.2024. — [Google consent management requirements for publishers (Ad Manager)](https://support.google.com/admanager/answer/13554116?hl=en); [AdMob, сниппет с датой](https://support.google.com/admob/answer/13554116)
- Изменение 15.06.2026 (по данным вендоров CMP, не по документу Google): Google signals в GA4 и `ad_storage` разделили. Теперь передачу данных GA4 в Google Ads контролирует только `ad_storage`, а `ad_user_data` и `ad_personalization` это изменение не затронуло. Источники расходятся в трактовке роли `ad_user_data`. — [Cookiebot](https://www.cookiebot.com/en/google-signals-ad-storage-consent-mode-june-2026/); [Usercentrics](https://usercentrics.com/knowledge-hub/google-signals-consent-mode-changes-2026/); иначе трактуют [Pandectes](https://pandectes.io/blog/google-analytics-google-ads-update-key-actions-to-take-before-june-15/) и [Summit](https://www.summit.co.uk/opinions-news/the-june-2026-google-data-control-changes-what-you-need-to-know/)
- AEPD (гайд по cookies, июль 2023, срок адаптации до 11.01.2024): кнопка или механизм «Rechazar» обязательны на первом слое, в том же месте, формате и на том же уровне, что «Aceptar». Нельзя визуально выделять «Aceptar» или делать «Rechazar» малоконтрастным. — [Cuatrecasas](https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/entra-vigor-nuevo-criterio-aepd-uso-de-cookies); [ECIJA (PDF-резюме)](https://ecija.com/wp-content/uploads/2023/07/ECIJA_Novedades-Guia-Cookies-AEPD-1.pdf); [нота ECIJA о сроке](https://www.ecija.com/actualidad-insights/nota-informativa-actualizacion-de-la-guia-sobre-el-uso-de-cookies-con-plazo-de-implantacion-hasta-el-11-de-enero-de-2024/)

**Бесплатные и дешёвые тарифы CMP** (прайс-страницы, ноябрь 2026)
- CookieYes Free: 0 €, 1 домен, скан до 100 страниц, 5000 просмотров в месяц, журнал согласий есть, GCM v2 поддерживается, брендинг CookieYes остаётся. Basic — 9 €/мес (90 €/год), скан до 600 страниц. — [CookieYes pricing](https://www.cookieyes.com/pricing/)
- Cookiebot Free: 1 домен, до 50 подстраниц, срок согласия максимум 1 месяц. Тарифы считаются по подстраницам. При 50–349 страницах на 1–3 доменах — Premium Medium за 30 €/мес; Small (15 €/мес) по FAQ доступен только при 4+ доменах. — [Cookiebot pricing](https://www.cookiebot.com/en/pricing/)
- CookieHub Free: 1000 сессий в месяц, скан 50 страниц, журнал согласий хранится до 1 месяца. При превышении лимита «the consent banner will stop showing until you upgrade». Starter — 6 €/мес (5000 сессий, 100 страниц), Basic — 10 €/мес. — [CookieHub pricing](https://www.cookiehub.com/pricing)

### Inferences
- LamaLux — рекламодатель, а не издатель, поэтому TCF-сертифицированный CMP юридически не обязателен. Но выбор партнёра из Google CMP Partner Program (Gold: CookieYes, Cookiebot, CookieHub, iubenda и др.) снимает риск ошибок в сигналах v2 и даёт готовый шаблон для GTM.
- Для 241 URL и стартового трафика реалистичны два варианта. CookieYes Basic (9 €/мес) — скан покрывает весь сайт. CookieYes Free — подойдёт, если трафик меньше 5000 просмотров в месяц; на статическом сайте с одинаковым шаблоном скан 100 страниц, скорее всего, найдёт все cookie, но журнал и лимит просмотров станут узким местом. CookieHub Free опасен: при превышении 1000 сессий баннер перестаёт показываться.
- Рекомендуется Advanced consent mode: дефолт denied для всех четырёх сигналов в EEA, теги загружаются сразу. Это даёт пинги для модели конкретного рекламодателя, тогда как в Basic используется только общая модель. Юридическую допустимость cookieless-пингов до согласия в Испании стоит подтвердить у юриста: позиция AEPD по cookieless-пингам в этой сессии не изучалась.
- Баннер должен иметь «Aceptar», «Rechazar» и «Configurar» на первом слое (AEPD), ссылку на политику cookies и возможность отозвать согласие (EU UCP). Политику конфиденциальности нужно переписать: убрать фразу «no usa cookies de analítica ni de publicidad», указать Google как получателя и передачу данных для EC и offline-импорта.
- Без согласия `ad_user_data` телефон из квиза нельзя передавать в EC. В offline-импорте для таких лидов ставить `consent.ad_user_data = DENIED`.

### Gaps
- Официальный документ Google об изменении 15.06.2026 (Google signals и `ad_storage`) не найден, есть только блоги вендоров CMP.
- Числовые пороги моделирования (часто цитируемые «700 кликов за 7 дней» для Ads и «1000 событий в день» для поведенческого моделирования GA4) в открытых справках Google в этой сессии не найдены. Их нельзя считать подтверждёнными.
- Прайс iubenda, Didomi, Complianz и Lawwwing не проверялся.
- Полный текст гайда AEPD (2023) не открывался, требования взяты из резюме юрфирм.

## 4. CPC-бенчмарки и сценарии бюджета

### Takeaway
Надёжных публичных CPC по испанским запросам «lavadora industrial», «secadora industrial», «franquicia lavandería» или «maquinaria lavandería» найти не удалось. Единственный свежий отраслевой бенчмарк — американский LocaliQ/WordStream 2026: Industrial & Commercial, CPC 5,87 $, CPL 75,19 $, CR 8,20%. Испанский Statista (декабрь 2024) закрыт пейволом. Реальные цифры даст только Keyword Planner в аккаунте клиента. Сценарии ниже — «оценка» с явными допущениями.

### Cited Findings
- LocaliQ «2026 Search Advertising Benchmarks» (Google Ads + Microsoft Ads, вместе с WordStream). Industrial & Commercial: CPC 5,87 $, CTR 6,57%, CPL 75,19 $, CR 8,20%. Business Services: CPC 5,87 $, CTR 6,10%, CPL 93,69 $, CR 4,85%. Все отрасли: CPC 5,42 $, CTR 6,64%, CPL 66,69 $, CR 8,18%. Страна выборки и период на странице не указаны. — [LocaliQ search advertising benchmarks](https://localiq.com/blog/search-advertising-benchmarks/)
- По описанию Adwave, бенчмарк WordStream by LocaliQ 2026 построен на 13 000+ **американских** поисковых кампаний (апрель 2025 – март 2026, 23 отрасли). — [Adwave, сниппет выдачи](https://adwave.com/resources/cost-per-click-by-industry)
- В отчёте 2025 года (16 000+ рекламодателей из США, апрель 2024 – март 2025) у разных пересказов расходятся цифры среднего CPC: 5,26 $ или 4,66 $ против 5,42 $. — [Search Engine Land](https://searchengineland.com/google-ads-costs-rising-but-conversion-rates-improved-in-2025-477927); [WordStream 2025 (403, не открылась)](https://wordstream.com/blog/2025-google-ads-benchmarks)
- Statista «GoogleAds average monthly CPC in Spain 2024, by industry» (декабрь 2024, обновлено 25.02.2025): значения скрыты пейволом, видно только, что самый высокий CPC у online banking, а самый низкий у beauty/skincare. — [Statista](https://www.statista.com/statistics/1243710/spain-search-advertising-cpc/)
- Утверждение, что CPC на испаноязычных рынках на 20–40% ниже американских, — личное наблюдение одного автора, не исследование. — [lionelz.com (сниппет)](https://lionelz.com/blog/google-ads-b2b-lead-generation/)

### Inferences
**Сценарии бюджета (оценка, не данные)**
Формулы: клики = бюджет / CPC; лиды = клики × CR; CPL = CPC / CR. Допущения: CPC 1 €, 2,5 € и 5 € — произвольная сетка; 5 € примерно соответствует американскому бенчмарку Industrial & Commercial в долларах, без пересчёта курса. CR клик → generate_lead: 4% (осторожный) и 8% (≈ американский бенчмарк 8,20%).

| Месячный бюджет (оценка) | CPC (допущение) | Клики | Лиды при CR 4% | Лиды при CR 8% | CPL при 4% / 8% |
|---|---|---|---|---|---|
| 1 500 € | 1,0 € | 1 500 | 60 | 120 | 25 € / 12,5 € |
| 1 500 € | 2,5 € | 600 | 24 | 48 | 62,5 € / 31,25 € |
| 1 500 € | 5,0 € | 300 | 12 | 24 | 125 € / 62,5 € |
| 3 000 € | 2,5 € | 1 200 | 48 | 96 | 62,5 € / 31,25 € |

- Оценка по Demand Gen: при tCPA 60 € правило «≥10× tCPA в день» даёт 600 € в день, то есть около 18 000 € в месяц. Для запуска это нереалистично, отсюда рекомендация отложить Demand Gen.
- При CPL порядка 30–125 € (оценка) и чеке на оборудование для прачечной (цены и средний чек — вопрос к клиенту) окупаемость определяет доля квалифицированных лидов. Поэтому offline-импорт `qualify_lead` важнее, чем снижение CPC.

### Gaps
- CPC и частотность по конкретным испанским ключам (lavadora industrial, secadora industrial, franquicia lavandería, maquinaria lavandería, lavadora industrial hotel) — открытых надёжных страниц нет. Нужен Keyword Planner клиента (без логина недоступен) или платный Semrush/Ahrefs.
- Испанские бенчмарки по B2B и industrial (Statista) закрыты пейволом. Публикаций испанских PPC-агентств с проверяемыми данными по этой нише не нашёл.
- Страна выборки в отчёте LocaliQ 2026 на странице не указана. То, что выборка американская, известно только из пересказа Adwave.

## 5. Quality Score и Ad Rank, требования к посадочным, верификация рекламодателя, политики для этой вертикали

### Takeaway
Quality Score — диагностика из трёх компонентов (ожидаемый CTR, релевантность объявления, качество посадочной), а не вход аукциона. Ad Rank учитывает ставку, качество объявления и посадочной, пороги, контекст и ассеты. Для LamaLux важнее всего совпадение сообщения в связке группа → страница сектора или модели, честные формулировки о рентабельности на /franquicia/ и в калькуляторе (политика Misrepresentation: «unreliable claims», «dishonest pricing»), пройденная верификация рекламодателя (без неё не работают message assets) и соответствие названия рекламодателя бренду: LamaLux — марка Lavanderías Industriales Flander S.L.

### Cited Findings
- Quality Score от 1 до 10 на уровне ключа. Компоненты: Expected CTR, Ad relevance, Landing page experience, каждый оценивается как Above, Average или Below относительно рекламодателей, показывавшихся по тем же точным запросам за последние 90 дней. Это «not an input in the ad auction», а диагностический инструмент, а не KPI. «—» означает недостаточно данных по точным запросам. — [About Quality Score](https://support.google.com/google-ads/answer/6167118?hl=en)
- Ad Rank определяется ставкой, качеством объявления и посадочной, порогами Ad Rank, конкурентностью аукциона, контекстом поиска (место, устройство, время, запрос и т. д.) и ожидаемым эффектом ассетов. — [About Ad Rank](https://support.google.com/google-ads/answer/1752122?hl=en)
- По текущим справкам Google, у страниц с высоким качеством посадочной «well organized and have text that relates to a person's search terms». Детальных факторов (прозрачность, навигация, скорость) в доступном тексте справки нет. — [Landing page experience](https://support.google.com/google-ads/answer/1659694?hl=en); [Understanding landing page experience](https://support.google.com/google-ads/answer/2404197?hl=en)
- Сторонние гайды называют факторами релевантность, прозрачность и доверие (реквизиты, контакты, политика конфиденциальности, HTTPS), простую навигацию и скорость загрузки. Конкретные пороги вроде «3 секунд» и «+32% отказов» у разных авторов расходятся и Google не подтверждены. — [выдача поиска, напр. get-ryze.ai](https://www.get-ryze.ai/blog/google-ads-landing-page-experience-relevance-transparency-navigation)
- Misrepresentation: запрещены «claims that entice the user with an improbable result», сокрытие существенной информации о себе, недоступные предложения («unavailable or aren't easily found from the destination»), бизнес-название, которое не представляет рекламируемый бизнес, намёки на поддержку другого бренда. Нужно «clearly and conspicuously disclose the payment model or full expense». — [Misrepresentation policy](https://support.google.com/adspolicy/answer/6020955?hl=en)
- Верификацию рекламодателя постепенно проходят все. Документы должны совпадать с названием организации. В раскрытии объявлений показывается имя и местоположение, а Ads Transparency Center публично показывает имя, историю имён, креативы и гео показов. Смена юридического имени в платёжном профиле «immediately triggers» повторную верификацию. Если не пройти вовремя, часть объявлений ограничивается или аккаунт ставится на паузу. Статус обновляется до 5 рабочих дней. — [Advertiser verification](https://support.google.com/adspolicy/answer/9703665?hl=en)
- Message assets требуют «completed advertiser verification». — [About message assets](https://support.google.com/google-ads/answer/14888522?hl=en)
- На сайте уже есть Aviso legal (комментарий в коде: «art. 10 LSSI») и политика конфиденциальности с юрлицом Lavanderías Industriales Flander S.L., CIF B44968501 и адресом Avenida Burjassot 114-BJ, 46015 Valencia. На странице «Sobre» есть фраза «LamaLux es una marca de Lavanderías Industriales Flander S.L.». — [src/build_site.py, строки 29–42, 540, 548–565](/Users/anatoliymikhaylow/lamalux/src/build_site.py)

### Inferences
- **Совпадение сообщения:** одна группа объявлений — одна посадочная. Hoteles → /sectores/hoteles/, autoservicio → /sectores/autoservicio/ (или /franquicia/ для запросов про «montar» и «franquicia»), «secadora industrial» → /maquinas/ с якорем на сушилки, модельные запросы → карточка модели. Пока /sectores/ не готов, ниши лучше не запускать: вести на главную значит получить слабую релевантность.
- **Города и /zonas/** (155 городов) как посадочные для Ads не нужны: гео задаётся таргетингом, а риск того, что Google сочтёт эти страницы doorway, в README уже отмечен. Использовать их можно только при явном локальном отличии (доставка, монтаж, кейсы в регионе).
- **Прозрачность:** CIF, адрес, телефон и email уже есть в подвале и в Aviso legal. Стоит добавить их рядом с CTA на посадочных: явную фразу «LamaLux es una marca de Lavanderías Industriales Flander S.L.» и ссылку на /sobre-lamalux/. При верификации назвать рекламодателя в Ads так, чтобы в раскрытии были видны «LamaLux / Lavanderías Industriales Flander S.L.» и совпадали с документами.
- **/franquicia/ и калькулятор рентабельности:** формулировать как «estimación orientativa», показывать допущения (цена цикла, загрузка, аренда), не писать «ingresos garantizados». Цены и пакеты из объявлений должны быть видны на посадочной (политики «unreliable claims» и «unavailable offers»). Слово «Flander» (франшиза) использовать только если это действительно собственная марка клиента. Это нужно подтвердить: в коде есть `ig_flander` и «Así funciona la franquicia Flander».
- **Скорость:** сайт статический (WebP, ленивые видео в app.js), что хорошо для Core Web Vitals. Но GTM, CMP и GA4 добавят JS. После подключения нужно перепроверить LCP и INP на мобильных: целевые пороги web.dev (LCP ≤ 2,5 с, INP ≤ 200 мс, CLS ≤ 0,1) в этой сессии не перепроверялись.
- **Риски политик:** использование чужих марок (раздел 1); «Rentabilidad» и «ROI» без оговорок; изображения техники других производителей; обещания сроков и цен, которых нет на сайте; несовпадение бизнес-имени (Flander, LamaLux) в объявлении и на сайте.

### Gaps
- Полный текст Destination requirements и подробный список факторов landing page experience от Google в этой сессии не получены (страницы справки не содержат деталей).
- Сроки верификации в днях указаны на отдельной странице Google, которую я не открывал.
- Проверка Core Web Vitals реального сайта (PageSpeed Insights) не проводилась.

## 6. План измерений: GA4 key events, UTM, контейнер GTM, нейминг событий

### Takeaway
Существующий dataLayer — хорошая основа, но его нужно нормализовать. Нужно одно событие на каждый тип контакта (`contact_whatsapp`, `contact_call`, `contact_email`) с параметром `cta_location` вместо разрозненных wa_*, call_* и дублей. `generate_lead` нужно дополнить `lead_id`, `value` и `currency`, а на стороне CRM добавить события GA4 lead-воронки (`qualify_lead`, `close_convert_lead`). Для Google Ads хватит автопометки (gclid), UTM — для остальных каналов.

### Cited Findings
- Рекомендованные события GA4 для лидогенерации и их параметры: `generate_lead` (value, currency, lead_source), `qualify_lead`, `working_lead`, `disqualify_lead`, `close_convert_lead`, `close_unconvert_lead`. При заданном value `currency` обязателен. Google советует задавать value для событий, отмеченных как key event. — [GA4 recommended events](https://developers.google.com/analytics/devguides/collection/ga4/reference/events?client_type=gtag)
- При отказе в `analytics_storage` GA4 получает измерения без cookie для базового измерения и моделирования. При отказе в `ad_user_data` ограничен экспорт конверсий, привязанных к click ID, в Ads. — [Consent mode overview](https://developers.google.com/tag-platform/security/concepts/consent-mode); [Set up and manage consent (GTM/GA, сниппет)](https://support.google.com/tagmanager/answer/13802165)
- Текущие имена событий и параметры сайта — см. аудит в разделе 2. — [src/site/app.js](/Users/anatoliymikhaylow/lamalux/src/site/app.js)

### Inferences
**Нейминг и нормализация dataLayer** (изменения в коде — задача разработчика; код в этой сессии не правился)
- `contact_whatsapp` {cta_location: hero|header|bar|aside|model|video|calc|contact|app|page|chat, model?: LX…, page_type: home|maquinas|sector|franquicia|guia|zona}. Глобальный обработчик сохранить, а `wa_*` либо перестать пушить как отдельные события, либо игнорировать в GTM.
- `contact_call` {cta_location}: добавить глобальный обработчик на `a[href^="tel:"]`, тогда подвал тоже будет учитываться.
- `contact_email` {cta_location} для mailto.
- `generate_lead` {method: quiz_whatsapp|quiz_llamada|quiz_email|form_whatsapp|form_email, business_type, local_size, timing, lead_id, value, currency: 'EUR'}. В dataLayer не класть имя и телефон (PII в GA4 запрещена). Телефон для EC передавать только в user-provided data Ads-тега и только при `ad_user_data = granted`.
- `quiz_open`, `quiz_step` {step, answer} — воронка квиза. `model_select`, `catalog_download` {file_name} оставить.
- Удалить или не использовать как конверсии `quiz_submit`, `lead_whatsapp` и `lead_email`, которые висят на кнопках через `data-ev`.
- Стиль: snake_case, латиница, без пробелов. Лимит длины имени события в GA4 (обычно указывают 40 символов) в этой сессии не перепроверял.

**GA4 key events**
- Key: `generate_lead`, `contact_whatsapp`, `contact_call`, `qualify_lead` и `close_convert_lead` (последние два через Measurement Protocol или импорт из CRM). Не key, но в отчётах: `catalog_download`, `quiz_open`, `quiz_step`, `model_select`, `contact_email`.
- Value для `generate_lead` (оценка): условная стоимость лида по типу бизнеса (например, отель или франшиза дороже автосервиса), согласовать с клиентом по марже и конверсии в продажу.

**Контейнер GTM (схема)**
1. Consent: шаблон CMP-партнёра (Community Template) с дефолтом denied для `ad_storage`, `analytics_storage`, `ad_user_data` и `ad_personalization` в регионе EEA и обновлением после выбора пользователя.
2. Google tag (GA4 Measurement ID), Conversion Linker, Google tag Ads (AW-…) с включённым user-provided data (EC).
3. GA4 Event tags: по одному на нормализованное событие, триггеры Custom Event (`generate_lead`, `contact_whatsapp`, `contact_call`, `contact_email`, `catalog_download`, `quiz_.*` по regex).
4. Google Ads Conversion tags: `generate_lead` (primary), `contact_whatsapp` и `contact_call` (secondary), `catalog_download` (secondary).
5. Variables: DLV `method`, `cta_location`, `lead_id`, `value`; URL-переменные gclid, gbraid, wbraid и utm_*.
6. Custom HTML или шаблон «click-id persist»: сохранять gclid/gbraid/wbraid и utm в first-party storage после `ad_storage = granted` (по рекомендации Google о cookie-согласии). Значения передаются в `postLead()` вместе с `lead_id`.
7. Связать GA4 ↔ Google Ads, автопометка включена. Импорт конверсий из GA4 в Ads не использовать для primary, чтобы не было двойного счёта с нативными Ads-тегами.

**UTM** (только не-Google каналы; для Google Ads автопометка)
- `utm_source`: google (только если без автопометки), meta, instagram, linkedin, newsletter, whatsapp, qr. `utm_medium`: cpc, paid_social, email, qr, referral, broadcast. `utm_campaign`: `es_{canal}_{tema}_{aaaamm}`, например `es_meta_franquicia_202612`. `utm_content`: креатив или CTA. Всё в нижнем регистре, слова через `_`.
- Для QR-кодов на флаерах в 17 прачечных Valencia: `utm_source=qr&utm_medium=offline&utm_campaign=es_qr_lavanderias_vlc_2026`, чтобы отделять офлайн-трафик собственной сети.
- Названия кампаний Ads: `ES | Search | Nicho | Hoteles`, `ES | Search | Producto | Secadoras`, `ES | Search | Marca`, `ES | Search | Franquicia`. Названия конверсий: `Lead - Quiz/Form (web)`, `Lead - Recibido (offline)`, `Lead - Cualificado (offline)`, `Venta (offline)`, `Contacto - WhatsApp clic`, `Contacto - Llamada clic`, `Llamada - Anuncio`.

**Порядок запуска** (рекомендация)
1. CMP и consent mode → 2. GTM, GA4 и Ads-теги с нормализованными событиями → 3. Worker-эндпоинт и Sheet с `lead_id` и click ID → 4. Конверсионные действия в Ads, включая offline, созданные до первых кликов (требование Google) → 5. Верификация рекламодателя → 6. Search-кампании Marca, Producto и Franquicia, затем Nicho по мере готовности /sectores/ → 7. Еженедельная разметка лидов в Sheet и импорт через Data Manager → 8. Через 4–8 недель решить, переключать ли primary на `Lead cualificado` и пробовать ли PMax.

### Gaps
- Как Measurement Protocol для `qualify_lead` и `close_convert_lead` связывается с client_id без cookie-согласия — не исследовалось.
- Лимиты GA4 (длина имени события, число параметров) и детали enhanced measurement `file_download` в этой сессии по документации не перепроверялись.
