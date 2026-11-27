# Страницы «ниша × город» и нишевые микросайты для LamaLux (на 14.11.2026)

Контекст: на сайте уже есть `/zonas/` (19 регионов, 155 городов) и строится `/sectores/` (22 ниши в `site/sectores/`: apartamentos-turisticos, campings, centros-de-estetica-y-spa, clinicas-y-fisioterapia, clubes-deportivos, comunidades-de-vecinos, empresas-de-limpieza, gimnasios, guarderias-y-escuelas-infantiles, hipicas, hostels-y-albergues, hoteles, lavaderos-de-coches, lavanderia-autoservicio, lavanderias-industriales, peluquerias-y-barberias, residencias-de-estudiantes, residencias-de-mayores, restaurantes-y-catering, tintorerias, veterinarias-y-peluquerias-caninas). Полный перебор 22 × 155 дал бы 3 410 страниц. README (раздел «Риск по городам») уже называет риск doorway и описывает флаг `CONFIG["INDEX_CITIES"]`.

Методика: 14.11.2026 сделано около 330 запросов к публичному endpoint подсказок `suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es` (28 городов × 9 шаблонов, ещё 12 городов × 7 шаблонов и 26 нишевых префиксов). Выдача проверена через WebSearch по 13 комбинациям. Поиск в WebSearch идёт из США, это не google.es: локального пакета и блока «Otras preguntas de los usuarios» в нём не видно (см. Gaps). Данные INE взяты через JSON API `servicios.ine.es/wstempus`; средние по городам я посчитал сам, они помечены как расчёт. Источники конкурентов: их sitemap.xml (чтение через curl).

---

## 1. Как конкуренты и похожие B2B-сайты в Испании строят страницы «услуга/ниша × город»

### Takeaway
Ни производители (Girbau, Electrolux Professional, Miele), ни продавцы оборудования для прачечных (Lavatur) не делают страниц «ниша × город». У них нишевые страницы национального уровня, а города встречаются только в кейсах. Шаблон «категория × город» массово используют только каталоги и маркетплейсы (proveedores.com, paginasamarillas, wallapop, habitissimo): за их страницами стоят реальные списки компаний или объявлений, и в выдаче по «lavadoras industriales + город» видны именно они.

### Cited Findings
**Производители и дилеры прачечного оборудования: только ниши, без городов**
- В испанском sitemap Girbau 6 отраслевых страниц: `/es-es/lavanderia-para-hoteles/`, `/es-es/lavanderia-de-autoservicio/`, `/es-es/lavanderia-industrial/`, `/es-es/lavanderia-sanitaria/`, `/es-es/lavanderia-centros-instituciones/`, `/es-es/cuidado-textil/`. Городских посадочных нет — [Girbau sector sitemap](https://www.girbau.com/es-es/sector_post-sitemap.xml)
- Город у Girbau встречается только в PDF-кейсах: «Lavandería Dovi», Alicante; «Autoservicio Nature», Málaga; «Autoservicios Madrid» — [кейс Alicante](https://www.girbau.com/hubfs/WEB/Solutions/Case_Studies/Laundry/15-12-Lavanderia%20Dovi_Alicante-P03269-es.pdf), [кейс Málaga](https://www.girbau.com/hubfs/WEB/Solutions/Case_Studies/Self-Service/1802-Autoservicio-Nature_Malaga-P03312-es.pdf), [кейс Madrid](https://www.girbau.com/hubfs/WEB/Solutions/Case_Studies/Self-Service/1501_%20Autoservicios%20Madrid-P03220-es.pdf)
- У Electrolux Professional ES есть нишевые страницы и гиды, тоже без городов: `/es/tu-negocio/pequenos-negocios/pequenos-hoteles-y-restaurantes/`, `/es/lavanderia-profesional-escuelas-infantiles/`, `/es/tipos-de-lavadoras-en-pequenos-hoteles/` — [Electrolux pequeños hoteles](https://www.electroluxprofessional.com/es/tu-negocio/pequenos-negocios/pequenos-hoteles-y-restaurantes/), [escuelas infantiles](https://www.electroluxprofessional.com/es/lavanderia-profesional-escuelas-infantiles/)
- Miele Professional выпускает отдельные брошюры по сегментам («360° Residencias Ancianos», «360° HoReCa»), без деления по городам — [Miele 360° Residencias](https://m.miele.es/media/ex/es/professional/catalogos/360°_ResidenciasAncianos_ES.pdf), [Miele 360° HoReCa](https://media.miele.com/ex/professional/es/Brochure/360%C2%B0_HoReCa_ES_.pdf)
- В sitemap Lavatur (Getafe; продажа, аренда и сервис оборудования, входит в датскую группу Nortec) 53 URL. Есть ниши `/sectores/residencias-de-estudiantes`, `/sectores/turismo`, `/sectores/residencias-geriatricas`, `/sectores/ejercito`, `/sectores/puertos-y-nauticos`, `/sectores/residencial`, городских страниц нет — [lavatur.com sitemap](https://lavatur.com/sitemap.xml)
- Франшиза прачечных Bloomest ведёт страницы `/provincia/{provincia}/` и 129 URL `/store/lavanderia-…/`. Это реальные точки, а не шаблоны — [Bloomest provincia sitemap](https://www.bloomestlaundry.es/provincia-sitemap.xml), [пример store](https://www.bloomestlaundry.es/store/lavanderia-madrid-costanilla-de-los-angeles/)

**Каталоги и маркетплейсы с шаблоном «категория × город»: за каждой страницей реальный список**
- proveedores.com: `/equipos-de-lavanderia-industrial/valencia`, `/lavanderia-industrial/malaga-ciudad`, `/lavanderia-industrial/tenerife`, `/lavadoras/sevilla`, `/lavadoras/las-palmas`, `/equipamiento-para-hosteleria/sevilla-ciudad`. На странице есть фильтры по провинциям и карточки поставщиков — [proveedores.com Valencia](https://proveedores.com/equipos-de-lavanderia-industrial/valencia), [Málaga](https://proveedores.com/lavanderia-industrial/malaga-ciudad), [Sevilla](https://proveedores.com/lavadoras/sevilla)
- Páginas Amarillas: `/a/maquinaria-para-limpieza-industrial/valencia/` — [paginasamarillas](https://www.paginasamarillas.es/a/maquinaria-para-limpieza-industrial/valencia/)
- Wallapop: `/electrodomesticos/lavadora-industrial/sevilla`, страница с объявлениями б/у — [wallapop Sevilla](https://es.wallapop.com/electrodomesticos/lavadora-industrial/sevilla)
- Не прачечная тема, B2B/B2C-услуги: habitissimo `/empresas/{servicio}/{provincia}/{municipio}`, например `/empresas/instalar-energia-solar-fotovoltaica-electricidad/alicante/alcoy` (маркетплейс с профилями компаний) — [habitissimo Alcoy](https://www.habitissimo.es/empresas/instalar-energia-solar-fotovoltaica-electricidad/alicante/alcoy); tarifasgasluz `/autoconsumo/provincias/alicante` — [tarifasgasluz](https://tarifasgasluz.com/autoconsumo/provincias/alicante); autosolar делает «город» через реальные объекты: `/instalaciones-fotovoltaicas/instalacion-solar-fotovoltaica-alicante` — [autosolar кейс Alicante](https://autosolar.es/instalaciones-fotovoltaicas/instalacion-solar-fotovoltaica-alicante)

**Кто виден в выдаче по 13 проверенным комбинациям (WebSearch, 14.11.2026)**
- «lavadoras industriales Madrid»: тендеры (contratos-publicos.comunidad.madrid, BOCM, TED), карточки proveedores.com, кейс Girbau Madrid, страница Electrolux. Дилерских городских посадочных нет — [WebSearch: тендер Comunidad de Madrid](https://contratos-publicos.comunidad.madrid/sites/default/files/PCON/2024-04/6012400163_ppt_signed.pdf), [proveedores Lavatur](https://proveedores.com/proveedores/lavatur-autoservicio-lavanderia/)
- «lavadoras industriales Sevilla»: proveedores.com `/lavadoras/sevilla`, wallapop Sevilla, TED, гиды Electrolux — [proveedores Sevilla](https://proveedores.com/lavadoras/sevilla), [wallapop](https://es.wallapop.com/electrodomesticos/lavadora-industrial/sevilla)
- «lavadoras industriales Alicante»: proveedores.com `/lavanderia-industrial/alicante`, кейс Girbau Dovi, D&B — [proveedores Alicante](https://proveedores.com/lavanderia-industrial/alicante)
- «lavadoras industriales Málaga maquinaria lavandería»: proveedores.com `/lavanderia-industrial/malaga-ciudad` и `/maquinaria/malaga-ciudad`, informa.es, кейсы Girbau — [proveedores maquinaria Málaga](https://proveedores.com/maquinaria/malaga-ciudad), [informa.es Málaga](https://www.informa.es/directorio-empresas/C033_REPARACION-MANTENIMIENTO-INSTALACION-MAQUINARIA-EQUIPOS/Provincia_MALAGA.html)
- Murcia / Zaragoza / Tenerife / Las Palmas / Valencia: везде на первых местах proveedores.com (`/lavanderia-industrial/murcia`, `/lavanderia-industrial/tenerife`, `/lavadoras/las-palmas`, `/equipos-de-lavanderia-industrial/valencia`) — [proveedores Murcia](https://proveedores.com/lavanderia-industrial/murcia), [Tenerife](https://www.proveedores.com/lavanderia-industrial/tenerife)
- «lavadora industrial para hotel Madrid» и «lavandería para gimnasio Barcelona lavadora industrial»: прачечные-услуги (Lavandería Aurora, Pompas, Alborada), гиды Electrolux для отелей, каталоги hosteleria10. Посадочных «оборудование для отелей в Мадриде» нет — [Electrolux pequeños hoteles](https://www.electroluxprofessional.com/es/tipos-de-lavadoras-en-pequenos-hoteles/), [proveedores Lavandería Alborada](https://www.proveedores.com/proveedores/lavanderia-alborada/)
- «lavandería industrial para hoteles Málaga»: только прачечные-услуги (Burmosa, Lavymar, Ceframar) и proveedores `/lavanderia-industrial/marbella` — [proveedores Marbella](https://proveedores.com/lavanderia-industrial/marbella)
- «montar lavandería autoservicio Madrid»: национальные гиды (Electrolux, Qonto, Infoautónomos, TeamSystem), страниц «монтаж в Мадриде» нет — [Electrolux montar autoservicio](https://www.electroluxprofessional.com/es/montar-lavanderia-autoservicio/), [Infoautónomos](https://www.infoautonomos.com/blog/montar-lavanderia-autoservicio/)

### Inferences
- оценка: в нише прачечного оборудования в Испании никто не держит страниц «ниша × город». Городские запросы забирают каталоги, у которых есть уникальный актив (список фирм). У LamaLux такого актива нет, поэтому шаблонная страница «lavadora industrial para hoteles en Madrid» будет соревноваться с каталогами и тендерами без собственного преимущества.
- оценка: у сильных игроков рабочая модель такая: нишевые страницы национального уровня плюс доказательства по городам в виде кейсов. Это ближе к тому, что LamaLux может сделать честно: 17 прачечных Flander в Валенсии и реальные поставки.

### Gaps
- Через WebSearch нельзя увидеть google.es: локальный пакет, блок «Otras preguntas de los usuarios», реальные позиции. Позиции конкретных URL в google.es не подтверждены.
- Не найден ни один испанский дилер прачечного оборудования со страницами «ниша × город». Поэтому нельзя проверить, ранжируется ли такой шаблон в этой нише: нет примеров ни удачных, ни наказанных.

---

## 2. Есть ли спрос на комбинации «ниша × город»

### Takeaway
Подсказки Google показывают нулевой видимый спрос на связку «оборудование для ниши + город»: 0 из 28 городов для «lavadora industrial para hotel {ciudad}», «lavadoras industriales para hoteles {ciudad}», «maquinaria lavandería {ciudad}», «secadora industrial {ciudad}». Видны только городские запросы без ниши («lavadoras industriales {ciudad}», 15 из 28) и запросы с другим намерением: услуга прачечной, потребитель ищет точку рядом, покупка готового бизнеса.

### Cited Findings
Все подсказки собраны 14.11.2026 через `suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=…`. Формат проверки: пустой список значит подсказок нет.
- **«lavadoras industriales {ciudad}»: есть для 15 из 28.** Madrid, Barcelona, Valencia, Sevilla, Zaragoza, Málaga, Murcia, Las Palmas, Bilbao, Alicante, Córdoba, Valladolid, Vigo, Tenerife, Santiago. Каждый раз подсказка одна, только сама фраза, без продолжений. Нет для Gijón, Hospitalet, Vitoria, Coruña, Granada, Elche, Benidorm, Marbella, Salamanca, San Sebastián, Ibiza, Castellón, Palma — [пример: madrid](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadoras%20industriales%20madrid), [пример: granada (пусто)](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadoras%20industriales%20granada)
- «lavadora industrial {ciudad}» (12 городов): есть Madrid (только «…segunda mano madrid»), Valencia, Málaga, Murcia, Tenerife. Нет Barcelona, Sevilla, Alicante, Palma de Mallorca, Bilbao, Zaragoza, Granada — [пример: valencia](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadora%20industrial%20valencia)
- **«lavadora industrial para hotel {ciudad}»: 0 из 28. «lavadoras industriales para hoteles {ciudad}»: 0 из 28** — [пример: madrid (пусто)](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadora%20industrial%20para%20hotel%20madrid)
- «maquinaria lavandería {ciudad}» (28), «maquinaria de lavandería {ciudad}» (12), «maquinaria lavandería industrial {ciudad}» (12), «secadora industrial {ciudad}» (28), «lavadoras industriales segunda mano {ciudad}» (12), «franquicia lavandería autoservicio {ciudad}» (12): везде 0 — [пример: maquinaria lavanderia valencia](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=maquinaria%20lavanderia%20valencia)
- Ниша без города: «lavadora industrial gimnasio», «… residencia», «… residencia de ancianos», «… apartamentos turisticos», «… peluqueria», «… veterinaria», «… camping», «… residencia estudiantes», «lavadora para gimnasio», «lavadora para hostel» дают 0. Подсказки есть только для «lavadora industrial tintoreria», «lavadora industrial restaurante», «lavadoras para residencias», «lavanderia residencia de ancianos / estudiantes», «lavanderia camping» — [пример: gimnasio (пусто)](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadora%20industrial%20gimnasio), [tintoreria](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadora%20industrial%20tintoreria)
- Префикс «lavadoras industriales para » продолжается так: lavandería, negocio, hoteles, casa, hospitales, «lavandería autoservicio», «hoteles precios». Города в продолжениях нет — [источник](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadoras%20industriales%20para%20)
- «lavandería para hoteles {ciudad}» есть только для Madrid, Barcelona, Valencia, Málaga (4 из 28). Это намерение купить услугу прачечной, а не оборудование: в префиксе «lavanderia para hotel » стоят «servicio de lavanderia para hotel», «lavanderia industrial para hotel» — [источник](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavanderia%20para%20hoteles%20)
- «lavandería industrial {ciudad}»: есть для 28 из 28, но это услуга. В подсказках Ilunion, Elis, «convenio», «reseñas» — [пример: madrid](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavanderia%20industrial%20madrid)
- «lavandería autoservicio {ciudad}»: есть для 28 из 28, но это потребитель ищет точку: «cerca de mi», «centro», «reseñas», бренды Speed Queen, Open Wash, Bloomest, 123 Wash. Отдельный инвесторский сигнал: «traspaso lavandería autoservicio {ciudad}» встречается в 8 из 12 городов (Madrid, Barcelona, Valencia, Sevilla, Málaga, Alicante, Zaragoza, Granada) — [пример: sevilla](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavanderia%20autoservicio%20sevilla), [traspaso valencia](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=traspaso%20lavanderia%20autoservicio%20valencia)
- «montar lavandería autoservicio {ciudad}»: только Madrid и Barcelona (2 из 28) — [источник](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=montar%20lavanderia%20autoservicio%20)
- Независимая выборка соседней сессии (1 945 запросов) даёт тот же результат: в группе «Geo B2B» всего 29 фраз, самые частые «lavadoras industriales canarias», «lavadora industrial tenerife», bilbao, albacete, valencia. Связки «ниша + город» для оборудования там не найдены — внутренний файл `work/research/research_notes/LamaLux план лидерства в Испании/semantica.md` (строки 40–56, 239–247)

### Inferences
- оценка: спрос на оборудование «ниша × город» в формулировках Google не виден ни для одной ниши ни в одном городе. Отсутствие подсказки не значит нулевой объём, но это сильный сигнал, что объём очень мал. Подсказки не показывают редкие фразы.
- оценка: реальный городской B2B-спрос — это «lavadoras industriales {ciudad}», примерно в 15 крупных городах, и Канары («canarias», «tenerife»). Его закрывают городские страницы `/zonas/`, а не нишевые.
- оценка: запросы «lavandería para hoteles {ciudad}» и «lavandería industrial {ciudad}» — это услуга. Посадочная с оборудованием их не удовлетворит, и в Google Ads их нужно добавить в минус-слова.
- оценка: «traspaso / montar lavandería autoservicio + город» — инвесторский сигнал в 8–10 крупных городах. Это единственная ниша, где город несёт смысл: аренда, плотность населения, конкуренция в районе.

### Gaps
- Абсолютных объёмов нет: нет доступа к Keyword Planner, Ahrefs, Semrush. Все относительные выводы помечены как оценка.
- Блок «Otras preguntas de los usuarios» и локальный пакет для этих запросов не получены: WebSearch их не показывает, а google.es через curl без обхода защиты недоступен.

---

## 3. Риски: политика Google о спаме, doorway, scaled content, обновления 2025–2026, гайд по AI-поиску

### Takeaway
Шаблонная матрица «ниша × город» прямо попадает под два примера из спам-политик Google: «страницы под регионы и города, ведущие на одну страницу» и «похожие страницы ближе к выдаче, чем к структуре сайта». В мае 2026 Google отдельно предупредил в гайде по генеративному поиску, что отдельный контент под каждую вариацию запроса нарушает политику scaled content abuse. За 2026 год было 4 спам-апдейта и 3 core-апдейта. Ноябрьский core update 2026 идёт прямо сейчас, с 10.11.2026.

### Cited Findings
- **Doorway abuse (Spam policies).** Определение: страницы создаются, чтобы ранжироваться по конкретным похожим запросам. Примеры из политики: «Having multiple domain names or pages targeted at specific regions or cities» (окончание фразы: «that funnel users to one page»); «substantially similar pages that are closer to search results» (окончание: «than a clearly defined, browseable hierarchy») — [Google Search Central: Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- **Scaled content abuse.** Определение: «many pages are generated for the primary purpose of manipulating search rankings». Среди примеров «Creating multiple sites with the intent of hiding the scaled nature of the content» и генерация многих страниц ИИ-инструментами без пользы для читателя — [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- **Мартовский пакет 2024.** 5 марта 2024 Google объявил March 2024 core update и три новые политики: scaled content abuse, expired domain abuse, site reputation abuse. Scaled content определён без оглядки на способ создания («no matter how it's created»): вручную, автоматически или смешанно. Site reputation abuse вступил в силу 5 мая 2024 — [Google Search Central Blog, 05.03.2024](https://developers.google.com/search/blog/2024/03/core-update-spam-policies)
- **Site reputation abuse, обновление 28.08.2026** (действует с 30 августа). В ЕЭЗ ручная мера по этой политике больше не влияет на выдачу напрямую («the impact of the manual action won't apply»), затронутый раздел может ранжироваться отдельно. Вне ЕЭЗ «the rest of the site won't be affected». Политика касается чужого контента на сайте-хосте, к собственным городским страницам LamaLux она не относится — [Google Search Central Blog, 08/2026](https://developers.google.com/search/blog/2026/08/update-site-reputation-policy)
- **Новая спам-политика апреля 2026: back button hijacking.** Для нашей темы не относится — [Blog 04/2026](https://developers.google.com/search/blog/2026/04/back-button-hijacking)
- **Хронология ranking-апдейтов (Search Status Dashboard):** December 2025 core (11.12.2025, около 18 дней); March 2026 spam (24.03.2026); March 2026 core (27.03.2026, около 12 дней); May 2026 core (21.05.2026, около 12 дней); June 2026 spam (24.06.2026); August 2026 spam (18.08.2026); September 2026 spam (24.09.2026, около 14 дней); **November 2026 core update начат 10.11.2026**, в статусе «Information» — [Google Search Status Dashboard](https://status.search.google.com/summary), [история Ranking](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history), [инцидент ноябрь 2026](https://status.search.google.com/incidents/WLxcJyC6jMWMfryxsKMc)
- **Гайд «Optimizing your website for generative AI features on Google Search»** (анонс в блоге в мае 2026; SEJ писал о нём 15.05.2026). В разделе о ценном «non-commodity» контенте сказано, что создание контента, цитата: «create separate content for every possible variation of how people might search», в первую очередь ради манипуляции ранжированием или ответами ИИ нарушает политику scaled content abuse. Там же Google пишет, что не нужно переживать, если вы «haven't captured every variation of how someone might seek content like yours». Для локальной видимости в AI-ответах рекомендованы Google Business Profile и фиды Merchant Center — [Google: AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Google Blog 05/2026](https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing), [SEJ, 15.05.2026](https://www.searchenginejournal.com/googles-new-ai-search-guide-calls-aeo-and-geo-still-seo/)
- **Гайд по AI-поиску, раздел про fan-out:** AI Mode и AI Overviews порождают «A set of concurrent, related queries generated by the model». То есть система сама расширяет запрос по вариациям — [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- **Пост 21.05.2025 «Top ways to ensure your content performs well in Google's AI experiences»** (John Mueller): «Focus on making unique, non-commodity content»; советует держать Business Profile в актуальном состоянии — [Google Search Central Blog, 21.05.2025](https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search)

### Inferences
- оценка: 3 410 страниц из 22 ниш × 155 городов с одинаковым шаблоном и подставленными цифрами — это ровно примеры из политик: страницы под города с одной воронкой, похожие страницы вместо иерархии, масштаб без пользы. Даже 22 × 20 = 440 страниц с одним калькулятором и одним каталогом остаются в зоне риска.
- оценка: главный риск не ручная мера, а алгоритмическое понижение. Оно может задеть весь домен, а не только раздел. Изоляция раздела в ЕЭЗ из обновления 08/2026 касается только ручных мер по site reputation abuse и на doorway и scaled content не распространяется.
- оценка: core update ноября 2026 ещё идёт. Запускать в индекс большой пакет новых шаблонных URL до его завершения (обычно 2–3 недели) — значит потерять чистую точку отсчёта для Search Console.
- оценка: при fan-out ИИ сам дробит запрос «lavadora para hotel en Málaga» на подзапросы про оборудование для отелей, Málaga и доставку. Сильная национальная страница ниши с блоком про доставку и монтаж по регионам закрывает эти подзапросы без отдельного URL под город.

### Gaps
- Официального определения, сколько городских страниц уже doorway, нет. Google порог не публикует.
- Описания содержания каждого спам-апдейта 2026 года (март, июнь, август, сентябрь) не найдены, на дашборде только даты.

---

## 4. Нишевые микросайты (отдельные домены) или один домен

### Takeaway
Отдельные домены под ниши не дают SEO-преимущества. Google прямо называет «multiple sites… hiding the scaled nature» и «multiple domain names… targeted at specific regions or cities» спамом. В Google Ads несколько доменов одного бизнеса не позволяют показать два объявления в одном рекламном месте (политика Unfair advantage). Рекомендация: один домен lamalux.es; ниши и города как разделы.

### Cited Findings
- В примерах scaled content abuse есть «Creating multiple sites with the intent of hiding the scaled nature of the content». В примерах doorway: «Having multiple websites with slight variations to the URL and home page», «multiple domain names… targeted at specific regions or cities» — [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- John Mueller (Office Hours, по SEJ от 19.04.2024): «Separate websites are not a problem». Но при работе над многими сайтами «you're not going to have a lot of time to make truly awesome websites» — [SEJ, 19.04.2024](https://www.searchenginejournal.com/google-answers-whether-having-two-sites-affects-rankings/514335/)
- Mueller, 23.05.2019: «If you make 2 websites out of one, you're not going to be twice as visible in search» — [Search Engine Roundtable, 24.05.2019](https://www.seroundtable.com/google-two-for-one-27618.html)
- Google Ads, политика «Abusing the ad network», пункт Unfair advantage: «Using the Google Network to gain an unfair traffic advantage over other participants in the auction» запрещено — [Google Ads policy: Abusing the ad network](https://support.google.com/adspolicy/answer/6020954)
- С 14.04.2025 ограничение «одно объявление одного бизнеса, приложения или сайта» действует для каждого рекламного места отдельно, а не для всей страницы выдачи. Складывать несколько объявлений одного бизнеса в одно место, в том числе через разные аккаунты или домены, по-прежнему нельзя — [SEJ, 30.03.2025](https://www.searchenginejournal.com/google-updates-unfair-advantage-policy-advertisers-react/543210/)
- Landing page experience в Quality Score определён как «How relevant and useful your landing page is to people who click your ad». Сам Quality Score — диагностика, а не вход аукциона — [Google Ads Help: About Quality Score](https://support.google.com/google-ads/answer/2404197?hl=en)
- В соседней заметке по Ads уже записано: верификацию рекламодателя постепенно проходят все, в раскрытии объявлений показывается имя рекламодателя, документы должны совпадать с организацией. Предложено раскрывать «LamaLux / Lavanderías Industriales Flander S.L.» — внутренний файл `work/research/research_notes/LamaLux план лидерства в Испании/google_ads_y_tracking.md` (строки 236–247)

### Inferences
- **Против микросайтов в SEO (оценка):** у каждого нового домена ноль ссылок, отзывов и истории. Контент о прачечной для отеля почти совпадает с `/sectores/hoteles/`, то есть дробится вес и растёт риск формулировки «multiple sites hiding the scaled nature». Обслуживать 5–20 сайтов (cookies, RGPD, Aviso legal, аналитика, скорость) дорого при команде из одного-двух человек.
- **Против микросайтов в Ads (оценка):** второй домен не даёт второго показа в том же рекламном месте. Новый домен без истории не даёт плюса к landing page experience. В раскрытии рекламодателя всё равно будет одно юрлицо, так что «независимый нишевый бренд» пользователь не увидит.
- **Доверие (оценка):** B2B-покупатель за 3–15 тыс. € проверяет компанию: CIF, адрес, отзывы, 17 прачечных Flander. На основном домене это всё уже есть. Микросайт, который ведёт заявки на тот же WhatsApp, выглядит как воронка, а не как компания.
- **Когда отдельный домен оправдан (оценка):** только для действительно другого бизнеса со своей аудиторией, например сети прачечных самообслуживания Flander для потребителей (B2C, «lavandería autoservicio cerca de mí»). Это не «ниша оборудования», это другая услуга.

### Gaps
- Официальной справки Google Ads, где прямо описан случай «один рекламодатель, несколько нишевых доменов в разных рекламных местах», не найдено. Апрельская правка 2025 известна по пересказам (SEJ), полный текст Google на странице 6020954 не показал примеров.
- Свежих (2025–2026) высказываний Google именно про микросайты не найдено. Цитаты Mueller относятся к 2019 и 2024 годам.

---

## 5. Какие открытые данные по городам делают страницу «ниша × город» действительно полезной

### Takeaway
Хорошие данные на уровне муниципалитета есть только для туризма. INE даёт помесячно по «puntos turísticos» отели (табл. 75198/75197, около 110 точек), туристические апартаменты (75193/75191) и кемпинги (75196/75194, всего 18 точек). Виды на туристическое жильё (VUT) есть по всем 8 131 муниципалитетам (табл. 39363, период 2026-M05). Хостелы и альберги есть только по CCAA, студенты — по университетам, дома престарелых — по провинциям, спортобъекты — по CCAA, DIRCE — по провинциям. Поэтому подкрепить данными пару «ниша × город» можно, по сути, только для отелей и туристического жилья.

### Cited Findings
**Туризм (INE). Все ссылки API проверены 14.11.2026, HTTP 200**

| Данные | Таблица / API | Гранулярность | Последний период | Частота |
|---|---|---|---|---|
| EOH: establecimientos, plazas estimadas, ocupación, personal por **puntos turísticos** | [jaxiT3 75198](https://www.ine.es/jaxiT3/Tabla.htm?t=75198), [API 75198](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75198?nult=12) (серия с 2005: [2076](https://www.ine.es/jaxiT3/Tabla.htm?t=2076)) | ~110 точек (муниципалитеты) | 09.2026 (provisional), изм. 23.10.2026 | месячная |
| EOH: viajeros y pernoctaciones por puntos turísticos | [jaxiT3 75197](https://www.ine.es/jaxiT3/Tabla.htm?t=75197), [API 75197](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75197?nult=1) (старая серия 2078) | ~110 точек | 09.2026 | месячная |
| EOAP (apartamentos turísticos): plazas, apartamentos, ocupación por puntos | [jaxiT3 75193](https://www.ine.es/jaxiT3/Tabla.htm?t=75193), [API 75193](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75193?nult=12); viajeros: 75191 | 90 точек | 09.2026, изм. 03.11.2026 | месячная |
| EOAC (campings): establecimientos, plazas, parcelas por puntos | [jaxiT3 75196](https://www.ine.es/jaxiT3/Tabla.htm?t=75196), [API 75196](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75196?nult=12); viajeros: 75194 | 18 точек | 09.2026, изм. 03.11.2026 | месячная |
| EOA (albergues): только по типу на уровне страны и по CCAA | [jaxiT3 46665](https://www.ine.es/jaxiT3/Tabla.htm?t=46665), [API 46665](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/46665?nult=1); CCAA: 9667, 61768 | Испания / CCAA | 09.2026 | месячная |
| VTE (estadística experimental): viviendas turísticas, plazas por **municipio** | [jaxiT3 39363](https://www.ine.es/jaxiT3/Tabla.htm?t=39363), [API 39363](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/39363?nult=1&tip=AM); % от жилфонда: 39366 | 8 131 муниципалитет | 2026-M05, изм. 24.06.2026 | ~полугодовая |
| OAT (experimental, ocupación en alojamientos turísticos по платформам) | [jaxiT3 48424](https://www.ine.es/jaxiT3/Tabla.htm?t=48424), [описание](https://www.ine.es/experimental/ocupacion/experimental_ocupacion.htm) | 106 точек | изм. 13.10.2026 | — |

- Коды операций в API INE: EOH (id 238), EOAP (239), EOAC (240), EOA (328), VTE (410), OAT (429), DIR (43) — [INE API: OPERACIONES_DISPONIBLES](https://servicios.ine.es/wstempus/js/ES/OPERACIONES_DISPONIBLES); список таблиц: `https://servicios.ine.es/wstempus/js/ES/TABLAS_OPERACION/{EOH|EOAP|EOAC|EOA|VTE|OAT|DIR}`
- Испания всего, VTE 2026-M05: 341 001 вида на туристическое жильё, 1 714 702 места — [API 39363](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/39363?nult=1&tip=A)
- Альберги, вся Испания, 09.2026 (provisional): 1 181 открытое заведение, 67 749 мест, из них 178 albergues juveniles и 905 albergues turísticos — [API 46665](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/46665?nult=1&tip=A)
- Покрытие наших 155 городов (мой расчёт по API): отели EOH есть у 75 городов (+ San Sebastián и A Coruña под другими названиями точек), апартаменты EOAP у 39, кемпинги EOAC только у 1 (Motril), VTE у всех 155 — расчёт по [API 75198](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75198?nult=12), [75193](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75193?nult=12), [75196](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75196?nult=12), [39363](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/39363?nult=1&tip=AM)

**Расчёт по API INE для городов из `/zonas/`.** Отели и апартаменты — среднее за 10.2025–09.2026, VUT — 2026-M05. Прочерк значит, что город не является punto turístico в EOAP.

| Город | Население (city_facts) | Места в отелях (EOH, ср.) | Отели (ср.) | Места в апартаментах (EOAP, ср.) | VUT, шт. | Места в VUT |
|---|---|---|---|---|---|---|
| Madrid | 3 506 730 | 95 429 | 908 | 13 289 | 10 836 | 38 513 |
| Barcelona | 1 731 649 | 87 900 | 671 | 2 944 | 8 231 | 38 864 |
| San Bartolomé de Tirajana | 54 291 | 44 841 | 75 | 28 053 | 3 851 | 16 038 |
| Benidorm | 77 327 | 42 977 | 126 | 18 447 | 2 564 | 11 670 |
| Calvià | 53 793 | 38 603 | 115 | 6 096 | 318 | 2 159 |
| Adeje | 50 021 | 37 772 | 63 | 13 610 | 3 782 | 16 321 |
| Palma | 434 786 | 37 151 | 172 | 2 192 | 538 | 3 501 |
| Sevilla | 689 423 | 26 909 | 263 | 10 613 | 6 937 | 29 690 |
| Arona | 87 793 | 21 279 | 40 | 17 873 | 3 967 | 15 625 |
| Valencia | 840 792 | 21 086 | 210 | 5 116 | 5 393 | 23 080 |
| Torremolinos | 71 329 | 19 912 | 64 | 3 299 | 2 721 | 10 929 |
| Granada | 233 975 | 15 239 | 152 | 4 680 | 3 098 | 13 861 |
| Málaga | 599 063 | 14 991 | 142 | 6 439 | 8 288 | 34 724 |
| Benalmádena | 78 338 | 13 880 | 25 | 3 339 | 3 532 | 15 656 |
| Marbella | 159 786 | 13 309 | 74 | 5 805 | 6 987 | 36 435 |
| Fuengirola | 85 211 | 10 973 | 36 | 2 846 | 2 903 | 13 319 |
| Bilbao | 351 124 | 10 418 | 100 | 2 170 | 1 257 | 4 892 |
| Alicante | 366 221 | 10 159 | 154 | 6 836 | 2 854 | 12 519 |
| Zaragoza | 693 091 | 9 564 | 74 | 1 179 | 753 | 3 357 |
| Donostia / San Sebastián | 189 866 | 9 263 (только 09.2026) | — | 2 303 | 1 350 | 5 592 |
| Córdoba | 323 262 | 7 888 | 84 | 1 698 | 2 379 | 11 283 |
| Santiago de Compostela | 100 965 | 7 100 | 133 | 702 | 420 | 1 981 |
| Las Palmas de G.C. | 381 868 | 6 976 | 52 | — | 2 786 | 9 731 |
| Mijas | 95 104 | — (не punto EOH) | — | 6 212 | 4 465 | 21 572 |
| Torrevieja | 98 533 | 1 925 | 17 | 8 894 | 3 887 | 17 195 |
| A Coruña | 251 543 | 5 214 (только 09.2026) | — | — | 445 | 1 948 |
| Murcia | 479 405 | 4 806 | 33 | — | 777 | 3 690 |
| Valladolid | 302 614 | 3 898 | 35 | — | 259 | 942 |

Источники таблицы: [API 75198](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75198?nult=12), [API 75193](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75193?nult=12), [API 39363](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/39363?nult=1&tip=AM); население из `work/geo/city_facts.json`.
- Осторожно с сопоставлением названий. В таблице 39363 муниципалитеты и провинции называются одинаково: «Alicante» как провинция даёт 32 148 VUT, как муниципалитет 03014 — 2 854. Сопоставлять нужно по коду INE муниципалитета (`MetaData.Codigo`), а не по имени — [API 39363 с метаданными](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/39363?nult=1&tip=AM)

**Студенты и университеты**
- Estadística de Estudiantes Universitarios (SIIU, Ministerio de Ciencia, Innovación y Universidades): последний курс 2025-2026 (avance), опубликован 06.10.2026 — [страница статистики](https://www.ciencia.gob.es/Ministerio/Estadisticas/SIIU/Estudiantes.htm)
- Таблицы Grado есть по стране, по CCAA и по университетам (10 таблиц «Resultados por universidad»). Таблиц по провинции или муниципалитету центра и по кампусу нет, провинция есть только как место проживания студента — [PX-каталог GRADO_MATRIC](https://estadisticas.ciencia.gob.es/dynPx/inebase/index.htm?type=pcaxis&path=/Universitaria/ESTU/GRADO_MATRIC/&file=pcaxis&l=s0); Máster: [MASTER_MATRIC](https://estadisticas.ciencia.gob.es/dynPx/inebase/index.htm?type=pcaxis&path=/Universitaria/ESTU/MASTER_MATRIC/&file=pcaxis&l=s0)
- На datos.gob.es есть набор «Estudiantes matriculados en estudios de Grado por sexo, tipo de universidad y centro» (издатель с кодом a13; по коду DIR3, вероятно, Comunidad de Madrid, не проверено) — [datos.gob.es](https://datos.gob.es/es/catalogo/a13002908-estudiantes-matriculados-en-estudios-de-grado-por-sexo-tipo-de-universidad-y-centro)
- Поле `unis` в `city_facts.json` собрано из Wikidata и неполное: у Barcelona всего 4 университета. Для страниц лучше брать число студентов из SIIU по университету с ручной привязкой к городу — внутренний файл `work/geo/city_facts.json`

**Дома престарелых**
- CSIC «Envejecimiento en red. Estadísticas sobre residencias: distribución de centros y plazas residenciales por provincia». На странице последний выпуск — Informe nº 24, опубликован 31.10.2019, данные 2019 года (страница сама расходится: «abril» или «julio» 2019). Гранулярность — провинция. Статистика неофициальная: компетенция у CCAA — [страница CSIC](https://envejecimientoenred.csic.es/estadisticas-sobre-residencias-distribucion-de-centros-y-plazas-residenciales-por-provincia/), [PDF 2019](https://envejecimientoenred.csic.es/wp-content/uploads/2024/11/enred-estadisticasresidencias2019.pdf), [PDF 2020 (HTTP 200)](https://envejecimientoenred.csic.es/wp-content/uploads/2021/01/enred-estadisticasresidencias2020.pdf)

**Спортобъекты и спортзалы**
- DEPORTEData, раздел «Instalaciones y espacios deportivos»: на странице «Último dato publicado: 2005» (Censo Nacional de Instalaciones Deportivas 2005), обновлено 31.05.2024. PX-таблицы 1.1–1.7 (изм. 28–29.05.2024) с измерением только «Comunidad autónoma» — [результаты](https://www.educacionfpydeportes.gob.es/mc/deportedata/instalaciones/resultados.html), [PX-таблицы](https://estadisticas.educacion.gob.es/DeporteDynPx/deportebase/index.htm?type=pcaxis&path=/instalaciones-espacios/2024/&file=pcaxis)
- Муниципальные данные есть только в региональных и местных порталах, например censo Euskadi, Tenerife, Madrid — [Censo de instalaciones deportivas de Euskadi](https://datos.gob.es/en/catalogo/a16003011-censo-de-instalaciones-deportivas-de-euskadi1), [Madrid: instalaciones deportivas básicas](https://datos.gob.es/en/catalogo/l01280796-deportes-instalaciones-deportivas-basicas-municipales1)

**Компании: hostelería, тинторерии, спортзалы (DIRCE и другие)**
- В INE DIRCE опубликованы только данные по стране, CCAA и провинциям. Последняя дата — 01.01.2025, публикация 11.12.2025. Таблиц «por municipios» в разделе результатов нет — [INE DIRCE resultados](https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736160707&menu=resultados&idp=1254735576550), [провинции](https://www.ine.es/dynt3/inebase/index.htm?padre=54&capsel=3924); в API операция DIR содержит 14 таблиц, все не ниже провинции (например 73019, 73020) — [API TABLAS_OPERACION/DIR](https://servicios.ine.es/wstempus/js/ES/TABLAS_OPERACION/DIR)
- У INE есть старая методичка муниципальной разработки DIRCE (PDF 2014). По сводке поиска: муниципалитеты до 1 000 жителей получают только итог, от 5 000 — расширенный набор видов деятельности, Madrid и Barcelona исключены. Актуальных таблиц не нашёл — [INE metodología municipios DIRCE](https://www.ine.es/daco/daco42/dirce/metodologia_municipios_dirce.pdf)
- ViME (Banco de España и INE): муниципалитет и почтовый индекс, но только 14 разделов CNAE (hostelería целиком = раздел I), переменные — занятость, активы, продажи. Только интерактивно, на декабрь 2022 и 2023 годов — [ViME описание](https://www.bde.es/webbe/es/estadisticas/recursos/visualizador-multilocalizacion-empresarial-vime.html), [визуализатор](https://app.bde.es/ree_mle/)
- Городские переписи помещений с видом деятельности (можно посчитать рестораны, прачечные, тинторерии, спортзалы): Madrid — «Censo de locales, sus actividades y terrazas de hostelería y restauración»; Barcelona — «Cens de locals en planta baixa destinats a activitat econòmica». Обе ссылки дают HTTP 200 — [datos.gob.es Madrid](https://datos.gob.es/catalogo/l01280796-censo-de-locales-sus-actividades-y-terrazas-de-hosteleria-y-restauracion), [Open Data BCN](https://opendata-ajuntament.barcelona.cat/data/dataset/cens-locals-planta-baixa-act-economica)

### Inferences
- оценка: настоящая местная фактура для «hoteles × город» — это места, число отелей, загрузка и пик сезона из EOH, и из них расчёт «типичный отель города X на N мест ≈ M кг белья в день → пак LamaLux». Для «apartamentos turísticos × город» — число VUT и мест (VTE) плюс местные правила регистрации. Для остальных 18 ниш данных по городу нет: страница будет нишевой страницей с подставленным названием города, то есть doorway.
- оценка: hostels y albergues, campings, residencias de mayores, gimnasios, clubes, peluquerías, veterinarias, tintorerías, restaurantes на уровне города открытыми данными не подкрепить. Исключение — Madrid и Barcelona через городские переписи помещений.
- оценка: на Канарах (San Bartolomé de Tirajana, Adeje, Arona) и Costa del Sol (Torremolinos, Benalmádena, Marbella, Fuengirola, Mijas, Estepona) мест в отелях и апартаментах больше, чем во многих столицах провинций, но население мало, а в подсказках есть «canarias» и «tenerife», а не муниципалитеты. Логичнее один региональный хаб «hoteles en Canarias / Costa del Sol», чем 10 страниц муниципалитетов.

### Gaps
- Открытой статистики мест в студенческих резиденциях по городам (colegios mayores и частные) не найдено. Есть только отраслевые отчёты консультантов, которые в этой сессии не проверялись.
- Imserso «Servicios Sociales dirigidos a las personas mayores en España» и реестры центров по CCAA не проверялись.
- Публичная статистика по городам из нового Registro Único de Arrendamientos (2025) не искалась.
- Выпуск CSIC с данными новее 2020 года на сайте не найден. Возможно, он есть под другим URL.

---

## 6. Рекомендация: что строить, что нет, URL, перелинковка, index/noindex, Ads, сколько страниц

### Takeaway
Матрицу «ниша × город» не строить. На первом этапе 10–14 страниц «ниша × город/регион» только для отелей, туристического жилья и инвестора в прачечную самообслуживания. Строить только там, где есть данные INE и хотя бы одно собственное доказательство LamaLux или Flander. Остальное закрывают 22 национальные страницы `/sectores/` и выборочно индексируемые `/zonas/`. Микросайты не делать. В Ads гео задаётся таргетингом, объявления ведут на национальные нишевые страницы.

### Cited Findings (на чём основано)
- Спрос «оборудование ниши + город» в подсказках равен нулю; городской спрос без ниши есть примерно в 15 городах — раздел 2 выше ([пример подсказки](https://suggestqueries.google.com/complete/search?client=firefox&hl=es&gl=es&q=lavadora%20industrial%20para%20hotel%20madrid))
- Политики doorway и scaled content, гайд по AI-поиску 2026 — раздел 3 ([Spam policies](https://developers.google.com/search/docs/essentials/spam-policies), [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide))
- Данные по городу есть только для туризма — раздел 5 ([API 75198](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75198?nult=12), [API 39363](https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/39363?nult=1&tip=AM))
- Конкуренты-производители: ниши плюс кейсы, без городов — раздел 1 ([Girbau sector sitemap](https://www.girbau.com/es-es/sector_post-sitemap.xml), [Lavatur sitemap](https://lavatur.com/sitemap.xml))

### Inferences (конкретный план, всё помечено как оценка)

**1. Что строить (фаза 1: 10–14 URL), оценка**

| Ниша | Города / регионы | Почему (данные) | Обязательная местная фактура |
|---|---|---|---|
| `hoteles` | Madrid, Barcelona, Palma, Sevilla, Valencia, Málaga (6) | 15–95 тыс. мест и 140–900 отелей по EOH; подсказки «lavadoras industriales {ciudad}» есть у 5 из 6 (у Palma нет) | Места, число отелей, загрузка и пиковый месяц из EOH; расчёт кг/день для «типичного отеля города»; срок доставки и монтажа из Валенсии; реальный клиент или фото, если есть |
| `hoteles` (регион) | Canarias (S. Bartolomé de Tirajana, Adeje, Arona, Las Palmas), Costa del Sol (Torremolinos, Benalmádena, Marbella, Fuengirola), Costa Blanca (Benidorm, Alicante) — 2–3 хаба | 40–45 тыс. мест в Benidorm и S. Bartolomé; подсказки «lavadoras industriales canarias / tenerife» (см. semantica.md) | Таблица муниципалитетов региона из EOH и EOAP; логистика на острова (морская доставка, IGIC — проверить); сервис |
| `apartamentos-turisticos` | Madrid, Málaga, Barcelona, Sevilla, Valencia (до 5) | 5–11 тыс. VUT в каждом городе (VTE 2026-M05) | Число VUT и мест; местные или региональные правила для VUT; расчёт под гестора на N квартир |
| `lavanderia-autoservicio` (инвестор) | Valencia (17 прачечных Flander), Madrid, Barcelona (2–3) | Подсказки «montar … madrid / barcelona», «traspaso … {ciudad}» | Только реальное: собственные точки Flander в Валенсии (адреса, фото, загрузка); для Madrid и Barcelona — плотность населения, аренда (источник проверить), публичный перечень конкурентов не публиковать |

**2. Что не строить (оценка)**
- Остальные 18 ниш × любые города (gimnasios, peluquerías, veterinarias, campings, hípicas, residencias de mayores и estudiantes, clínicas, lavaderos de coches, comunidades de vecinos, guarderías, restaurantes, tintorerías и т. д.): нет спроса в подсказках и нет городских данных. Исключение — когда появится реальный кейс клиента в городе: тогда это страница кейса `/casos/{slug}/`, а не «ниша × город».
- Страницы под муниципалитеты-курорты по отдельности (Adeje, Arona, Calvià…): только внутри регионального хаба.
- Страницы под запросы-услуги («lavandería para hoteles {ciudad}», «lavandería industrial {ciudad}»): LamaLux эту услугу не продаёт.
- Нишевые микросайты на отдельных доменах.

**3. URL и иерархия (оценка)**
- Канонический вид: `/sectores/{nicho}/{ciudad-o-region}/`, например `/sectores/hoteles/madrid/`, `/sectores/hoteles/canarias/`, `/sectores/apartamentos-turisticos/malaga/`. Главное намерение — ниша, контент про нишу, город его уточняет. Хлебные крошки: Sectores › Hoteles › Madrid.
- Не делать вторую копию `/zonas/comunidad-de-madrid/madrid/hoteles/`. Со страницы города `/zonas/…/madrid/` ставить ссылку-блок «Para hoteles en Madrid» на `/sectores/hoteles/madrid/`.
- Слаги городов брать из `city_facts.json` (`slug`), региональные хабы называть по сложившимся названиям (canarias, costa-del-sol, costa-blanca).

**4. Перелинковка (оценка)**
- `/sectores/hoteles/` содержит блок «Hoteles por ciudad» только с реально существующими страницами (6–9 ссылок), без пустых городов.
- Страница «ниша × город» ведёт на свою нишу, на страницу города в `/zonas/`, на 2–3 соседние страницы той же ниши (если они есть) и на модели и паки из расчёта.
- Никаких футеров и мега-меню «все ниши × все города». Это и есть «closer to search results than a browseable hierarchy».

**5. Правила index/noindex (оценка)**
- Индексировать страницу «ниша × город», только если выполнены все условия: (а) не меньше 3 уникальных местных показателей из официального источника со ссылкой и периодом; (б) не меньше 1 собственного местного элемента (поставка, монтаж, клиент, фото, сроки и стоимость доставки именно туда); (в) расчёт оборудования на местных данных; (г) отличие от национальной нишевой страницы по тексту не меньше 40–50 % (порог мой, Google его не публикует). Если что-то не выполнено: `noindex,follow` и не включать в sitemap.
- `/zonas/` (155 городов): заменить глобальный `INDEX_CITIES` на белый список. Индексировать около 15–25 городов, где есть подсказка «lavadoras industriales {ciudad}» или данные EOH и VTE, и где появилась местная фактура. Остальные `noindex,follow`, но оставить их для пользователей и перелинковки. Это совпадает с выводами `geo_y_offsite.md` и README.
- Запуск фазы 1 — после завершения ноябрьского core update 2026 (начат 10.11.2026). Публиковать партиями по 3–5 URL и смотреть Search Console (показы и индексацию) 4–6 недель.

**6. Google Ads (оценка)**
- Гео задаётся таргетингом по местоположению, а не отдельными посадочными. Нишевые группы объявлений ведут на `/sectores/{nicho}/` (вывод совпадает с `google_ads_y_tracking.md`).
- Отдельную кампанию «hoteles Madrid / Barcelona / Baleares / Canarias» можно вести на `/sectores/hoteles/{ciudad}/`, если страница уже существует и проиндексирована по правилам выше. Отдельные noindex-клоны только под Ads не плодить: допустимо 1–3 тестовые посадочные с `noindex`, исключённые из sitemap и перелинковки.
- В минус-слова: «servicio», «alquiler de ropa», «lavandería industrial cerca», «convenio», «trabajo», «reseñas», «cerca de mí» (для B2B-кампаний), «segunda mano» (если б/у не продаётся).
- Один домен, один аккаунт, одно юрлицо в верификации. Микросайты не дают лишних показов в том же рекламном месте (Unfair advantage).

**7. Сколько страниц получится (оценка)**
- Сейчас: 155 городов + 19 регионов + 22 ниши.
- Фаза 1: +10–14 URL «ниша × город/регион» (6 hoteles-городов + 2–3 hoteles-региона + до 5 apartamentos + 2–3 autoservicio-инвестор), из них в индексе только те, что прошли правила из п. 5.
- Фаза 2 (через 3–6 месяцев, по данным Search Console и реальным кейсам): до ~25–30 URL. Добавлять города с hoteles ≥ 10 тыс. мест (Granada, Bilbao, Alicante, Zaragoza, Córdoba, Santiago) и residencias-de-estudiantes в университетских городах, только при наличии кейса.
- Против полной матрицы 3 410 URL или «топ-20 городов × топ-10 ниш» = 200 URL: обе превышают реальный спрос и доступные данные.

### Gaps
- Нет данных о реальных поставках LamaLux и Flander по городам (вопросы клиенту 6–10 из README). Без них ни одна страница «ниша × город» не проходит пункт (б), и фаза 1 остаётся в `noindex`.
- Нет объёмов поиска (Keyword Planner): приоритеты городов внутри фазы 1 выбраны по данным INE и наличию подсказок, а не по объёму.
- Логистика на Канары (IGIC, морская доставка) для хаба «Canarias» не проверялась.
