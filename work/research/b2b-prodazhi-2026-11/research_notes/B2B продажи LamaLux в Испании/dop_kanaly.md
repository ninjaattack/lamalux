# Дополнительные каналы выхода на владельцев lavanderías autoservicio в Испании (кроме рассылки по базе Google Maps)

Дата всех проверок: 26.11.2026, если не указано иное. Метод: WebSearch (standard) и WebFetch. Milanuncios и Idealista автоматическое чтение не пускают (HTTP 405 и 403), поэтому по ним цифр нет. Публичный API Wallapop через curl заблокирован правилами среды, использовались страницы категорий Wallapop через WebFetch. Браузер, входы в аккаунты, формы не использовались.

## 1. Доски объявлений и порталы продажи бизнеса

### Takeaway
Wallapop оказался живым каналом: сотни объявлений о продаже б/у промышленных стиральных и сушильных машин, среди них целые комплекты закрывающихся прачечных. Продавец б/у комплекта = владелец, который уходит или меняет оборудование; покупатель б/у = тот, кто открывает прачечную с малым бюджетом (лид для рассрочки LamaLux). Объявлений «compro» не нашёл. По Milanuncios и Idealista цифр получить не удалось.

### Cited Findings
- Wallapop, категория «Lavadora industrial»: страница показывает «364 anuncios» б/у промышленных стиральных машин (проверено 26.11.2026). Более ранний снимок поисковика показывал около 1 054 объявлений, Madrid около 465, Móstoles 202, Valencia 77, Barcelona 6; это устаревший кэш, расходится с текущими 364 — [Wallapop lavadora industrial](https://es.wallapop.com/electrodomesticos/lavadora-industrial); [Madrid](https://es.wallapop.com/electrodomesticos/lavadora-industrial/madrid); [Valencia](https://es.wallapop.com/electrodomesticos/lavadora-industrial/valencia)
- В этой категории есть комплекты закрывающихся прачечных: «Pack de maquinaria industrial para lavandería» 6 500 €; лавадора 18 кг + сушильная 25 кг 2 900 €; комплект Primer 2017 3 999 €; Miele 15 000 € «по причине выхода на пенсию, лавандерия целиком или по частям». Объявлений «compro» нет — [Wallapop lavadora industrial](https://es.wallapop.com/electrodomesticos/lavadora-industrial)
- Wallapop, категория «Secadora industrial»: «289 anuncios», есть лоты «Lavadoras y Secadora Industrial» 8 500 € за лот, «Lavadora Girbau HS-3007 y Secadora New Pol» 160 €; «compro» нет — [Wallapop secadora industrial](https://es.wallapop.com/electrodomesticos/secadora-industrial)
- Wallapop, подкатегория «Lavadora Girbau»: 24 объявления (по снимку поисковика) — [Wallapop lavadora girbau](https://es.wallapop.com/electrodomesticos/lavadora-girbau)
- Wallapop заявляет, что покупка промышленной стиральной у них в среднем на 44% дешевле новой (утверждение площадки) — [Wallapop](https://es.wallapop.com/electrodomesticos/lavadora-industrial)
- Wallapop PRO (для продавцов-профессионалов): цены расходятся. App Store: «desde 39,99 €/mes»; Subger (проверка 16.03.2026): «PRO vendedor» 29,99 €, «Destacar producto» 1,99 €; блог Shopify: 39–59 €/мес; в OCU есть жалобы на списания 39 € и на сниженную видимость PRO-профилей — [App Store Wallapop](https://apps.apple.com/es/app/wallapop-vende-y-compra/id692753615); [Subger](https://subger.com/en/service/wallapop); [Shopify](https://www.shopify.com/es/blog/como-vender-en-wallapop); [OCU reclamación](https://www.ocu.org/reclamar/lista-reclamaciones-publicas/wallapop-pro-es-un-enga-C3-B1o/77ab4e2de3ce322922); официальная страница [Wallapop PRO](https://es.wallapop.com/wallapop-pro)
- Wallapop имеет раздел «inmobiliaria/traspaso» с подкатегориями (traspaso supermercado, centro estético, franquicia); страница «traspaso-lavanderia» отдала 404 — [Wallapop traspaso](https://es.wallapop.com/inmobiliaria/traspaso); [traspaso franquicia](https://es.wallapop.com/inmobiliaria/traspaso-franquicia)
- Fotocasa: найдены объявления о traspaso работающей lavandería autoservicio (Puerto del Carmen, Lanzarote, ТЦ Matagorda), общего числа нет — [Fotocasa](https://www.fotocasa.es/en/transfer/commercial-premises/tias/puerto-del-carmen/187493333/d)
- Bizalia (портал продажи бизнеса): объявления о продаже lavandería autoservicio y tintorería в центре Мадрида и lavandería autoservicio в Мадриде — [Bizalia 103890](https://www.bizalia.com/en/download/business/103890); [Bizalia 72911](https://www.bizalia.com/en/download/business/72911)
- Engel & Völkers: lavandería 24 h в Tarragona за 165 000 € — [Engel & Völkers](https://engelvoelkers.com/es/en/exposes/c302d994-5082-5ab6-b667-09772150501d)
- Idealista news предупреждает, что объявления «se traspasa» по помещениям бывают некорректны — [idealista news](https://www.idealista.com/news/node/839917)

### Inferences
- Оценка: каждый комплект б/у в Wallapop это контакт либо с уходящим владельцем (можно предложить trade-in/выкуп и замену), либо сигнал для покупателей б/у; «покупатели б/у» не видны, потому что «compro» нет. Сообщения продавцам через чат Wallapop это холодная продажа на чужой площадке, нужно проверить правила Wallapop.
- Оценка: размещение собственных объявлений LamaLux (новая башня в рассрочку) в категориях lavadora/secadora industrial ловит тех, кто ищет б/у ради экономии.

### Gaps
- Milanuncios: число объявлений и цены продвижения не получил (HTTP 405 на автоматическое чтение).
- Idealista: число traspasos lavandería не получил (HTTP 403).
- Порталы traspasos (traspasos.com, Bizalia категории) и Milanuncios negocios: общие счётчики не нашёл.
- Число объявлений «traspaso lavandería» на Wallapop не нашёл (страница 404).

## 2. Сообщества владельцев: Facebook, Telegram, YouTube, TikTok, форумы

### Takeaway
Ни одной испаноязычной группы Facebook, Telegram-чата или YouTube-канала именно о бизнесе lavandería autoservicio в Испании с цифрами участников найти не удалось через поиск. Нашлись медиа-кейсы (El Español, Directo al Paladar, Merca2) о владельцах лавандерий, которые широко расходятся и могут быть площадкой для PR.

### Cited Findings
- Поиск групп Facebook по «lavanderías autoservicio España» не дал ни одной группы с числом участников — [поиск выполнен 26.11.2026, результатов-групп нет; источник контекста OCU](https://www.ocu.org/electrodomesticos/lavadora/noticias/lavanderias-autoservicio)
- Медиа-кейсы о владельцах: Marta, лавандерия-кафе в Барселоне, инвестиция 140 000 €, оборот около 24 000 €/мес, чистыми 3 500 € — [Directo al Paladar](https://www.directoalpaladar.com/consumidores/marta-tiene-lavanderia-cafeteria-inversion-ha-sido-140-000-euros-facturamos-unos-24-000-mensuales-a-cuenta-nos-llegan-limpios-3-500-despues-gastos-e-impuestos); [El Español, 06.03.2026](https://www.elespanol.com/mujer/estilo-vida/20260306/marta-empresaria-factura-euros-negocio-lavanderia-lavar-casa-barato/1003744158717_0.html); [El Español, 20.09.2026](https://www.elespanol.com/sociedad/20260920/marta-perez-duena-bar-lavanderia-amigos-viene-lavar-cubata/1003744383618_0.html)
- Merca2 (11.10.2025): статья «gran negocio lavanderías», цитата предпринимателя о 12 000–13 000 €/мес — [Merca2](https://www.merca2.es/2025/10/11/gran-negocio-lavanderias-2240123/)
- Гайды «как открыть лавандерию» у бизнес-медиа и сервисов для autónomos: Infoautónomos, Qonto, AyudaT Pymes (Gestron), Emprendedores — [Infoautónomos](https://www.infoautonomos.com/blog/montar-lavanderia-autoservicio/); [Qonto](https://qonto.com/es/blog/creacion/empresa/como-montar-y-abrir-una-lavanderia-autoservicio); [AyudaT Pymes](https://ayudatpymes.com/gestron/montar-lavanderia-autoservicio/); [Emprendedores](https://emprendedores.es/franquicias/analisis-sectoriales/cuanto-cuesta-abrir-una-franquicia-de-lavanderia/)

### Inferences
- Оценка: аудитория «собираюсь открыть» читает именно эти гайды (Infoautónomos, Qonto, Emprendedores, AyudaT Pymes). Спонсорский материал или упоминание LamaLux в таком гайде может работать лучше, чем поиск несуществующих сообществ.
- Оценка: журналисты El Español/Directo al Paladar регулярно пишут истории владельцев лавандерий (две статьи о разных Мартах в 2026). Кейс клиента LamaLux можно предложить им как историю.

### Gaps
- Группы Facebook, Telegram, WhatsApp, сабреддиты, форумы по лавандериям в Испании: не нашёл через веб-поиск (Facebook-группы плохо индексируются; вступать и искать внутри запрещено условиями).
- YouTube и TikTok авторы на тему «lavandería como negocio» / «ingresos pasivos»: не нашёл с цифрами подписчиков.
- Подкасты: не нашёл.

## 3. Отраслевые ассоциации и издания

### Takeaway
Специальной национальной ассоциации lavanderías autoservicio не нашёл. Есть региональные работодательские объединения тинторерий и лавандерий (Барселона, Мадрид), которые подписывают коллективные договоры, в том числе договор, покрывающий lavanderías de autoservicio в провинции Барселона. Выставка Hygienalia сотрудничает с ассоциацией AERCE.

### Cited Findings
- Gremi de Tintorers i Bugaders de Barcelona подписал коллективный договор 2025 года для «talleres de tintorería, lavanderías de autoservicio y planchado de ropa» провинции Барселона (resolució 30.09.2025) — [CCOO convenio Barcelona](https://ccoo.app/convenio/convenio-colectivo-talleres-de-tintoreria-lavanderias-de-autoservicio-y-planchado-de-ropa-de-barcelona/); [BOP Diba](https://bop.diba.cat/anuncio/ver-pdf/3823600)
- Коллективный договор industrial laundries Каталонии: со стороны работодателей Gremi de Tintorers i Bugaders de Barcelona и Associació Empresarial de Bugaderies Industrials de Girona; версия опубликована в DOGC nº 9635 от 30.03.2026 — [CCOO convenio Catalunya](https://ccoo.app/convenio/convenio-colectivo-lavanderias-industriales-de-catalunya/); [vLex](https://vlex.es/vid/bugaderies-industrials-catalunya-15737727)
- Мадрид: Asociación Profesional de Tintorerías y Lavanderías de la Comunidad de Madrid подписала с мэрией Мадрида кодекс добросовестной практики — [madrid.es CBP 2022](https://madrid.es/UnidadesDescentralizadas/Consumo/EspecialInformativo/BuenasPracticas/Ficheros%20CBP/CodigosPDF/2022_CBP_TyL.pdf)
- Мадрид: устав Asociación Empresarial de Lavanderías Industriales de la Comunidad de Madrid опубликован в BOCM 13.08.2020 — [BOCM](https://bocm.es/boletin/CM_Orden_BOCM/2020/08/13/BOCM-20200813-7.PDF)
- Национальная федерация тинторерий: в 2020 её президентом назван José Carlos Mas (информация 2020 года, текущий статус не проверен) — [Telecinco](https://telecinco.es/noticias/sociedad/tintorerias-piden-cerrar-estado-alarma_18_2918220100.html)
- Hygienalia подписала соглашение о партнёрстве с ассоциацией AERCE — [Feria Valencia](https://www.feriavalencia.com/?p=29749)
- Отраслевой портал Interempresas ведёт разделы Limpieza Industrial и календарь выставок — [Interempresas ferias](https://www.interempresas.net/Limpieza_Industrial/Ferias/)
- Валенсия: в списке гремио Agencia Tributaria для Валенсии ассоциация лавандерий не встретилась — [AEAT Valencia](https://sede.agenciatributaria.gob.es/Sede/en_gb/colaborar-agencia-tributaria/colaboracion-social-presentacion-declaraciones/relacion-entidades-acuerdo/tipo-2-asociaciones-empresarios-otros-profesionales/gremios-asociaciones-profesionalesasociaciones-autonomos-etc_/valencia.html)

### Inferences
- Оценка: Gremi de Tintorers i Bugaders de Barcelona и мадридская Asociación Profesional это самые прямые организованные точки входа к владельцам; стоит спросить у них про членство поставщика, рассылку и спонсорство.

### Gaps
- ITEL (Instituto Tecnológico de Lavandería): актуальной информации не нашёл.
- Условия рекламы, каталоги поставщиков, рассылки ассоциаций: не нашёл.
- Отраслевые журналы по лавандериям в Испании (кроме Interempresas): не нашёл.
- Валенсийская ассоциация лавандерий: не нашёл.

## 4. Выставки 2027 и рядом

### Takeaway
В 2027 году в Испании нет специализированной выставки лавандерий. Hostelco перенесён на март 2028, Texcare в ноябре 2028, EXPOdetergo в 2030. Реалистичные площадки 2027: HIP (Мадрид, 1–3 марта 2027) и франчайзинговые ярмарки (Franquishop по городам). Expofranquicia отложена без новой даты.

### Cited Findings
- HIP Horeca Professional Expo: 1–3 марта 2027, IFEMA Madrid, 11-я edición, шесть павильонов, 10:00–19:00 — [expohip.com](https://www.expohip.com/en/horeca-professional-expo/); [IFEMA HIP](https://www.ifema.es/hip); [пресс-релиз HIP 2027](https://www.expohip.com/app/uploads/sites/2/2026/06/hip-2027-da-un-salto-para-impulsar-una-nueva-etapa-para-la-hosteleria-mas-competitiva-digital-y-rentable.pdf)
- Hostelco: следующая edición 20–23 марта 2028, Barcelona Gran Via; секции лавандерий на главной странице не видно — [hostelco.com](https://www.hostelco.com/es)
- Hygienalia: биеннале Feria Valencia; edición 2025 прошла 4–6 ноября 2025 в IFEMA Madrid; даты 2027 официально не найдены, агрегаторы противоречат (Showsbee 26–28.10.2027 IFEMA; Boothsquare «ноябрь 2027», сам помечает даты как неточные) — [IFEMA Hygienalia](https://www.ifema.es/hygienalia); [Showsbee](https://www.showsbee.com/fairs/99878-Hygienalia-Pulire-2027.html); [Boothsquare](https://boothsquare.com/events/hygienalia/editions/hygienalia-nov-2027/3754bdd7-9d63-497c-b1dd-53903686d9b2/)
- Expofranquicia (IFEMA): 28-я edición отложена «до подтверждения благоприятных условий», на сайте «coming soon»; прошлый выпуск около 5 000 посетителей, 77,1% собирались купить франшизу в течение года, более 60% предприниматели/инвесторы; более 100 компаний из 18 секторов — [IFEMA Expofranquicia](https://www.ifema.es/en/expofranquicia/); [пресс-релиз о переносе](https://www.ifema.es/en/expofranquicia/press-releases/postponement-fair)
- Franquishop: Madrid 19 февраля 2026 в IFEMA Palacio Municipal («самая большая edición»), календарь также Barcelona, Málaga, Sevilla, Valencia; даты 2027 не опубликованы — [Emprendedores](https://emprendedores.es/franquicias/franquicias-actualidad/franquishop-celebrara-en-ifema-madrid-la-mayor-edicion-de-su-feria-de-franquicias/); [IFEMA Franquishop](https://www.ifema.es/franquishop)
- SIF Valencia (Salón Internacional de la Franquicia, Feria Valencia): даты 2026/2027 не нашёл; 31-я edición прошла 26–28.11.2020 — [Feria Valencia SIF 2020](https://sif.feriavalencia.com/wp-content/uploads/2020/07/PremiosFranquicia2020_web.pdf); [asest.es](https://asest.es/story/salon-internacional-de-la-franquicia/)
- Texcare International: 8–11 ноября 2028, Messe Frankfurt, раз в 4 года, билеты ещё не продаются — [Messe Frankfurt пресс-релиз](https://www.messefrankfurt.com/content/dam/messefrankfurt-redaktion/texcare/2028/press/press-releases/20260416-txc2028-neue-leitung-en.pdf); [texcare.messefrankfurt.com](https://texcare.messefrankfurt.com/)
- EXPOdetergo International: прошла 23–26.10.2026, Fiera Milano Rho, около 230 экспонентов, рекорд более 21 000 посетителей, 48% иностранцы из 124 стран; следующая в 2030 — [detergo.eu](https://detergo.eu/expodetergo/)
- EuroPropre 2027: 16–18 марта 2027 (место в сниппете не указано) — [Interempresas ferias](https://www.interempresas.net/Limpieza_Industrial/Ferias/)

### Inferences
- Оценка: в 2027 выставочный канал для LamaLux слабый; полезнее посещать франчайзинговые ярмарки как посетитель (там «собирающиеся открыть»), чем ставить стенд на HoReCa-выставках.

### Gaps
- BizBarcelona 2027: не искал детально, данных нет.
- Цены стендов и билетов: ни для одной выставки не нашёл.
- Официальные даты Hygienalia 2027 и SIF 2027: не нашёл.

## 5. Франчайзинговые порталы как генераторы заявок

### Takeaway
Франчайзинговые порталы собирают ровно «тех, кто собирается открыть». По сектору lavanderías/tintorerías Tormo насчитывает 23 марки и 1 637 точек. Франчайзинговые медиа продают пакеты с гарантированным числом лидов (Franquicias Hoy: 15–60 «referencias» в месяц). Tormo сам заявляет, что рекламу не продаёт.

### Cited Findings
- Tormo Franquicias Consulting (через KWL-Aqua/asest.es): франшизы lavanderías y tintorerías = 23 марки, 1 637 единиц бизнеса, средняя выручка 62 581 €, средняя инвестиция 47 517 € (вторичный источник) — [asest.es KWL Aqua](https://asest.es/story/kwl-aqua-franquicia/)
- Tormo в ответе на отзыв: «somos una consultora, nosotros no hacemos publicidad» — [GoWork](https://es.gowork.com/tormo-franquicias-madrid)
- Franquicias Hoy, тарифный dossier: более 100 000 визитов/мес, более 100 000 уникальных пользователей, более 700 000 просмотров; «Entre 15 y 60 referencias garantizadas cada mes» на марку; бюджет посетителей: 20–50 тыс. € 43%, 50–120 тыс. € 29%, 120–180 тыс. € 17%, более 180 тыс. € 11%; Millennials 43%, Gen X 37%; цены в тексте PDF не извлеклись — [Dossier Franquicias Hoy Tarifas](https://www.franquiciashoy.es/assets/pdf/Dossier-Franquicias-Hoy-Tarifas.pdf)
- Франшизы-конкуренты/потенциальные партнёры в каталогах: Lacolada (от 18 500 €), La Wash (инвестиция 20 001–60 000 €), Bloomest Smart Laundry (60 001–90 000 €), Lavalux, Speed Queen — [emprendedor.com](https://emprendedor.com/10-franquicias-de-lavanderia-en-las-que-puedes-invertir/); [Emprendedores La Wash](https://emprendedores.es/buscador-franquicias/la-wash-lavanderia-autoservicio/); [Emprendedores Lavalux](https://emprendedores.es/franquicias/tintorerias-lavanderias-arreglos-de-ropa/a73844/lavalux/)
- Speed Queen: по данным lexpress-franchise, «более 450 франшиз в Испании» (не проверено по первоисточнику) — [lexpress Speed Queen](https://lexpress-franchise.com/es/franquicia/speed-queen/)
- Emprendedores выпускает ежегодную «Guía de franquicias 2026» (PDF) — [Emprendedores guía 2026](https://emprendedores.es/wp-content/uploads/2026/01/gui%CC%81a-franquicias-2026.pdf)

### Inferences
- Оценка: LamaLux не франшиза, поэтому прямое размещение «как франшиза» может не подойти; варианты: размещение как «concepto llave en mano / licencia» или реклама в разделе лавандерий. Отдельная идея: франшизные сети (Lacolada, La Wash, Lavalux) сами закупают машины для франчайзи.

### Gaps
- Цены размещения на franquicias.net, mundoFranquicia, Infofranquicias, 100franquicias, Franquicias Hoy: не нашёл (PDF Franquicias Hoy без цифр в извлечённом тексте).

## 6. Партнёры-рекомендатели

### Takeaway
Найдены конкретные типы партнёров: производители центральных систем оплаты (Suzohapp My Laundry, кассы Electrolux и Girbau), фирмы проката и продажи промышленных машин (Lavatur, Getafe). Реферальных программ с вознаграждением в отрасли не нашёл.

### Cited Findings
- Suzohapp: центральная система оплаты My Laundry, управление до 32 машин, монетоприёмник Currenza C2, купюроприёмник; есть испаноязычный каталог для лавандерий — [Suzohapp Laundry brochure ES](https://eu.suzohapp.com/pdf/brochures_catalogues/2020/SUZOHAPP%20Laundry%20Brochure_ES.pdf); [MyLaundry flyer](https://new-eu.suzohapp.com/pdf/datasheet/MyLaundry_Flyer_ES.pdf)
- Electrolux Professional предлагает системы оплаты монетой, жетоном, картой и подключение к централизованной оплате — [Electrolux sistemas de pago](https://www.electroluxprofessional.com/es/equipamiento-lavanderia-comercial/sistemas-de-pago/)
- Жетоны для автомоек/лавандерий (статья о металлических жетонах) — [Interempresas](https://www.interempresas.net/Estaciones-servicio/651011-Como-fichas-metalicas-personalizadas-ayudan-a-centros-de-lavado-a-aumentar-sus-ingresos.html)
- Lavatur (Getafe): прокат и продажа промышленных стиральных машин, присутствует на proveedores.com — [proveedores.com Lavatur](https://proveedores.com/proveedores/lavatur-autoservicio-lavanderia/)
- Для ВНЖ «cuenta propia» иностранцу нужен informe de viabilidad от организации autónomos (ATA, UPTA и др.) — каждый, кто открывает лавандерию как иностранец, проходит через такие организации и gestorías — [Bloomberg Línea](https://www.bloomberglinea.com/mundo/el-trabajo-autonomo-en-espana-tiene-rostro-latino-es-una-forma-de-abrirte-camino/?outputType=amp)

### Inferences
- Оценка: организации, выдающие informe de viabilidad (ATA, UPTA и др.), и gestorías для иностранцев видят бизнес-план прачечной до покупки машин; это самая ранняя точка входа к «собирающимся открыть».

### Gaps
- Реферальные программы с вознаграждением в отрасли лавандерий Испании: не нашёл.
- Независимые SAT по промышленным машинам: списков не собирал (есть только косвенно в Europages, см. раздел 8).

## 7. Сообщества приезжих предпринимателей

### Takeaway
Иностранцы это 14% autónomos в Испании (около 467 000 на конец 2023). Конкретных русскоязычных или латиноамериканских бизнес-чатов с проверяемым числом участников не нашёл.

### Cited Findings
- Конец 2023: около 3,3 млн autónomos в Испании, около 467 000 иностранного происхождения (14%); UPTA говорит, что иностранцы «пришли создавать экономику» — [Bloomberg Línea](https://www.bloomberglinea.com/mundo/el-trabajo-autonomo-en-espana-tiene-rostro-latino-es-una-forma-de-abrirte-camino/?outputType=amp)
- Fundación Tomillo: бесплатное сопровождение предпринимателей-иммигрантов в Мадриде и Андалусии — [parainmigrantes.info](https://www.parainmigrantes.info/fundacion-tomillo-apoya-a-inmigrantes-emprendedores-en-madrid-y-andalucia/)
- Asociación de Mujeres Empresarias Iberoamericanas AMEIB-Pachamama (президент Ivette Barreto) — [Bloomberg Línea](https://www.bloomberglinea.com/economia/finanzas-personales/emprender-en-europa-siendo-migrante-un-camino-complejo-pero-no-imposible/)
- Holded публиковал материал «Emprendedores latinos en Barcelona» — [Holded](https://www.holded.com/es/magazine/emprendedores-latinos-magazine)
- Русскоязычные: Telegram-канал «Стартап виза Испания» (t.me/startup_visa_spain) упоминается на vc.ru без числа участников; канал spain4ru есть в каталоге Telemetr (цифры на странице не проверены) — [vc.ru](https://vc.ru/id248496); [Telemetr spain4ru](https://telemetr.me/content/spain4ru)

### Gaps
- Размеры русскоязычных Telegram-чатов в Испании (Валенсия, Барселона, Аликанте, Малага) и латиноамериканских сообществ: не нашёл через поиск.

## 8. B2B-каталоги

### Takeaway
Europages показывает 221 испанского поставщика по «lavadoras industriales», среди них прямые конкуренты; базовое размещение бесплатное.

### Cited Findings
- Europages: 221 испанская компания в категории «lavadoras industriales», в том числе Lacolada S.L., Lacolada Ponferrada, Lavadoras Industriales Baufor-Hydroresa, Ino-Lav, Expomaquinaria IRC, сервисы ремонта (Servicio Técnico AEG Valladolid); «Comience ahora de forma gratuita», цены платных тарифов на странице нет — [Europages](https://www.europages.es/empresas/espa%C3%B1a/lavadoras%20industriales.html)
- Сама Lavanderías Industriales Flander есть в Empresite (elEconomista) — [Empresite Flander](https://empresite.eleconomista.es/LAVANDERIAS-INDUSTRIALES-FLANDER.html)
- QDQ имеет каталог «lavanderías» по городам (в том числе Valencia) — источник списков владельцев — [QDQ lavanderías Valencia](https://www.qdq.com/a/lavanderias/valencia)
- Empresite: каталог компаний CNAE «Lavanderías» — [Empresite lavanderías](https://empresite.eleconomista.es/Actividad/LAVANDERIAS/PgNum-8/)

### Gaps
- Kompass, Solostocks, Páginas Amarillas: цены и наличие конкурентов не проверил.

## 9. Платная реклама

### Takeaway
Открытых данных о частоте запросов и CPC по нужным испанским ключам не нашёл; нужен Google Keyword Planner.

### Cited Findings
- Statista публикует средний CPC Google Ads в Испании по отраслям (декабрь 2024), детали платные — [Statista](https://www.statista.com/statistics/1243710/spain-search-advertising-cpc/)
- Пример из одного кейса по услугам в Испании: средний CPC 1,46 € (не лавандерии, несопоставимо) — [Freelancehunt](https://freelancehunt.com/en/showcase/work/google-ads-dlya-uslug-ispanii/2038907.html)

### Gaps
- Объём запросов «comprar lavadora industrial», «montar lavandería autoservicio», «secadora industrial precio», «maquinaria lavandería autoservicio»: не нашёл.
- Meta click-to-WhatsApp, LinkedIn, YouTube для этой ниши: данных не нашёл.

## 10. Офлайн и практики конкурентов

### Takeaway
Конкуренты делают контент: Electrolux «Cómo montar tu lavandería de autoservicio», статьи про рентабельность, Girbau кейсы конкретных прачечных в Испании (Madrid, Málaga, Sant Joan Despí). Калькуляторов окупаемости, jornadas de puertas abiertas и trade-in в результатах не нашёл.

### Cited Findings
- Electrolux Professional: гайд «Cómo montar tu lavandería de autoservicio: Todas las claves», статья о рентабельности, статья об истории автосервисных лавандерий; заявление «до 40% экономии на эксплуатации» (маркетинг) — [Electrolux cómo montar](https://www.electroluxprofessional.com/es/?p=20353); [Electrolux rentabilidad](https://www.electroluxprofessional.com/es/aumentar-rentabilidad-sostenibilidad-lavanderia-autoservicio/)
- Girbau публикует PDF-кейсы испанских автосервисов: «Autoservicios Madrid», «Autoservicio Nature Málaga», «La Bugaderia Sant Joan Despí» — [Girbau Madrid](https://www.girbau.com/hubfs/WEB/Solutions/Case_Studies/Self-Service/1501_%20Autoservicios%20Madrid-P03220-es.pdf); [Girbau Málaga](https://www.girbau.com/hubfs/WEB/Solutions/Case_Studies/Self-Service/1802-Autoservicio-Nature_Malaga-P03312-es.pdf); [Girbau Sant Joan Despí](https://www.girbau.com/hubfs/WEB/Solutions/Case_Studies/Self-Service/2003-LaBugaderia-StJoanEspi-P%203316-es.pdf)
- Размер рынка: OCU — число автосервисных лавандерий почти удвоилось с 2016; оценки числа точек расходятся от около 1 700–2 000 до 5 000 — [OCU](https://www.ocu.org/electrodomesticos/lavadora/noticias/lavanderias-autoservicio); [lexpress-franchise](https://lexpress-franchise.com/es/articulos/situacion-mercado-lavanderias-espana/)
- Valencia: требования санитарии для открытия автосервисной лавандерии (документ Ajuntament de València) — [Valencia requisitos](https://apigobiernoabiertortod.valencia.es/documents/20142/377518/REQUISITOS%2520HIGI%25C3%2589NICOS%2520SANITARIOS%2520PARA%2520LA%2520APERTURA%2520AUTOSERVICIOS%2520DE%2520LAVANDERIA.pdf/37df1703-2900-fc9c-c13e-0415034b8b05)

### Gaps
- Бумажные письма и визиты в B2B в Испании, наличие почтового ящика или персонала в автосервисных прачечных: не нашёл.
- Калькуляторы окупаемости, вебинары, шоурумы, jornadas de puertas abiertas, trade-in у конкурентов: не нашёл.
