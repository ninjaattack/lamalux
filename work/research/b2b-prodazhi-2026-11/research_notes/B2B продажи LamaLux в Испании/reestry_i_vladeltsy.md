# Реестры компаний и ИП в Испании, поиск владельца прачечной самообслуживания

Все проверки сделаны 26.11.2026. Ограничение: около 20 запросов, поэтому часть сервисов (Axesor, Empresia, Infocif, DatosCif, Infoempresa, libreBORME, справочники Expansión и elEconomista, открытые данные Valencia) по тарифам не проверена, см. разделы Gaps.

## 1. Сервисы-аналоги Rusprofile: что бесплатно, что платно, цены, фильтр CNAE, выгрузка

### Takeaway
Рынок держат инфомедиарии (eInforma/Informa D&B, Iberinform/Insight View, Axesor и др.). Цены на выгрузку списков по CNAE публично почти не указаны; найденные ориентиры: подписка eInforma 20 до 40 €/мес, готовые базы Iberinform «desde 500 €», Infonif 0,10 €/запись при пакете 1000 записей. Списки содержат в основном sociedades: данные autónomos из Camerdata с 2025 года из продуктов убраны по решению AEPD.

### Cited Findings
- eInforma, подписки в месяц: Plan clásico 20 € (1.000 Fichas Avanzadas/мес, 15 Perfiles/мес, 5 informes de ejecutivos/полугодие), Plan Plata 30 € (1.500 fichas, 25 perfiles, 10 informes de ejecutivos), Plan Oro 40 € (2.500 fichas, 50 perfiles, 15 informes de ejecutivos); во всех планах скидка 20% на listados de marketing. Бонусы: 60 € + 10 €, 150 € + 30 €, 300 € + 70 €, срок до двух лет. Цена listado за компанию на странице тарифов не указана; не указано, включён ли НДС. — [eInforma, Tarifas](https://www.einforma.com/modos-contratacion/pest/tarifas) (26.11.2026)
- eInforma: у сервиса есть каталог компаний по CNAE; listados и отраслевые отчёты оплачиваются с баланса; без контракта клиент видит не больше 200 профилей в месяц; продукт API Marketing (сегментированные списки) от 48 €/мес (по выдаче поиска, страницу API не открывал). — [eInforma, CNAE](https://www.einforma.com/empresas/CNAE.html); [eInforma API Marketing](https://www.einforma.com/api/api-marketing) (26.11.2026)
- eInforma: готовый файл на 10.000 компаний-экспортёров стоит 1.125 € (Excel или txt), то есть около 0,11 € за компанию (по выдаче поиска). — [eInforma, empresas exportadoras](https://www.einforma.com/marketing/empresas-exportadoras) (26.11.2026)
- eInforma, отраслевая страница CNAE 9610: 5.887 компаний в Испании (с балансом за 2024 год), за 12 месяцев создано 275, закрыто 78; разбивки по провинциям в штуках и по форме нет, только выручка по автономиям (Cataluña 440,5 млн, Madrid 236,5 млн, Canarias 99,9 млн, Baleares 99,3 млн, Comunitat Valenciana 87,0 млн, Andalucía 66,6 млн, остальные 175,4 млн). Есть отдельный отчёт по промышленным прачечным от 01.04.2026, цены на странице нет. — [eInforma, CNAE 9610](https://www.einforma.com/informes-sectoriales/cnae-9610-empresas-lavado-y-limpieza-de-prendas-de-tela-y-de-piel) (26.11.2026)
- Iberinform (Insight View, группа Crédito y Caución): списки выгружаются в PDF и Excel, готовые базы «desde 500 €», есть 15 дней бесплатного пробного доступа к Insight View и бесплатный каталог компаний по CNAE 9610. — [Iberinform, productos](https://www.iberinform.es/productos); [Iberinform, directorio CNAE 9610](https://iberinform.es/informacion-de-empresas/directorio-cnae/9610/lavado-y-limpieza-de-prendas-de-tela-y-de-piel) (26.11.2026, по выдаче поиска)
- Infonif (economia3): списки компаний под заказ по цене 0,10 € за запись при пакете 1.000 записей и 0,30 € за запись в меньшем пакете. — [Infonif, bases de datos](https://infonif.economia3.com/bases-de-datos/) (26.11.2026, по выдаче поиска, страницу целиком не открывал)
- Informa D&B (владелец eInforma) с июня 2025 прекратила обработку данных autónomos из Camerdata, и они «исчезли» из её продуктов; остальные продукты, основанные на данных компаний, не затронуты. — [Informa, Informador junio 2025](https://www.informa.es/informadores/informador-junio-2025) (26.11.2026)

### Inferences
- Оценка: список всех sociedades с CNAE 9601/9610 (около 5.900 записей) по ценам уровня Infonif или eInforma-экспортёров стоил бы порядка 600 до 1.200 € (0,10 до 0,20 € за запись), но это экстраполяция, точных цен на этот CNAE я не нашёл.
- CNAE 9610 у eInforma включает химчистки и промышленные прачечные; прачечные самообслуживания отдельным кодом не выделены, список придётся чистить по названию и сайту.

### Gaps
- Не нашёл публичных тарифов Infoempresa, Axesor, Empresia, Infocif, DatosCif, libreBORME, Camerdata и справочников Expansión и elEconomista (не успел проверить в рамках лимита запросов).
- Не нашёл, входят ли телефон и email в выгрузку listados de marketing eInforma и по какой цене.

## 2. Код CNAE и эпиграф IAE

### Takeaway
В CNAE-2009 это 96.01 «Lavado y limpieza de prendas textiles y de piel»; в CNAE-2025 (Real Decreto 10/2025) номер изменился на 96.10 «Lavado y limpieza de prendas de tela y de piel». Эпиграф IAE: группа 971 «lavanderías, tintorerías y servicios similares».

### Cited Findings
- CNAE-2025 утверждена Real Decreto 10/2025 (BOE-A-2025-587). — [BOE](https://boe.es/buscar/act.php?id=BOE-A-2025-587); [Estructura CNAE2025, Ministerio de Justicia](https://www.mjusticia.gob.es/es/Ciudadano/Registros/Documents/Estructura_CNAE2025.pdf) (26.11.2026)
- Новый код 96.10 «Lavado y limpieza de prendas de tela y de piel», в него переходит 96.01 CNAE-2009. — [SuperContable, 2025 CNAE 9610](https://www.supercontable.com/informacion/IAE/2025_CNAE_9610.Lavado_y_limpieza_de_prendas_de_tela_y_.html); [Gestoria247](https://gestoria247.com/herramientas/conversor-iae-cnae/cnae-96-10-lavado-y-limpieza-de-prendas-de-tela-y-de-piel) (26.11.2026)
- По одному из конвертеров, 96.01 (2009) распадается в 2025 на 96.10, 96.91 и 53.20; при основной деятельности «стирка и чистка одежды» код 96.10. Это вторичный источник, не INE. — [conversoriaecnae.es](https://www.conversoriaecnae.es/cnae-2009/9601/actualizacion/actualizacion-lavado-limpieza-prendas-textiles) (26.11.2026)
- Код 96.21 в CNAE-2025 это peluquerías y barberías, не прачечные (по выдаче поиска). — [billeo, CNAE 9610](https://www.billeo.es/cnae/9610) (26.11.2026)
- IAE: группа 971 «lavanderías, tintorerías y servicios similares». — [billeo, IAE 971](https://www.billeo.es/iae/971) (26.11.2026)

### Inferences
- В базах инфомедиариев одновременно встречаются старый 9601 и новый 9610; фильтр стоит ставить по обоим.

### Gaps
- Официальную таблицу соответствий INE 2009 → 2025 для 96.01 сам не открывал. Точный подэпиграф IAE (971.1 и т. п.) не проверил.

## 3. Сколько предприятий по данным INE (DIRCE), доля ИП

### Takeaway
DIRCE публикует разрез «форма × деятельность» только по группам CNAE (3 знака), а 96.01 входит в группу 960 «Otros servicios personales» вместе с парикмахерскими и др. Отдельной цифры по прачечным в DIRCE я не нашёл. В группе 960 на 01.01.2025 доля personas físicas 84,7%.

### Cited Findings
- DIRCE, таблица 73019 (обновлена 22.12.2025), группа 960 «Otros servicios personales», Испания:
  - всего: 144.865 (2022), 144.930 (2023), 150.389 (2024), 155.724 (2025);
  - personas físicas: 121.329, 122.585, 127.340, 131.839 (84,7% в 2025);
  - SL: 16.865, 16.096, 16.886, 17.810; SA: 216, 190, 178, 164; otras formas: 6.455, 6.059, 5.985, 5.911;
  - без наёмных работников в 2025: 93.770; с 1 до 2: 46.864.
  — [INE API, tabla 73019](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/73019?nult=4) (26.11.2026)
- По всей экономике на 01.01.2025: 3.310.824 предприятия, из них 1.859.925 personas físicas (56,2%). — [INE, nota de prensa DIRCE 2025](https://www.ine.es/dyngs/Prensa/es/DIRCE2025.htm) (26.11.2026)
- Перечень таблиц DIRCE в API: с деятельностью есть только 73019 (grupos CNAE 2009 × condición jurídica × estrato) и 73020 (CCAA × grupos CNAE 2009 × estrato); таблиц по классам (4 знака) нет. — [INE API, tablas operación 43](https://servicios.ine.es/wstempus/js/ES/TABLAS_OPERACION/43) (26.11.2026)
- eInforma: 5.887 компаний с CNAE 9610 с балансом 2024 (то есть фактически sociedades). — [eInforma, CNAE 9610](https://www.einforma.com/informes-sectoriales/cnae-9610-empresas-lavado-y-limpieza-de-prendas-de-tela-y-de-piel) (26.11.2026)

### Inferences
- Тезис клиента «владельцы часто autónomos» подтверждается для группы 960 в целом (85% personas físicas), но группа на большую часть состоит из парикмахерских и салонов. Для прачечных самообслуживания доля ИП может быть ниже (у них капиталоёмкое оборудование и франшизы), но цифры я не нашёл.
- Оценка: если по прачечным доля ИП того же порядка, что в 960, то 5.900 sociedades из реестров это меньшинство всех точек; с учётом франшиз и сетей реестры всё же покрывают заметную часть оборудования.

### Gaps
- Не нашёл числа предприятий именно по 96.01/96.10 по форме и провинциям; INE может дать такую выборку только платным запросом (petición a medida), цену не проверял.
- Отдельной статистики именно по lavanderías autoservicio не нашёл.

## 4. Autónomos: открытого реестра нет, что законно и что говорит AEPD

### Takeaway
Открытого реестра ИП в Испании нет: autónomos не регистрируются в Registro Mercantil (кроме добровольной записи). Главный источник данных об ИП (censo cameral через Camerdata) в 2025 году закрыт для коммерции решениями AEPD; Informa удалила эти данные. Покупка «баз autónomos/lavanderías» сейчас юридически рискованна.

### Cited Findings
- AEPD признала, что censo público de empresas Торговых палат служит только институциональным функциям палат; статья 19 LOPDGDD не даёт основания использовать его в других целях; Camerdata приказано прекратить обработку и удалить все данные empresarios individuales, переданные Cámara de Comercio de España, и прекратить их передачу Informa, Iberinform Internacional и Datacentric. — [elderecho.com](https://elderecho.com/proteccion-de-datos-multa-a-la-camara-de-comercio-por-abuso-de-datos-de-autonomos) (26.11.2026, по выдаче поиска)
- Штраф Camerdata 260.000 € от 15.04.2025 по данным трекера санкций. — [Enforcement Tracker ETid-2838](https://www.enforcementtracker.com/ETid-2838) (26.11.2026, по выдаче поиска)
- Суммы штрафов в источниках расходятся: до 500.000 € Cámara de Comercio de España по одному медиа, около 1 млн € в сумме по данным Xnet. — [xnet-x.net](https://xnet-x.net/en/xnet-wins-protect-data-self-employed-workers/); [forbes.es](https://forbes.es/?p=788391) (26.11.2026, по выдаче поиска; противоречие не разрешено)
- Informa: жалоба на решение AEPD отклонена, решение ссылается на статьи 6.1 и 14 RGPD и обязывает «cesar en el tratamiento y suprimir los datos de empresarios individuales procedentes de Camerdata»; Informa планирует иск в Audiencia Nacional; клиентам советует удалить такие данные; в качестве замены предлагает «Informes Investigados de Autónomos» (ручная подготовка аналитиками). — [Informa, junio 2025](https://www.informa.es/informadores/informador-junio-2025) (26.11.2026)
- Informa запустила YoAutónomo, бесплатную регистрацию ИП по собственному согласию (opt-in). — [Informa, YoAutónomo](https://www.informa.es/cat/informacio-empresarial/nacional/yoautonomo) (26.11.2026, по выдаче поиска)
- У AEPD есть отдельный правовой критерий по обработке данных empresarios autónomos. — [AEPD, criterios jurídicos](https://www.aepd.es/informes-y-resoluciones/criterios-juridicos-aepd/tratamiento-datos-personales-empresarios-autonomos) (26.11.2026, страницу не открывал)
- Позиция по выдаче юридического обзора: маркетинг по данным autónomos трудно основать на legítimo interés, только при очень строгих условиях. — [Fieldfisher](https://www.fieldfisher.com/es-es/locations/spain/insights/bases-datos-empresariales) (26.11.2026, страница вернула 403, взято из сниппета)
- Палата Барселоны выдаёт сертификат о членстве в своём censo, дополнительные данные платно по тарифу. — [Cambra de Barcelona, FAQs 2026](https://cambrabcn.org/wp-content/uploads/2026/07/FAQs-Certificat-pertinenca-cens_2026_esp.pdf) (26.11.2026, по выдаче поиска)

### Inferences
- Данные администраторов sociedades из BORME остаются публичными, но это тоже персональные данные; для холодного маркетинга по физлицам нужен свой анализ legítimo interés. Безопаснее писать на адрес бизнеса и через контакты, которые сама прачечная публикует (сайт, aviso legal, Google-профиль).
- Páginas Amarillas и похожие справочники не проверял.

### Gaps
- Номер резолюции AEPD (PS/…) по Camerdata в официальном тексте не открыл.
- Цены Camerdata после 2025 и есть ли там ещё ИП: не нашёл.

## 5. Как от точки на Google Maps дойти до юрлица и владельца

### Takeaway
Открытые данные мэрий дают адрес, вид деятельности и вывеску, но не titular. Реальный путь: сайт сети (aviso legal по LSSI, где обязаны указать denominación, NIF, данные Registro Mercantil), затем BORME/Registro Mercantil для sociedad. Для ИП официального открытого пути нет, только то, что видно на месте (hoja de reclamaciones, тикет).

### Cited Findings
- Barcelona, «Cens de locals en planta baixa destinats a activitat econòmica» (обновлён 02.12.2025, файл 2024): поля Nom_Activitat, Nom_Local (вывеска), адрес, координаты, Referencia_Cadastral, Data_Revisio; полей titular, NIF, razón social нет. Всего 68.024 помещения; с деятельностью «Tintoreries» (код 1600800) 422 точки, из них 222 с названием, похожим на прачечную самообслуживания (self, wash, lav, bugaderia, laundry); самое частое имя «La Wash» (около 90). — [Open Data BCN, dataset cens-locals-planta-baixa-act-economica](https://opendata-ajuntament.barcelona.cat/data/dataset/cens-locals-planta-baixa-act-economica) (26.11.2026, файл скачан и посчитан мной)
- Старый набор «cens d'activitats comercials» Барселоны выведен 07.01.2025 и заменён census de locales en planta baja. — [Open Data BCN](https://opendata-ajuntament.barcelona.cat/data/dataset/cens-activitats-comercials) (26.11.2026, по выдаче поиска)
- Madrid, «Censo de locales, sus actividades y terrazas de hostelería y restauración»: микроданные о помещениях и деятельности (эпиграфы), обновление ежедневно, CSV/JSON/XML, лицензия CC BY 4.0; на странице titular, razón social и NIF не упоминаются; точная структура в PDF «Contenido y estructura del fichero» (не открыл). — [datos.madrid.es](https://datos.madrid.es/portal/site/egob/menuitem.c05c1f754a33a9fbe4b2e4b284f1a5a0/?vgnextoid=66665cde99be2410VgnVCM1000000b205a0aRCRD) (26.11.2026)
- Registro de Franquiciadores упразднён Real Decreto-ley 20/2018 (вступил в силу 08.12.2018), обязанность сообщать данные отменена. — [Garrigues](https://www.garrigues.com/es_ES/noticia/se-modifica-el-regimen-legal-de-las-ventas-con-perdida-y-se-suprimen-los-registros-de); [BOE RDL 20/2018](https://www.boe.es/eli/es/rdl/2018/12/07/20/con) (26.11.2026)

### Inferences
- Рабочий порядок (оценка, не проверял на конкретной точке):
  1. Название сети или вывески с Google Maps → сайт → страница «nuestras lavanderías» (франчайзи по адресам) и aviso legal (франчайзер с NIF).
  2. Для франшизы: контакт идёт через франчайзера, он и есть канал на десятки точек.
  3. Для отдельной sociedad: NIF/название → бесплатные каталоги (eInforma, Iberinform, libreBORME) → administradores из BORME.
  4. Для ИП: на месте hoja de reclamaciones и тикет обычно показывают имя и NIF титуляра; это персональные данные, собирать в базу рискованно (см. раздел 4).
  5. Списки точек по городу: Barcelona и Madrid open data дают адреса и вывески бесплатно, это хорошая основа для карты рынка и выхода на сети.
- Данные мэрии Барселоны показывают, что рынок самообслуживания в городе сильно сетевой (La Wash, LavaXpress), то есть выгоднее продавать сетям и франчайзерам, чем искать 222 владельца по отдельности.

### Gaps
- Открытые данные Valencia (valencia.opendatasoft.com) и других городов не проверил.
- OEPM (товарные знаки) как путь к владельцу сети не проверял.
- Не проверял, обязана ли прачечная по закону вывешивать табличку с titular.

## 6. Самый дешёвый порядок получения списка юрлиц с administrador и контактами

### Takeaway
Цену «все юрлица с CNAE прачечных + administrador + контакты» публично не нашёл. Ориентир: около 5.900 sociedades с CNAE 9610 у eInforma; при цене 0,10 до 0,20 € за запись это порядка 600 до 1.200 € (оценка). Дешёвый старт: бесплатные каталоги по CNAE и open data городов, затем подписка eInforma 20 до 40 €/мес на точечные карточки.

### Cited Findings
- Цены ориентиров см. раздел 1: eInforma 20/30/40 €/мес и 1.125 € за 10.000 записей экспортёров; Iberinform от 500 €; Infonif 0,10 €/запись за 1.000. — [eInforma Tarifas](https://www.einforma.com/modos-contratacion/pest/tarifas); [Infonif](https://infonif.economia3.com/bases-de-datos/); [Iberinform](https://www.iberinform.es/productos) (26.11.2026)

### Inferences
- Оценка, порядок действий: (1) бесплатные отраслевые каталоги CNAE 9610 у eInforma и Iberinform для списка названий; (2) open data Madrid и Barcelona для точек и сетей; (3) запрос цены выгрузки 9601+9610 с administradores у 2 или 3 поставщиков; (4) телефоны и email брать только корпоративные и опубликованные самими компаниями.

### Gaps
- Нет публичной цены выгрузки по CNAE 9610 ни у одного поставщика; нужен запрос коммерческого предложения (не делал по правилам задачи).
