# Рынок lavanderías autoservicio в Испании и Google Maps как источник базы

Все ссылки проверены 26.11.2026. «Оценка» означает мой вывод, а не цифру из источника. Телефоны и email не записывались.

## 1. Сколько прачечных самообслуживания в Испании и по городам

### Takeaway
Официальной цифры нет (INE отдельно не считает autoservicio, в поиске не нашёл). Отраслевые оценки старые и дают 1 500–1 750 точек, но заявления одних только сетей (LaColada +1 300 в Испании, Speed Queen около 450) их уже превышают, так что реальная цифра в 2026 году, по оценке, 2 500–4 000. Слова клиента «в Барселоне больше тысячи» ничем не подтверждаются и выглядят завышенными; «в Валенсии 200 с чем-то» правдоподобно для города с пригородами.

### Cited Findings
- Между 2016 и 2019 годами число заведений выросло примерно на 65%, до более чем 1 730 по стране (El Español, 2026, со ссылкой на прошлые данные): [El Español](https://www.elespanol.com/mujer/estilo-vida/20260306/marta-empresaria-factura-euros-negocio-lavanderia-lavar-casa-barato/1003744158717_0.amp.html)
- Asociación Española de Franquiciadores насчитала 1 732 прачечных в 2018 году; около 1 130 в 2016 году (вторичный пересказ): [modelosdeplandenegocios.com](https://modelosdeplandenegocios.com/blogs/news/lavanderia-autoservicio-espana)
- Около 1 500 lavanderías autoservicio по стране, «по данным сектора, собранным EFE» (Asest, ноябрь 2025): [asest.es](https://asest.es/story/rentabilidad-franquicia-lavanderia/)
- OCU (22.01.2026): число lavanderías autoservicio «почти удвоилось с 2016 года», абсолютной цифры нет. Цена у OCU: стирка 10 кг 4,50 €, сушка 2 €: [OCU](https://www.ocu.org/electrodomesticos/lavadora/noticias/lavanderias-autoservicio)
- L'Express Franchise (31.03.2026, обновлено 22.06.2026): «около пяти тысяч» прачечных всех типов в Испании, autoservicio больше половины; источник не назван: [lexpress-franchise.com](https://lexpress-franchise.com/es/articulos/situacion-mercado-lavanderias-espana/)
- Сети сами заявляют: LaColada «España +1300»: [lacoladaprimus.com](https://lacoladaprimus.com/); Speed Queen около 450 в Испании (2025): [Emprendedores](https://emprendedores.es/franquicias/franquicias-actualidad/speed-queen-450-lavanderias/); La Wash «более 400» (в Испании, Португалии и Ирландии вместе): [lexpress-franchise.com](https://lexpress-franchise.com/es/articulos/situacion-mercado-lavanderias-espana/)
- По городам: официальных или отраслевых подсчётов по Barcelona, Madrid, Valencia, Sevilla, Málaga, Alicante, Zaragoza, Bilbao, Palma не нашёл. В репортаже beteve о Барселоне есть только цифры сетей: Lavaxpres около 40 точек по метрополии, La Wash около 30 франчайзи в городе (дата статьи не указана): [beteve.cat](https://beteve.cat/economia/rentar-roba-fora-casa/)
- В собственном списке точек LaColada (мой подсчёт строк, 26.11.2026): Valencia город 50, Madrid город 26, Zaragoza 14, Barcelona город 11, Alicante 7, Palma 6, Sevilla 4, Málaga 2, Bilbao 0; Comunidad Valenciana 239, Comunidad de Madrid 80, Andalucía 75, Cataluña 73: [lacoladaprimus.com/lavanderia-mas-cercana](https://lacoladaprimus.com/lavanderia-mas-cercana/)
- Источники расходятся в определениях: часть смешивает autoservicio и все типы прачечных: [modelosdeplandenegocios.com](https://modelosdeplandenegocios.com/blogs/news/lavanderia-autoservicio-espana); [lexpress-franchise.com](https://lexpress-franchise.com/es/articulos/situacion-mercado-lavanderias-espana/)

### Inferences
- Оценка: цифры 1 500–1 750 описывают 2018–2019 годы. Если сложить LaColada (1 300+ в Испании, но в публичном списке только 835 адресов) и Speed Queen (450), получается уже 1 300–1 750 только у двух сетей. С независимыми точками и другими сетями (La Wash, Bloomest, Ecolaundry, Lavaxpres, Open Wash и др.) реальный рынок в 2026 году, по оценке, 2 500–4 000 точек.
- Оценка: «В Валенсии 200 с чем-то» правдоподобно. У одной LaColada 50 точек в городе, а в выдаче Google по запросу «lavanderia autoservicio Valencia» видно много сетей (Speed Queen, Open Wash, Flander, Ecolada, KWL Aqua, Rapiddo и др.).
- Оценка: «Больше тысячи в Барселоне» не стыкуется ни с одной найденной цифрой: в OSM в городе Барселона 114 объектов shop=laundry; по стране старые оценки 1 500–1 750. Скорее всего, клиент имел в виду провинцию или все прачечные вместе с химчистками, либо ошибся. Проверить можно только полной выгрузкой Google по сетке.
- Рост после 2020 года: годовых рядов не нашёл. Есть только «почти удвоилось с 2016» (OCU) и рост сетей (Speed Queen 450 в 2025, Bloomest 75–90 точек).

### Gaps
- INE: отдельной статистики по autoservicio нет; данные DIRCE по CNAE 9601 (стирка и химчистка вместе) не искал до конца.
- Подсчётов по городам из прессы и от ассоциаций не нашёл.
- Свежих годовых данных о росте с 2020 по 2026 не нашёл.

## 2. OpenStreetMap через Overpass: сколько точек и насколько он неполон

### Takeaway
В OSM на 26.11.2026 в Испании 2 123 объекта shop=laundry, из них 1 190 помечены self_service=yes. Телефон есть только у 12%, сайт у 8%, email у 3%. По сравнению с Google OSM явно неполон: например, в Валенсии в OSM 45 прачечных при 50 точках у одной только LaColada.

### Cited Findings
- Запросы к Overpass API (зеркало maps.mail.ru; overpass-api.de в тот момент отдавал 502 «at capacity»), база OSM на 2026-11-26T13:43Z. Запрос: `area["ISO3166-1"="ES"][admin_level=2]; nwr["shop"="laundry"](area); out tags center;`: [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API)
  - Всего shop=laundry: 2 123
  - self_service=yes: 1 190; self_service=no: 104; тег не указан: 778
  - Есть телефон (phone/contact:phone/contact:mobile): 245 (11,5%)
  - Есть сайт (website/contact:website/url): 180 (8,5%)
  - Есть email: 57 (2,7%); есть часы работы: 682 (32%); есть соцсети: 20
  - Без названия: 386
  - Тег brand: Speed Queen 44, Lavomatic 19, LaColada/La Colada/Lacolada 16, La Wash 3 и др.; в названиях: «colada» 261, «la wash» 77, «speed queen» 70, «tintorer» 56, ecolaundry 43, lavomatic 32, open wash 19, bloomest 18, revolution 4
- По городам (муниципалитет, admin_level=8; всего / self_service=yes / телефон / сайт / email):
  - Barcelona 114 / 70 / 3 / 14 / 2
  - Madrid 138 / 81 / 11 / 10 / 1
  - València 45 / 34 / 4 / 2 / 1
  - Sevilla 22 / 11 / 5 / 2 / 0 (поиск по имени через регулярку, может захватить соседний муниципалитет)
  - Málaga 21 / 13 / 4 / 3 / 2
  - Alicante 12 / 7 / 1 / 2 / 1
  - Zaragoza 35 / 19 / 0 / 1 / 0
  - Bilbao 18 / 10 / 2 / 3 / 2
  - Palma 30 / 14 / 5 / 3 / 0
- Тег shop=laundry по вики OSM означает и прачечные самообслуживания, и приёмные пункты; признак самообслуживания задаётся self_service=yes: [OSM Wiki Tag:shop=laundry](https://wiki.openstreetmap.org/wiki/Tag:shop%3Dlaundry)
- Данные OSM под лицензией ODbL: можно использовать и в коммерческих целях с указанием авторства, производная база при публикации должна распространяться под той же лицензией: [OSM Copyright](https://www.openstreetmap.org/copyright)

### Inferences
- Оценка неполноты: в Валенсии в OSM 45 объектов, а у одной LaColada в городе 50 адресов. Значит, OSM не видит даже все точки одной сети; если в городе 150–250 прачечных (оценка), OSM покрывает примерно 20–30%. В Сарагосе 35 объектов OSM против 14 у одной LaColada. Для Барселоны и Мадрида OSM даёт 114 и 138.
- OSM годится как бесплатная законная основа (координаты, названия, часть брендов), но для продаж нужен телефон, а он есть только у 12% объектов OSM против примерно 96% в Google.

### Gaps
- Прямого сравнения «OSM против Google» по полному городу не делал: Google не даёт полную выгрузку без API или скрейпинга.

## 3. Сети в Испании: число точек, оборудование, год запуска

### Takeaway
Самая большая сеть LaColada Clean & Dry, это испанское подразделение (división en España) бельгийского производителя Primus, которым с 2014 года владеет Alliance Laundry Systems. Тот же Alliance владеет Speed Queen. Значит, две крупнейшие сети Испании (около 1 750 заявленных точек вместе) работают на машинах одного американского концерна. Это главный конкурент LamaLux. Слова клиента «La Colada около двух тысяч в Испании» неточны: 2 000+ это вся сеть в 10+ странах, в Испании сеть заявляет +1 300, а в публичном списке 835 адресов.

### Cited Findings
- **LaColada Clean & Dry** (сайт lacoladaprimus.com): «более 2.000» точек в 10+ странах; по странам «España +1300, Portugal +700, Honduras +40», Германия 2, Голландия 5, Мексика 5 и др.; «Desde 2013»; «Maquinaria Primus, fabricantes desde 1911»; без вступительного взноса и роялти; в подвале «División en España»: [lacoladaprimus.com](https://lacoladaprimus.com/)
- Публичный список точек LaColada (мой подсчёт, 26.11.2026): Испания 835 адресов (Comunidad Valenciana 239, Comunidad de Madrid 80, Andalucía 75, Castilla y León 75, Cataluña 73, Murcia 60, Galicia 53 и др.), Португалия 494: [lacoladaprimus.com/lavanderia-mas-cercana](https://lacoladaprimus.com/lavanderia-mas-cercana/)
- Справочник называет LaColada «сетью №1 на Пиренейском полуострове на технологии Primus / Alliance Laundry Systems», более 1 300 точек в Испании и более 700 в Португалии; юрлицо в справочнике «La Colada SL»; пакеты оборудования от 23 691 € (Basic) до 49 1xx € (Grand Urban): [abrirfranquicias.es](https://abrirfranquicias.es/la-colada-clean-dry/) (сторонний справочник, юрлицо не проверял по BORME)
- Alliance Laundry Systems купила Primus Laundry Equipment Group (Gullegem, Бельгия; заводы в Чехии и Китае; марки Primus, Lavamac, Deli), сделка закрыта 7 марта 2014 года; Speed Queen одна из основных марок Alliance: [Alliance Laundry](https://alliancelaundry.com/news/alliance-laundry-completes-acquisition-of-primus-laundry-equipment-group/)
- Кто именно дилер Primus в Испании: по сайту сети, LaColada и есть испанское подразделение Primus («División en España»); отдельного дилера не нашёл: [lacoladaprimus.com](https://lacoladaprimus.com/)
- **Speed Queen Licensed Stores**: около 450 точек в Испании в 2025 году, 0 собственных, все франчайзи, вход от 80 000 €: [Emprendedores](https://emprendedores.es/franquicias/franquicias-actualidad/speed-queen-450-lavanderias/); [L'Express Franchise](https://lexpress-franchise.com/es/franquicia/speed-queen/). Оборудование Speed Queen (Alliance).
- **La Wash**: «более 400 точек» в Испании, Португалии и Ирландии (интервью для L'Express 2026): [lexpress-franchise.com](https://lexpress-franchise.com/es/articulos/situacion-mercado-lavanderias-espana/); около 30 франчайзи в Барселоне (beteve, дата не указана): [beteve.cat](https://beteve.cat/economia/rentar-roba-fora-casa/). Марку машин не нашёл.
- **Bloomest (Miele)**: от 75 до 90 точек в Испании по разным статьям без чёткой даты; цель 300 точек за 5 лет; открывает точки на АЗС Cepsa: [Emprendedores](https://emprendedores.es/directorio-franquicias/tintorerias-lavanderias-arreglos-de-ropa/bloomest-smart-laundry); [Alicante Plaza](https://alicanteplaza.es/alicanteplaza/bloomest-abre-su-septima-lavanderia-en-alicante-y-se-fija-el-objetivo-de-superar-la-decena-este-ano); [Emprendedores, Lorca](https://emprendedores.es/franquicias/bloomest-abre-una-lavanderia-autoservicio-en-la-estacion-de-servicio-es-sutullena-cepsa-en-lorca/). Оборудование Miele.
- **Fresh Laundry**: 40 точек в 2016 году, около 50 в 2017, 15 в Барселоне (старые данные): [franquiciasaldia.es](https://www.franquiciasaldia.es/noticias/2017-11-16/fresh-laundry-abre-dos-nuevas-lavanderias-en-barcelona-y-alcanza-el-medio-centenar-de-establecimientos/). Свежих данных не нашёл.
- **Lavaxpres**: первая точка в Барселоне в 2003 году, около 40 точек по метрополии: [beteve.cat](https://beteve.cat/economia/rentar-roba-fora-casa/)
- **Revolution Laundry / Wash.ME (ME Group, бывш. Photo-Me)**: уличные киоски у супермаркетов и АЗС; ME Group заявляет более 6 000 систем Wash.ME в 12 странах, Испания в их числе; отдельной цифры по Испании не нашёл: [ME Group](https://me-group.com/me-group-services/); [wash-megroup.com](https://www.wash-megroup.com/en-uk/?p=9347). В OSM в Испании 4 объекта с «revolution» в названии.
- Ecolaundry, Open Wash, Lavomatic, CE Colada Exprés встречаются в OSM (43, 19, 32 и 1 объект по названию), данных сетей о числе точек и марке машин не нашёл.
- Girbau поставляет машины независимым прачечным (кейсы Tu Colada Vitoria, Nature Málaga): [Girbau PDF](https://www.girbau.com/hubfs/WEB/Solutions/Case_Studies/Self-Service/1609_AutoservicioTuColadaVitoria_P03292_es.pdf)

### Inferences
- Оценка: «Tu Colada», «Ecolada», «Prime Colada», «Colada Express» и т.п. это другие марки, не LaColada. При автоматическом делении нельзя считать всё со словом «colada» сетью LaColada. Сверять надо с официальным списком адресов LaColada.
- Неожиданность: в выдаче Google по Валенсии пять карточек «Lavandería autoservicio Flander», то есть у самой компании клиента есть свои точки самообслуживания.

### Gaps
- Год запуска, число точек и марка машин у Ecolaundry, Wash'n Dry, Open Wash, Lavandería Colada Express не нашёл.
- Число киосков Revolution / Wash.ME в Испании не нашёл.
- Юрлицо LaColada (La Colada SL) не проверял по BORME.

## 4. Что есть в карточке Google Maps (выборка)

### Takeaway
Слова клиента «обычно только телефон, сайт редкость» подтверждаются только наполовину: телефон есть почти у всех (около 96%), а сайт примерно у 60% (в Валенсии реже, 44%). Email в карточке Google не показывается вообще, такого поля нет.

### Cited Findings (собственная выборка во встроенном браузере, 26.11.2026, google.com/maps, запрос «lavanderia autoservicio <город>», cookie отклонены)
- Подробно открыл 12 карточек в Валенсии: телефон 12/12, сайт 5/12, часы работы 12/12, отзывы от 30 до 201 (медиана около 82), фото от 11 до 66 на карточку, кнопка «Reclamar esta empresa» (неподтверждённая карточка) 1/12. Внутри карточки есть фильтры отзывов по темам, например «máquinas 7», «secadoras 4» у одной точки Flander.
- По спискам выдачи (первые 36–38 карточек в каждом городе; телефон определялся по номеру в тексте карточки, сайт по кнопке «Sitio web»):
  - Valencia: 36 карточек, телефон 34 (94%), сайт 16 (44%)
  - Barcelona: 38, телефон 34 (89%), сайт 30 (79%)
  - Madrid: 36, телефон 36 (100%), сайт 24 (67%)
  - Sevilla: 36, телефон 36 (100%), сайт 19 (53%)
  - Всего 146 карточек: телефон 140 (96%), сайт 89 (61%)
- Отзывов в карточках выборки от 8 до 531; ни одной карточки без отзывов в первых 36 нет.
- В поле Places API есть `nationalPhoneNumber`, `websiteUri`, `regularOpeningHours`, `rating`, `userRatingCount`, `reviews`, `photos`, `businessStatus`; поля email нет: [Places API data fields](https://developers.google.com/maps/documentation/places/web-service/data-fields)

### Inferences
- Выборка смещена: Google показывает первыми популярные и ухоженные карточки. У мелких и старых точек в хвосте выдачи доля сайтов, по оценке, ниже. Сайт у сетевой точки часто ведёт на сайт сети, а не владельца.
- Email придётся искать на сайтах (где сайт есть) или через сервисы обогащения; для большинства независимых точек канал один: телефон или WhatsApp.

### Gaps
- Даты первых отзывов (возраст точки) в выборке не собирал.
- Доля подтверждённых карточек определена только по 12 карточкам Валенсии.

## 5. Способы сбора и цена

### Takeaway
Официальный путь Google Places API (New) обойдётся в десятки долларов на всю Испанию, но условия Google запрещают хранить полученные данные вне сервисов Google (кроме place ID), то есть законно «построить свою базу» из Google нельзя. Сторонние скрейперы стоят 1,5–14 $ за 1 000 точек, но нарушают условия Google. Открытые OSM (ODbL) и Overture или Foursquare OS Places (Apache 2.0 или CDLA) можно хранить законно, но они неполные.

### Cited Findings
- Цены Places API (New), $ за 1 000 запросов в первом диапазоне (0–100 тыс. в месяц) и бесплатный лимит в месяц: Text Search Essentials (IDs Only) бесплатно без лимита; Text Search Pro 32 $ (5 000 бесплатно); Text Search Enterprise 35 $ (1 000); Enterprise + Atmosphere 40 $ (1 000); Place Details Essentials 5 $ (10 000); Pro 17 $ (5 000); Enterprise 20 $ (1 000); Enterprise + Atmosphere 25 $ (1 000); Nearby Search Pro 32 $; Place Photos 7 $ (1 000): [Google Maps Platform pricing](https://developers.google.com/maps/billing-and-pricing/pricing)
- Телефон, сайт, часы, рейтинг и число отзывов относятся к SKU Enterprise; тексты отзывов к Enterprise + Atmosphere; `businessStatus` к Pro; ссылки на фото к Essentials (IDs Only): [Places data fields](https://developers.google.com/maps/documentation/places/web-service/data-fields)
- API отдаёт не больше 5 отзывов («A maximum of 5 reviews can be returned», сортировка по релевантности) и не больше 10 фото на точку: [Places API reference](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places)
- Условия Google Maps Platform, п. 3.2.3(a) «No Scraping»: нельзя «export, extract, or otherwise scrape Google Maps Content for use outside the Services», в том числе «copy and save business names, addresses, or user reviews»; п. 3.2.3(b) кэширование запрещено, кроме прямо разрешённого; п. 3.2.3(c) нельзя использовать контент Google для обучения моделей ИИ: [Google Maps Platform Terms](https://cloud.google.com/maps-platform/terms)
- Service Specific Terms, Places API п. 15.3: можно временно кэшировать только широту и долготу до 30 дней, затем удалить; п. 15.2 нельзя показывать контент Places на не-гугловой карте: [Maps Service Specific Terms](https://cloud.google.com/maps-platform/terms/maps-service-terms)
- Outscraper (по сторонним обзорам 2026): первые 500 точек бесплатно, далее 3 $ за 1 000 (до 100 тыс.), 1 $ после; поиск email и контактов около +3 $ за 1 000, проверка email около +3 $; итого с email 9–14 $ за 1 000: [scrap.io о ценах Outscraper](https://scrap.io/outscraper-pricing); [Prospeo](https://prospeo.io/s/outscraper-pricing-reviews-pros-and-cons). Официальную страницу цен не открывал.
- Apify Google Maps Scraper (compass/crawler-google-places): «от 1,50 $ за 1 000 мест», оплата по событиям; Google Maps Extractor того же автора 6 $ за 1 000; есть сторонние «актёры» с email и соцсетями: [Apify](https://apify.com/compass/google-maps-extractor/pricing); [Apify store](https://apify.com/lp/scrape-google-maps-2)
- Scrap.io: от 49 $ в месяц, экспорт в CSV и Excel вместе с email, тарифы по кредитам экспорта: [Software Advice](https://www.softwareadvice.com/marketing/scrap-io-profile/); [SyncGTM](https://syncgtm.com/blog/scrap-io-review-2026)
- PhantomBuster, Bright Data, D7 Lead Finder: цены не проверял, не нашёл.
- Overture Maps Places: в схеме есть поля `phones`, `websites`, `socials`, `emails`; лицензия зависит от источника записи: Foursquare под Apache 2.0, остальные под CDLA 2.0: [Overture Places Guide](https://docs.overturemaps.org/guides/places); [Overture release notes](https://docs.overturemaps.org/blog/2025/09/24/release-notes/)
- Foursquare OS Places: более 100 млн мест под Apache 2.0, поля сайт и email; доступ на Hugging Face после согласия поделиться контактами: [Foursquare blog](https://foursquare.com/resources/blog/products/foursquare-open-source-places-a-new-foundational-dataset-for-the-geospatial-community/); [Hugging Face](https://huggingface.co/datasets/foursquare/fsq-os-places)
- Páginas Amarillas ведёт рубрики «servicio de lavandería» по провинциям: [paginasamarillas.es](https://www.paginasamarillas.es/a/servicio-de-lavanderia/valencia/). Условия использования не проверял.

### Inferences
- Оценка стоимости через API: на всю Испанию примерно 4 000–6 000 уникальных точек. Поиск по сетке (Text Search Enterprise, около 1 500–3 000 запросов) плюс Place Details Enterprise на 5 000 точек: примерно 50–150 $ в месяц сбора, часть покроют бесплатные лимиты. Но хранить телефоны и названия в своей CRM условия Google не разрешают.
- Оценка: законный путь «база своя» такой: взять OSM, Overture и Foursquare как основу, дополнить официальным списком LaColada (адреса публичные) и сайтами сетей, а Google использовать только для ручной проверки отдельных точек менеджером.

### Gaps
- Официальные цены Outscraper, PhantomBuster, Bright Data, D7 Lead Finder не проверены.
- Покрытие Overture и Foursquare по прачечным Испании не считал (нужна загрузка Parquet, тяжело для этого компьютера).
- Bing Places как источник не исследовал.

## 6. Правовая сторона сбора

### Takeaway
Номер autónomo это персональные данные; ст. 19 LOPDGDD прикрывает только деловые контакты и, по свежей позиции AEPD, не даёт права на коммерческое повторное использование данных из чужих баз. Рассылки email без согласия ограничены ст. 21 LSSI. Массовое извлечение базы, например из Google, может нарушать derecho sui generis её владельца (практика CJEU CV-Online, 2021).

### Cited Findings
- AEPD, критерий от 16.05.2025 по делу Camerdata: ст. 19 LOPDGDD разрешает обработку профессиональных контактов, но «Cualquier tratamiento con otra finalidad deberá encontrar su base legal fuera de esta figura»; empresarios individuales «не могли разумно ожидать», что их данные будут использоваться третьими лицами в коммерческих целях; Informa, Iberinform и Datacentric обязаны удалить данные: [AEPD](https://www.aepd.es/informes-y-resoluciones/criterios-juridicos-aepd/tratamiento-datos-personales-empresarios-autonomos)
- Ст. 19 LOPDGDD: презумпция законного интереса (ст. 6.1.f GDPR) для контактов empresarios individuales, только если обращаются к ним в этом качестве и в рамках их деятельности: [BOE, LOPDGDD](https://www.boe.es/boe/dias/2018/12/06/pdfs/BOE-A-2018-16673.pdf); [Fieldfisher](https://www.fieldfisher.com/es-es/locations/spain/insights/bases-datos-empresariales)
- По Fieldfisher (вторичный источник), ст. 19 не разрешает коммерческие рассылки; они регулируются ст. 21 LSSI-CE (нужно согласие, кроме узкого исключения для своих клиентов): [Fieldfisher](https://www.fieldfisher.com/es-es/locations/spain/insights/bases-datos-empresariales)
- AEPD по скрейпингу: в ноябре 2025 года закрыла дело об инструменте анализа соцсетей, потому что обработка персональных данных не доказана (показан только агрегированный график); если персональные данные обрабатываются, применяется GDPR: [AEPD](https://www.aepd.es/informes-y-resoluciones/criterios-juridicos-aepd/herramientas-data-scraping-para-evaluacion-de-tendencias)
- EDPB Guidelines 03/2026 о веб-скрейпинге (для генеративного ИИ), приняты 07.07.2026 на общественное обсуждение: законный интерес возможен при трёхшаговом тесте; большой вес имеют технические запреты скрейпинга на сайте-источнике; различают целевой и нецелевой скрейпинг: [EDPB](https://www.edpb.europa.eu/documents/guideline/guidelines-032026-on-web-scraping-in-the-context-of-generative-ai_es); [Pinsent Masons](https://www.pinsentmasons.com/en-gb/out-law/news/eu-guidance-helps-clarify-ai-web-scraping-requirements)
- CJEU C-762/19 CV-Online Latvia (03.06.2021): владелец базы может запретить извлечение, если оно вредит его инвестициям в сбор, проверку или представление данных; нужен баланс интересов: [Cuatrecasas](https://www.cuatrecasas.com/es/spain/art/derecho-sui-generis-bases-datos-motores-busqueda-conclusiones-ag-caso-cv-online-latvia); [ECIJA / Expansión](https://www.ecija.com/actualidad-insights/expansion-el-tjue-fija-los-limites-de-la-extraccion-de-datos-de-las-paginas-web/)

### Inferences
- Оценка: данные юрлица (S.L.) с общим телефоном точки GDPR почти не затрагивают; у большинства прачечных владелец autónomo, и номер в карточке часто личный мобильный, это персональные данные. Звонок B2B по деловому номеру с указанием источника и правом отказа рискует меньше, чем рассылка email без согласия.
- Оценка: главный правовой риск скрейпинга Google это договорный (условия Google) и derecho sui generis, а не GDPR.

### Gaps
- Испанской судебной практики по ст. 133 LPI (sui generis) против скрейпинга карт не нашёл.
- Позиции AEPD именно о сборе B2B-контактов из Google Maps не нашёл.

## 7. Признаки для автоматического деления на группы

### Takeaway
Часть признаков доступна без ручной работы: сеть (по названию и сверке с официальными списками LaColada и Speed Queen), размер по числу отзывов и фото, жалобы в отзывах. Возраст по дате первого отзыва и полный текст отзывов через официальный API не получить (максимум 5 отзывов). Распознавание марки и числа машин по фото нейросетью технически возможно, но источников с проверенной точностью не нашёл, и условия Google запрещают использовать контент Google для ИИ.

### Cited Findings
- Places API отдаёт максимум 5 отзывов и 10 фото на точку: [Places API reference](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places)
- Условия Google запрещают использовать Google Maps Content для обучения, тестирования и дообучения моделей ИИ (п. 3.2.3(c)(vii)): [Google Maps Platform Terms](https://cloud.google.com/maps-platform/terms)
- В карточке Google есть темы отзывов со счётчиками (наблюдение в выборке: «máquinas 7», «secadoras 4», «precios 5» у одной точки в Валенсии) : собственная выборка 26.11.2026
- LaColada публикует полный список адресов (835 в Испании), по нему можно пометить точки сети без фото: [lacoladaprimus.com](https://lacoladaprimus.com/lavanderia-mas-cercana/)
- У LaColada фирменные цвета бирюзовый и белый (по справочнику): [abrirfranquicias.es](https://abrirfranquicias.es/la-colada-clean-dry/)
- Отзывы о брошенных киосках встречаются в открытых источниках, например на park4night «Nothing works today… Wish they were maintained» про киоск: [park4night](https://park4night.com/de/place/332297)

### Inferences
- Оценка, признаки по группам:
  - Сеть LaColada (Primus): совпадение адреса с официальным списком; не по слову «colada» в названии.
  - Сеть Speed Queen: «Speed Queen» в названии (в OSM 70 объектов) плюс официальный локатор сети.
  - Маленькие точки: мало фото и отзывов, нет сайта. Число машин по фото требует ручной разметки или модели.
  - Старые точки: возраст по самой ранней дате отзыва; официальный API её не даёт, нужен скрейпинг всех отзывов (Apify или Outscraper это умеют, но нарушают условия Google).
  - Проблемное оборудование: поиск в отзывах «máquina averiada», «fuera de servicio», «no funciona», «secadora no seca»; по API доступны только 5 отзывов.
- Оценка по фото: марки различаются логотипом на панели (Primus, Speed Queen, Girbau, Electrolux печатают имя на машине), поэтому OCR логотипа по фото интерьера реален. Надёжность модели не проверена.

### Gaps
- Описаний внешних отличий Primus, Speed Queen, Girbau и Electrolux от производителей и источников с точностью распознавания по фото не нашёл.
- Как получить больше 5 отзывов законно: кроме самого Google Business Profile API (только для владельцев своих карточек), способов не нашёл.
