# WhatsApp-бот по ремонтам и страховым случаям для прачечных самообслуживания в Испании: фактическая база

Все источники проверены 26.11.2026 (поиск WebSearch и чтение страниц WebFetch / pdftotext). Где факт пришёл только из поисковой сводки, а не со страницы, это помечено «по сводке поиска».

## 1. Страхование lavanderías autoservicio: какие полисы, кто продаёт, обязательна ли страховка

### Takeaway
Отдельного массового продукта «seguro para lavanderías» в Испании я не нашёл: прачечные страхуются обычным seguro multirriesgo de comercio / multirriesgo empresarial, а avería de maquinaria, pérdida de beneficios и responsabilidad civil это опции, которые надо докупить. В основном покрытии Mapfre машины страхуются по valor real (с износом), а avería de maquinaria имеет франшизу 150 € за случай.

### Cited Findings
- Mapfre Multirriesgo Empresarial: основная обязательная гарантия только «incendio y riesgos complementarios» (incendio, rayo, explosión, fenómenos atmosféricos, daños eléctricos, actos vandálicos); daños por agua, rotura de cristales, robo, daños estéticos, pérdida de explotación, avería de maquinaria, responsabilidad civil, asistencia это опции. Источник: [Mapfre, guía práctica multirriesgo empresarial (PDF)](https://www.mapfre.es/media/guia-practica-multirriesgo-empresarial.pdf)
- Там же: «La maquinaria a valor real, es decir, se aplicará depreciación por uso y antigüedad, al valor de nuevo en el mercado»; мебель (mobiliario) при этом по coste de reposición a nuevo. Источник: [Mapfre guía](https://www.mapfre.es/media/guia-practica-multirriesgo-empresarial.pdf)
- Там же: avería de maquinaria покрывает «daños internos de la maquinaria derivados de hechos tales como la impericia o negligencia, errores de diseño, desgarramientos, cuerpos extraños, etc.»; франшиза avería de maquinaria 150 €/siniestro; pérdida de explotación с временной франшизой 24 часа; при автоматической ревалоризации сумм Mapfre не применяет regla proporcional, если сумма не ниже 90% стоимости. Источник: [Mapfre guía](https://www.mapfre.es/media/guia-practica-multirriesgo-empresarial.pdf)
- Там же: опция asistencia даёт телефон для срочной отправки мастеров, но «siendo el importe de las piezas por cuenta del asegurado» (это про компьютеры). Источник: [Mapfre guía](https://www.mapfre.es/media/guia-practica-multirriesgo-empresarial.pdf)
- Bankinter: avería de maquinaria это гарантия дополнительная к multirriesgo, не базовая; базовые: incendio, explosión, rayo, lluvia, viento, inundación, pedrisco, nieve (по сводке поиска). Источник: [Bankinter, seguros multirriesgo](https://www.bankinter.com/empresas/seguros/seguros-multirriesgo)
- Hiscox: в модуле multirriesgo daños materiales есть отдельная «Sección 2: Equipos Electrónicos y Avería de maquinaria» (по сводке поиска). Источник: [Hiscox, módulo multirriesgo (PDF)](https://www.hiscox.es/documentos/hiscox_modulo_multirriesgo_danos_materiales_0.pdf)
- Продукты для коммерции с открытыми condiciones generales: Ocaso Comercio Plus, Caser Seguro Comercios, Reale Multirriesgo Industrial (IPID), Generali (IPID maquinaria). Содержимое этих PDF я не читал. Источники: [Ocaso Comercio Plus](https://www.ocaso.es/media/documentos/condicionado-general/condiciones-generales-comercio-plus.pdf), [Caser comercios](https://www.CASER.ES/documents/473773/475030/Seguro-comercios-condiciones-generales.pdf), [Reale IPID 843](https://www.reale.es/es/Documents/IPID.%20843%20-%20Reale%20Multirriesgo%20Industrial.pdf), [Generali IPID maquinaria](https://externos.prep.generali.es/content/dam/generali-seguros/web/empresas/ingenieria/maquinaria-/IPID_G_ARTE_00066.pdf)
- Правовая рамка самих прачечных: Real Decreto 1453/1987; ответственность заведения самообслуживания «limitada al buen funcionamiento de la maquinaria y a la calidad de los productos de limpieza»; инструкции и условия безопасности должны висеть на виду. Об обязательном страховании RC страница не говорит. Источник: [Comunidad de Madrid, lavanderías sin dependiente](https://www.comunidad.madrid/node/73414)
- США для сравнения (не Испания): The Hartford продаёт отдельный laundromat insurance (BOP + RC). Источник: [The Hartford](https://www.thehartford.com/es/business-insurance/laundromat-insurance)

### Inferences
- Оценка: для бота ключевой вопрос первым шагом «есть ли у вас в полисе avería de maquinaria / daños eléctricos / daños por agua», потому что без опции avería de maquinaria внутренняя поломка машины почти наверняка не покрыта, а покрыты только внешние причины (скачок напряжения, вода, вандализм, пожар).
- Оценка: из-за valor real по машине 8–10 лет выплата при полной гибели будет сильно урезана износом; это и есть повод предложить новую машину с рассрочкой, закрыв разницу.
- Оценка: ответственность прачечной перед клиентом за испорченные вещи ограничена исправностью машин (RD 1453/1987), поэтому RC за вещи клиентов в основном срабатывает, если виновата неисправная машина; отчёт техника о неисправности тут становится доказательством.

### Gaps
- Не нашёл ни одного испанского страховщика или брокера с продуктом именно «para lavanderías autoservicio» и ни одной опубликованной премии для прачечной.
- Не нашёл норму, делающую страховку для lavandería autoservicio обязательной (на уровне RD 1453/1987 и страницы Comunidad de Madrid её нет). Региональные требования и требования арендодателя/франшизы не проверял.
- Не прочитал условия Allianz, Zurich, Generali, Catalana Occidente для комерции.

## 2. Порядок страхового случая: parte, сроки, perito, документы, ремонт или замена, исключения

### Takeaway
Закон даёт 7 дней на уведомление, 40 дней страховщику на выплату минимальной суммы, мора после 3 месяцев. Главные исключения avería de maquinaria: износ, defecto propio, conservación defectuosa и то, за что отвечает производитель или поставщик. Значит, технический отчёт, который отделяет «внезапную причину» от «износа», решает исход случая.

### Cited Findings
- Ley 50/1980, art. 16: уведомить о siniestro «dentro del plazo máximo de siete días de haberlo conocido», если полис не даёт больший срок; за опоздание страховщик может требовать возмещения вреда от задержки. Источник: [BOE, Ley 50/1980 consolidada](https://www.boe.es/buscar/act.php?id=BOE-A-1980-22501)
- Art. 18: страховщик платит минимальную сумму, которую он точно должен, «dentro de los cuarenta días, a partir de la recepción de la declaración del siniestro»; может заменить деньги ремонтом или reposición, если это допускает полис и согласен страхователь. Источник: [BOE](https://www.boe.es/buscar/act.php?id=BOE-A-1980-22501)
- Art. 20: мора, если не заплачено за 3 месяца с момента siniestro; проценты = legal del dinero + 50%, после 2 лет не меньше 20% годовых. Источник: [BOE](https://www.boe.es/buscar/act.php?id=BOE-A-1980-22501)
- Art. 26: «El seguro no puede ser objeto de enriquecimiento injusto»; ущерб считается по стоимости интереса непосредственно перед siniestro (база для вычета износа). Art. 30: regla proporcional при infraseguro. Источник: [BOE](https://www.boe.es/buscar/act.php?id=BOE-A-1980-22501)
- Art. 38: при несогласии каждая сторона назначает perito, при расхождении третий; оспорить заключение: страховщик 30 дней, страхователь 180 дней; без оспаривания страховщик платит за 5 дней. Источник: [BOE](https://www.boe.es/buscar/act.php?id=BOE-A-1980-22501)
- Art. 43: после выплаты страховщик может взыскать с виновника (subrogación). Источник: [BOE](https://www.boe.es/buscar/act.php?id=BOE-A-1980-22501)
- Mapfre: уведомить «lo antes posible y como máximo dentro de los siete días»; можно по телефону, письменное подтверждение по требованию; в течение 5 дней с первичного уведомления письменно передать перечень имущества, спасённого и оценку ущерба; при robo/vandalismo нужна denuncia в полиции. Источник: [Mapfre guía](https://www.mapfre.es/media/guia-practica-multirriesgo-empresarial.pdf)
- AXA, nota informativa «Avería de Maquinaria» (2020): покрываются daños «por una causa accidental, súbita e imprevista»; исключения среди прочего: «Uso o desgaste normal, defecto propio o conservación defectuosa»; «Desgaste o deterioro paulatino ... erosión, corrosión, oxidación, cavitación, herrumbre o incrustaciones»; «Falta de protección adecuada contra influencias previsibles y persistentes de carácter mecánico, térmico, químico o eléctrico»; «Los daños de los que sea responsable legal o contractualmente el fabricante o proveedor»; «Hurtos y desapariciones». Источник: [AXA, nota informativa avería de maquinaria (PDF)](https://www.axa.es/documents/1119421/164813421/nota_informativa-averia_de_maquinaria-cast.pdf)
- Неожиданность: в той же ноте AXA среди исключений стоит «Todo tipo de avería mecánica y/o eléctrica, independientemente de cualquiera que sea su origen», то есть этот продукт по сути покрывает внешние повреждения (падение, пожар, вода, вандализм), а не внутреннюю поломку. Источник: [AXA nota](https://www.axa.es/documents/1119421/164813421/nota_informativa-averia_de_maquinaria-cast.pdf)
- В Mapfre, наоборот, avería de maquinaria прямо покрывает внутренние повреждения от «cualquier otra causa accidental inherente al propio funcionamiento de la máquina y no expresamente excluida». Источник: [Mapfre guía](https://www.mapfre.es/media/guia-practica-multirriesgo-empresarial.pdf)

### Inferences
- Оценка: сценарий А в боте: (1) зафиксировать дату обнаружения и напомнить о 7 днях; (2) собрать фото, видео, номер серии, код ошибки, есть ли скачок напряжения или вода; (3) спросить страховщика и наличие опции avería de maquinaria / daños eléctricos; (4) выдать informe técnico с причиной (внезапная или износ), presupuesto de reparación и, если ремонт дороже остаточной стоимости, presupuesto de reposición; (5) не трогать машину до осмотра perito или согласовать с ним.
- Оценка: поставщик полезен в двух местах: быстрый отчёт, где причина описана формулировками полиса (súbita e imprevista, sobretensión, entrada de agua), и официальная смета замены по valor de nuevo, от которой perito считает valor real.
- Оценка: юридически аккуратно: бот не должен обещать, что случай покроют, и не должен подгонять причину под полис; ложная причина = риск мошенничества (art. 26, исключения за dolo).

### Gaps
- Не нашёл открытого чек-листа страховщика «какие документы от техника нужны» для avería de maquinaria; перечень выше составлен из обязанностей по Mapfre и общей практики (оценка).
- Не нашёл публичных порогов, когда страховщик выбирает замену вместо ремонта (pérdida total). В Ley 50/1980 конкретного порога нет.

## 3. Рынок ремонта: кто чинит, цены, сроки, типовые поломки, коды ошибок

### Takeaway
Опубликованных цен на ремонт именно промышленных и вендинговых машин в Испании я не нашёл; доступны только бытовые ориентиры (около 40–50 €/час плюс выезд 20–30 €). Сервисные мануалы Speed Queen и Primus (оба бренда Alliance Laundry Systems) открыто лежат на docs.alliancelaundry.com и parts.alliancelaundry.com.

### Cited Findings
- Бытовой ремонт стиральной машины в Испании: в среднем около 50 €/час, другие источники 40–50 €/час; выезд отдельно, около 20–30 € (по сводке поиска); замена подшипников (cojinetes) бытовой машины около 180 € в таблице цен. Источник: [Habitissimo, reparación lavadora](https://www.habitissimo.es/presupuestos/reparacion-lavadora); [Cronoshare](https://www.cronoshare.com/servicios/reparacion-lavadoras/madrid/collado-villalba)
- OCU: правило «если ремонт дороже 50% новой аналогичной машины, вероятно не стоит чинить» (бытовая техника). Источник: [OCU, arreglarla o sustituirla](https://ocu.org/electrodomesticos/lavadora/consejos/lavadora-arreglarla-sustituirla)
- Electrolux Professional рекомендует регулярно проверять ремни, подшипники и другие компоненты и сразу чинить поломки; блокировка двери после цикла 2–5 минут это нормальная работа, не поломка (по сводке поиска). Источник: [Electrolux Professional, FAQ myPRO](https://www.electroluxprofessional.com/es/equipamiento-lavanderia-comercial/lavadoras-secadoras-y-rodillos-de-vapor-para-pequenas-empresas/faq-mypro-washer/); [Electrolux, rentabilidad autoservicio](https://www.electroluxprofessional.com/es/aumentar-rentabilidad-sostenibilidad-lavanderia-autoservicio/)
- Подшипники часто ломаются из-за систематического дисбаланса из-за изношенных амортизаторов (по сводке поиска, бытовой источник). Источник: [Washerhouse guide](https://guide.washerhouse.com/es/pochemu-lomayutsya-podshipniki-v-sm/)
- LG: монетоприёмник не входит в машину, совместимы Greenwald, ESD, Münzprüfer (по сводке поиска). Источник: [LG Laundromat](https://www.lg.com/mx/business/lavanderia-comercial/application/laundromat/)
- Независимые сервисы: Lavatur Autoservicio (Getafe) заявляет более 50 собственных техников по Испании и управление прачечными для третьих лиц (по сводке поиска). Источник: [proveedores.com, Lavatur](https://proveedores.com/proveedores/lavatur-autoservicio-lavanderia/)
- Girbau предлагает услугу mantenimiento preventivo, тарифов на сайте нет (по сводке поиска). Источник: [Girbau, preventive maintenance](https://www.girbau.com/en-gb/?p=84)
- Единственная найденная цифра контракта: обслуживание (preventivo, correctivo, técnico-legal) машин больничной прачечной Hospital Dr. R. Lafora, Мадрид, 2022: 4.718,64 € без налогов / 5.709,55 € с налогами; корректирующий сервис 24/7. Не автосервис, только порядок. Источник: [Contratos públicos Comunidad de Madrid, pliego 2022](https://contratos-publicos.comunidad.madrid/sites/default/files/PCON/2022-05/ppt_lavanderia_2022_firmado_egb_3.pdf)
- Мануалы Speed Queen коммерческие: Alliance хостит PDF, напр. [205723en](https://docs.alliancelaundry.com/tech_pdf/Production/205723en.pdf), [205721en](https://docs.alliancelaundry.com/tech_pdf/Production/205721en.pdf), [205711en](https://docs.alliancelaundry.com/tech_pdf/Production/205711en.pdf); пользовательское руководство AWNA62 с разделом «Display Error Codes»: [Speed Queen AU](https://au.speedqueen.com/wp-content/uploads/sites/2/2019/01/AWNA62-BLACK-USER-GUIDE-AWNA62SN305AW01.pdf). Troubleshooting-мануалы Alliance с разделами Error Codes: [lavxel 203562](https://www.lavxel.com/wp-content/uploads/2019/09/203562-Troubleshooting.pdf), [lavxel 806221en](https://www.lavxel.com/wp-content/uploads/2019/09/806221en-Troubleshooting.pdf), [Troubleshooting Speed Queen 2018](https://www.lavxel.com/wp-content/uploads/2019/12/Troubleshooting-Laveuse-Speed-Queen-2018.pdf).
- Примеры кодов Speed Queen (бытовая серия, по сводке поиска): «Er, do», «Er, dU», «Er, nF»; в troubleshooting Alliance: «Er FL» (fill), «Er OF» (overflow), «Er PS» (pressure sensor). Источники: [FF7009BN quick reference](https://static.pcrichard.com/docs/FF7009BN_Quick-Reference-Guide_01.pdf); [manualmachine, Alliance troubleshooting](https://manualmachine.com/alliance/awne82sp113fw01/23798699-troubleshooting-manual)
- Primus (washer-extractors) у Alliance: руководство PHM1263R с разделом Error Codes, мануал инвертора с «Inverter Drive Error Codes» (по сводке поиска). Источники: [manualmachine PHM1263R](https://manualmachine.com/alliancelaundrysystems/phm1263r/397240-user-manual); [parts.alliancelaundry.com ALPM-802740](https://parts.alliancelaundry.com/files/docs/alliance/ALPM-802740.pdf)
- Жалобы потребителей в OCU на SAT: долгое ожидание техника после обращения по телефону и WhatsApp; оплата визита вне гарантии, если техник подтвердил поломку (бытовая техника). Источник: [OCU reclamaciones](https://www.ocu.org/reclamar/lista-reclamaciones-publicas/reparacion-lavadora/97b58a6cc5d4296749)

### Inferences
- Оценка: поскольку открытых цен на промышленный ремонт нет, бот может отличаться прозрачностью: фиксированная цена диагностики и выезда, сразу заявленная.
- Оценка: база кодов ошибок для бота реально собирается из открытых мануалов Alliance (Speed Queen, Primus, UniMac, Huebsch, IPSO); по Electrolux, Girbau, Miele надо искать отдельно.

### Gaps
- Не нашёл опубликованных цен выезда и часа официальных SAT Primus, Speed Queen, Girbau, Electrolux, Miele в Испании; не нашёл цен на запчасти промышленных машин (rodamientos, variador, placa, resistencias, válvula de desagüe, cierre de puerta, monedero).
- Не нашёл данных о сроках ожидания мастера в сегменте автосервисов (утверждение клиента о «нескольких днях» не подтверждено открытыми источниками).
- Не нашёл статистики, какие поломки чаще всего у машин 5–10 лет в автосервисе; перечень в задаче остаётся экспертным.
- Официальный тарифный лист SAT Siemens 2026 (бытовой) найден, но PDF это картинка, цифры не извлёк: [BSH TarifasSAT Siemens 2026](https://media3.bsh-group.com/Documents/29610317_28663998_1_TarifasSAT_Siemens2026_oct.pdf).

## 4. Поддержка конкурентов через WhatsApp, боты, контракты обслуживания

### Takeaway
Ни у одного производителя или дилера оборудования для прачечных в Испании я не нашёл публичной поддержки через WhatsApp-бота и ни одной опубликованной цены contrato de mantenimiento. В бытовой технике WhatsApp-канал есть (Bosch).

### Cited Findings
- Bosch (бытовая техника) заявляет поддержку по телефону, чату, WhatsApp, email и в соцсетях. Источник: [Bosch servicio oficial](https://www.bosch-home.es/servicio-oficial/cuida-tus-electrodomesticos)
- Girbau и Electrolux Professional говорят о mantenimiento preventivo и важности обслуживания, но тарифов не публикуют (по сводке поиска). Источники: [Girbau](https://www.girbau.com/en-gb/?p=84); [Electrolux Professional autoservicio](https://www.electroluxprofessional.com/es/lavanderias-autoservicio/)

### Inferences
- Оценка: WhatsApp-канал по поломкам для B2B-прачечных выглядит как незанятая ниша, но это вывод из отсутствия результатов, а не доказательство.

### Gaps
- Не проверял сайты дилеров (Domus, Fagor Industrial, Alliance Iberia, Lavatur и др.) вручную на наличие кнопки WhatsApp.
- Цен на contrato de mantenimiento для автосервиса не нашёл.

## 5. Техника бота: WhatsApp Business Platform, цены, правила для ИИ, поставщики, верификация

### Takeaway
С 01.10.2026 Meta берёт плату и за сервисные сообщения (после 1.000 бесплатных в месяц на номер), и за utility-шаблоны внутри 24-часового окна. Для Испании по сторонним сайтам marketing около 0,0585 €, utility около 0,0166 € за доставленное сообщение (официальную строку Испании я не увидел). Чат-боты поддержки и продаж разрешены, запрещены только ИИ-ассистенты общего назначения (с 15.01.2026).

### Cited Findings
- Meta: с 01.07.2025 оплата за каждое доставленное сообщение по категории и стране получателя; входящие от клиента бесплатны. Источник: [Meta, Pricing on the WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- Meta: окно обслуживания 24 часа с последнего сообщения клиента; внутри можно слать любые сообщения, вне окна только шаблоны. Источник: [Meta pricing](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- Meta: service-сообщения были бесплатны с 01.11.2024 до 01.10.2026; с 01.10.2026 платные после первых 1.000 в месяц на номер (не переносятся). Utility внутри окна были бесплатны с 01.07.2025, с 01.10.2026 платные. Источник: [Meta pricing](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- Расхождение: ChatMaxima (сторонний сайт) пишет, что utility внутри 24-часового окна бесплатны, это противоречит официальной странице Meta после 01.10.2026. Источник: [ChatMaxima Spain](https://chatmaxima.com/whatsapp-api-pricing/spain/)
- Meta: если клиент пришёл из рекламы Click to WhatsApp и бизнес ответил в окне, ответ бесплатный и открывает free entry point до 7 дней (любые категории). Источник: [Meta pricing](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- Meta: категории: Marketing, Utility, Authentication (шаблоны), Service и Meta Business Agent (не шаблоны); скидки по объёму только utility и authentication; Испания отдельный рынок, marketing-тариф Испании повышен с 01.07.2026; Meta Business Agent 2 $ за 1 млн токенов (примерно 4–5 центов за сообщение). Источник: [Meta pricing](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- Испания в евро (сторонние сайты): marketing 0,0585 €, utility 0,0166 €, authentication 0,0166 €, service 0,0166 € (после 1.000 бесплатных), без IVA 21%; скидки utility по объёму до -25% (0,0125 €). Источник: [ChatMaxima, WhatsApp API pricing Spain](https://chatmaxima.com/whatsapp-api-pricing/spain/). Другой сайт даёт marketing 0,0509 € (по сводке поиска): [Whautomate](https://whautomate.com/whatsapp-business-api-pricing-spain). В долларах на июль 2026: marketing ~0,0742 $, utility ~0,0210 $: [GoHighLevel changelog](https://ideas.gohighlevel.com/changelog/updated-whatsapp-per-message-pricing-effective-july-2026). Цифры расходятся, официальный CSV Meta я не открыл.
- Правило Meta об ИИ: с 15.10.2025 для новых и с 15.01.2026 для всех запрещено распространять через Business Solution ИИ-ассистентов общего назначения, где ИИ это основной продукт (ChatGPT, Perplexity, Luzia и т.п.); боты поддержки, продаж, заказов, записи, уведомлений разрешены. Источники: [TechCrunch 18.10.2025](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform); [respond.io](https://respond.io/blog/whatsapp-general-purpose-chatbots-ban). Официальный текст Business Solution Terms не читал. Для ИИ-провайдеров у Meta есть отдельная политика цен с 16.02.2026 (обновлена 12.05.2026): [Meta, AI providers](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers)
- WhatsApp Flows: формы внутри чата, у Meta есть шаблон «Book an appointment» (экраны деталей, данных клиента, итог, условия), категория APPOINTMENT_BOOKING; поддерживается у 360dialog, Infobip, 8x8. Источники: [Meta Flows guides](https://developers.facebook.com/documentation/business-messaging/whatsapp/flows/guides); [Meta blog, appointments with Flows, 27.02.2024](https://developers.facebook.com/blog/post/2024/02/27/appointments-with-whatsapp-flows/); [360dialog Flows](https://docs.360dialog.com/docs/messaging/flows)
- Верификация бизнеса: для начала переписки не нужна, нужна для высоких лимитов, дополнительных номеров и показа подтверждённого имени (Infobip); стартовый лимит 250 бизнес-инициированных диалогов в сутки упоминается у Vonage; после верификации Meta всё равно оценивает качество перед повышением лимита (SleekFlow). Источники: [Infobip business verification](https://infobip.com/docs/whatsapp/get-started/business-verification); [Vonage FAQ](https://api.support.vonage.com/hc/en-us/articles/28026107711516-Why-is-my-WhatsApp-Messaging-Limit-still-at-250-and-Display-Name-not-visible-after-Business-Verification); [SleekFlow help](https://help.sleekflow.io/whatsapp/managing-a-whatsapp-business-api-account)
- Display name: проверяется при достижении более высокого лимита, менять можно 10 раз за 30 дней. Источник: [Meta display names](https://developers.facebook.com/documentation/business-messaging/whatsapp/display-names)
- Поставщики (цены из сторонних обзоров, расходятся): 360dialog: в доках партнёров канал 25 € (30 $) в месяц; агрегаторы пишут 59/119/299 $ или новый Marketplace 99 €/мес и верхний тариф 500 €/мес; 360Pilot от 50 €/мес. Источники: [360dialog docs pricing](https://docs.360dialog.com/partner/get-started/pricing); [PricingSaaS 360dialog 2026Q2](https://pricingsaas.com/companies/360dialog/diffs/2026Q2)
- Wati: Growth 59 $/мес, Pro 119 $/мес при годовой оплате (69 и 149 $ помесячно) по обзору 2026; сообщения из предоплаченного кошелька с наценкой. Источники: [eesel.ai, Wati pricing 2026](https://www.eesel.ai/blog/wati-pricing); [Wati support](https://support.wati.io/l/en/article/atywjbbe2t-what-is-the-pricing-for-wati)
- Twilio: около 0,005 $ за каждое сообщение (входящее и исходящее) сверху тарифа Meta, без абонплаты (по сводке поиска, сторонний источник). Respond.io: Starter 79 $/мес при годовой оплате (99 $ помесячно), Growth 159 $, Advanced 279 $; без наценки на сообщения (по сводке поиска). Источник: [eesel.ai](https://www.eesel.ai/blog/wati-pricing)

### Inferences
- Оценка: для бота поломок почти весь трафик это сервисные сообщения внутри окна; при нескольких сотнях обращений в месяц он укладывается в 1.000 бесплатных сервисных сообщений на номер, а платными остаются только исходящие шаблоны (напоминание, статус ремонта как utility, предложение замены как marketing).
- Оценка: реклама Click to WhatsApp даёт 7 дней бесплатной переписки, включая marketing, это самое дешёвое окно для предложения замены.
- Оценка: бот должен быть «бизнес-ботом поддержки» (диагностика, запись, смета, страховой отчёт), а не открытым ИИ-собеседником; тогда правило Meta с 15.01.2026 его не задевает.

### Gaps
- Не открыл официальный CSV/PDF rate card Meta, точная строка Испании (EUR) на 01.10.2026 не подтверждена первоисточником.
- Тарифы Callbell, Trengo, B2Chat не искал из-за лимита запросов.
- Точный текст требований business verification Meta (документы: CIF, выписка, домен) не прочитал на сайте Meta.

## 6. Точки входа в бота

### Takeaway
Из официальных фактов есть только механика Click to WhatsApp (бесплатное окно до 7 дней). По wa.me, QR и наклейкам первоисточники не читал.

### Cited Findings
- Click to WhatsApp ads: бесплатный ответ и окно free entry point до 7 дней. Источник: [Meta pricing](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- По OCU прачечные самообслуживания работают на монетах, картах, мобильном или собственных приложениях (по сводке поиска), то есть клиент прачечной уже привык к телефону у машины. Источник: [OCU lavanderías autoservicio](https://www.ocu.org/electrodomesticos/lavadora/noticias/lavanderias-autoservicio)

### Inferences
- Оценка: наклейка с QR на wa.me на корпусе машины LamaLux и у соседних машин других марок в прачечных, где LamaLux уже стоит, плюс кнопка на сайте и Click to WhatsApp для холодных владельцев.

### Gaps
- Не проверял официальную документацию wa.me / QR-кодов Meta и данные о конверсии наклеек на оборудовании.

## 7. Требования закона: RGPD, согласие на рекламу, хранение, человек вместо бота

### Takeaway
Реклама в WhatsApp требует предварительного явного согласия (art. 21 LSSI), с простым отказом в каждом сообщении; AEPD за нарушения штрафует. Ley 10/2025 о службах поддержки (право на человека) распространяется на крупные компании и базовые услуги, Flander S.L. под неё, вероятно, не попадает, но формат «бот + человек по запросу» совпадает с её логикой.

### Cited Findings
- Для коммерческих сообщений в WhatsApp нужно предварительное согласие пользователя; запрещено слать рекламу без явного согласия или запроса; отказ должен быть простым и бесплатным при сборе согласия и в каждом сообщении (art. 21 LSSI) (по сводке поиска). Источники: [Legal Today](https://www.legaltoday.com/practica-juridica/derecho-social-laboral/prevencion-riesgos-laborales/el-uso-del-whatsapp-en-el-ambito-empresarial-2022-03-02/); [Atico34](https://protecciondatos-lopd.com/empresas/?p=23901)
- AEPD наказала энергетическую консалтинговую фирму за продолжение рекламы в WhatsApp после просьбы прекратить; нарушение art. 21.1 LSSI квалифицируется как leve (art. 38.4.d) (по сводке поиска, сумма в заголовке статьи 5.000 €). Источник: [Economist & Jurist](https://www.economistjurist.es/actualidad-juridica/jurisprudencia/sancionada-con-5-000-euros-una-consultora-energetica-por-el-envio-constante-y-no-autorizado-de-publicidad-a-una-persona)
- INCIBE: руководство по использованию WhatsApp в компании в соответствии с RGPD и LOPDGDD (не прочитано). Источник: [INCIBE](https://www.incibe.es/empresas/blog/utiliza-whatsapp-tu-empresa-cumpliendo-el-rgpd-y-lopdgdd)
- Ley 10/2025, de 26 de diciembre (BOE 27.12.2025): применяется к компаниям базовых услуг (вода, газ, электричество, транспорт, почта, связь, финансы) и к «grandes empresas»; запрещено обслуживать звонки исключительно автоответчиками или ИИ, клиент вправе требовать оператора-человека; 95% звонков за 3 минуты; жалобы за 15 рабочих дней; адаптация за 12 месяцев (около 27.12.2026). Источники: [La Moncloa](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/derechos-sociales-consumo-agenda-2030/Paginas/2025/ley-servicios-atencion-al-cliente.aspx); [BOE-A-2025-26698](https://www.boe.es/eli/es/l/2025/12/26/10)

### Inferences
- Оценка: в первом сообщении бота нужен короткий текст о данных (responsable Flander S.L., цель: обработка заявки о поломке, ссылка на политику) и отдельный неотмеченный вопрос «хотите получать предложения о новых машинах и рассрочке?». Сервисные ответы по заявке согласия на рекламу не требуют, предложение замены требует.
- Оценка: клиенты бота это владельцы бизнесов (часто autónomos, то есть физлица), поэтому RGPD и LSSI применяются полностью.

### Gaps
- Не прочитал первоисточник с правилами хранения переписки (сроки хранения для заявок и гарантии); не проверял, распространяется ли Ley 10/2025 на B2B-отношения.
- Текст art. 21 LSSI на boe.es не открывал, опираюсь на юридические блоги.

## 8. Примеры: сервисный бот, который ведёт к продаже нового оборудования

### Takeaway
Прямого кейса «бот ремонта оборудования → продажа новой машины» с проверяемыми цифрами я не нашёл. Есть близкие кейсы от вендоров с самоотчётными цифрами.

### Cited Findings
- AutoMate (Гонконг, автосервис): бот в WhatsApp собирает данные и делит запросы на страховку, ремонт, обслуживание; вендор заявляет конверсию в 5 раз выше, чем email и приложения. Источник: [SleekFlow, AutoMate](https://sleekflow.io/customer-stories/automate-use-case)
- Tecbox (Буэнос-Айрес, ремонт и продажа телефонов): бот отвечает на цены ремонта и наличие, распределяет продажи, ремонт и трекинг; заявлен рост конверсии запрос→продажа без цифры. Источник: [Duotach case](https://duotach.com/en/case-studies/cellphone-repair-bot)
- Дистрибьютор строительной техники: после перехода с email на WhatsApp-рассылки конверсия в заказ выросла с 3–5% до 7–9%, выручка в среднем +37% (кейс вендора). Источник: [ChatApp case](https://chatapp.online/en/case-construction-distributor)
- Nissan Saudi Arabia: рост лидов и снижение нагрузки на колл-центр без цифр. Источник: [Meta success stories, Nissan](https://developers.facebook.com/success-stories/nissan/)

### Inferences
- Оценка: цифры всех кейсов самоотчётные, без контрольной группы; для презентации их можно упоминать только как ориентир «так пишут вендоры».

### Gaps
- Испанских кейсов сервисного бота с продажей оборудования не нашёл.
- Кейсов Caterpillar/John Deere/Kärcher или производителей прачечного оборудования с WhatsApp-поддержкой и цифрами не нашёл.
