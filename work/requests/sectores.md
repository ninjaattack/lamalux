# Запросы раздела «sectores» к ядру

Раздел: `src/sections/sectores.py`, данные `work/content/sectores/`. Пункт меню «Sectores» уже есть, спасибо.

**14.11, статус:** пункты 1 до 4 и 6 сделаны в ядре. Раздел перешёл на новое: в `biz` уходит ниша (`QUIZ_BIZ` в `nichos.py`; первое слово
не совпадает с кнопками квиза), у кнопок с набором `note` и `skip_local=True`, переадресации через `write_page(canon=)`.
Пункт 5 (301 при деплое) у главной сессии. Пункты 7 до 10 ниже актуальны, если ещё не сделаны.

## 1. Квиз: принимать любую нишу (важно для Google Ads)
Сейчас `openQuiz` ищет кнопку, чей текст начинается с первого слова `data-quiz`. Для 15 из 21 ниши такой кнопки нет,
поэтому страницы шлют `data-quiz="Otro negocio"`, и в заявке стоит «Negocio: Otro negocio» (ниша есть только в `data-msg`).
Просьба: если кнопка не нашлась, брать `qa.negocio = biz` как есть и сразу открывать шаг 2.
После этого я поставлю в `biz` имя ниши («Peluquería o barbería», «Gimnasio»…).

## 2. Квиз: текст над рекомендацией
При `data-equip` квиз пишет «Según tu cálculo de rentabilidad.». На страницах секторов это расчёт кг в день, не рентабельность.
Просьба: нейтральное «Según tu cálculo.» или читать подпись из `data-for` (я передам «Según tu cálculo de kilos al día.»).

## 3. Квиз: шаг «¿Cuántos metros tiene el local?»
Для отеля, автомойки или клиники вопрос про метры лавандерии звучит странно. Вариант: атрибут `data-skip="local"`,
чтобы пропустить шаг, когда оборудование уже посчитано (`data-equip`).

## 4. write_page: canonical для переадресаций
Старые `/soluciones/<slug>/` стали страницами-переадресациями (`index=False`, meta refresh). `write_page` ставит canonical
на сам адрес, поэтому после записи я заменяю его в файле на новую страницу. Просьба: параметр `canon=` в `write_page`.
Таблица переадресаций: `SOLUCIONES_MAP` в `sectores.py`.

## 5. При деплое: 301 вместо meta refresh
```
/soluciones/                                     -> /sectores/
/soluciones/lavanderia-autoservicio/             -> /sectores/lavanderia-autoservicio/
/soluciones/hostels-y-apartamentos-turisticos/   -> /sectores/hostels-y-albergues/
/soluciones/residencias-de-estudiantes/          -> /sectores/residencias-de-estudiantes/
/soluciones/hoteles-y-restaurantes/              -> /sectores/hoteles/
/soluciones/tintorerias/                         -> /sectores/tintorerias/
```

## 6. Ядро ещё ссылается на /soluciones/
- `build_site.py:298` `FOOT_SOL` (подвал по умолчанию; мой `FOOTER` его заменяет, но если раздел упадёт, ссылки уйдут на переадресации).
- `build_site.py:605` llms.txt, «## Por tipo de negocio» из `SOLUTIONS`. Мой `llms()` уже добавляет «## Por sector» со всеми 21 нишей:
  блок из `SOLUTIONS` можно убрать, иначе в llms.txt два раздела про одно и то же, и первый ведёт на переадресации.
- `PACKS` на главной: ссылки на ниши можно вести на `/sectores/<slug>/` (hoteles, hostels-y-albergues, lavanderia-autoservicio).

## 7. Главная: вход в раздел
Ссылка «Ver todos los sectores» → `/sectores/` рядом с выбором бизнеса в hero или в блоке паков. Хаб `/sectores/` с поиском по нише.

## 8. Аналитика (когда подключите GA4/GTM)
События раздела: `quiz_sector_hero`, `quiz_sector_calc`, `quiz_sector_plan`, `quiz_sector_final`, `sector_calc_jump`, `hub_sector`,
`wa_sector_final`, `quiz_hub_final`, `quiz_hub_empty`, `sector_rent`. Конверсия Google Ads = `generate_lead` (уже есть в квизе).

## 9. Отзывы на мобиле
`.grev-row` (styles.css:709) на ширине до 900px листается со snap, но без `scroll-padding-inline`, поэтому первая карточка
прилипает к левому краю экрана. Нужно `scroll-padding-inline:var(--gut)`. В своём разделе я поставил это локально (`.sx-trust .grev-row`).

## 10. sitemap.xml
В текущем sitemap ещё 6 адресов `/soluciones/` (он пишется только при полной сборке). После следующей полной сборки их не будет:
переадресации собираются с `index=False`, а 22 страницы `/sectores/` попадут в sitemap.

## 11. Страницы «ниша × город» (14.11)
Есть `/sectores/{hoteles|apartamentos-turisticos|lavanderia-autoservicio}/{ciudad}/`, список в `work/content/sectores/ciudades.py`.
Для раздела «zonas» (по исследованию nicho_x_ciudad.md §6.4): на странице города ставить блок-ссылку «Para hoteles en Madrid» и т.п.
только на существующие страницы: hoteles: madrid, barcelona, palma, sevilla, valencia, malaga; apartamentos-turisticos: madrid, malaga, barcelona, sevilla, valencia;
lavanderia-autoservicio: valencia, madrid, barcelona. Регион «Canarias» (/zonas/canarias/) -> /sectores/hoteles/canarias/.
В индексе только Valencia (3 страницы), остальные noindex,follow до местных кейсов.
