# Zonas: запросы к ядру (14.11.2026)

Раздел: `src/sections/zonas.py`, `src/site/css/zonas.css`, `src/site/js/zonas.js`, карта `work/geo/map/` (источники в `SOURCES.md`),
спрайт `site/assets/img/zonas/espana.svg`. Страницы: `/zonas/`, 19 регионов, 155 городов.

## Запросы к ядру (главная сессия)

1. **Мёртвые стили в `styles.css`.** `.city-media`, `.city-head`, `.chip-on` (строки ~588-595) больше нигде не используются:
   раздел перешёл на свои `.zn-*`. Можно удалить (минус ~1 КБ в общем CSS). Проверено grep по `src/` и `site/`.
2. **`plan_list()` без `loading="lazy"`.** Миниатюры машин (`m/*-xs.webp`) грузятся сразу, даже далеко внизу страницы.
   В зонах я добавляю `loading="lazy"` заменой строки. Предложение: параметр `plan_list(items, lazy=False)` или lazy по умолчанию.
3. **`points_map_html()`: «Abiertas todos los días desde las 8:00».** В `points.json` у точек есть только `opens: "08:00"`,
   про «todos los días» данных нет. Если не подтверждено владельцем, лучше «Abren a las 8:00». В зонах для Torrent пишу
   «Abre a las 8:00, según Google Maps».
4. **README проекта, строка «Зоны».** Добавить: карта из IGN/CNIG через geoBoundaries (CC BY 4.0) и Natural Earth, пересборка
   `python3 -I work/geo/map/build_map.py`, исправления данных в `work/geo/overrides.json`.
5. **`llms()`.** Раздел теперь отдаёт строки для `/llms.txt` (хаб и 19 регионов). Попадут при полной сборке.
6. **Индексация городов.** Раздел больше не читает `CONFIG["INDEX_CITIES"]`: в индексе хаб, 19 регионов и 20 городов из
   `work/geo/index_whitelist.json` (правило и источники там же, пересборка `work/geo/build_index_whitelist.py`). Остальные 135 городов:
   `noindex,follow`, вне sitemap. Флаг в ядре можно удалить, а строку README «риск doorway» обновить.
7. **Ссылки на «ниша × город».** Со страницы города блок «Para hoteles en {ciudad}» / «Para apartamentos turísticos en {ciudad}»
   появляется сам, когда есть `site/sectores/{hoteles|apartamentos-turisticos}/{slug}/index.html`. При полной сборке sectores
   собирается раньше zonas (алфавит), так что ссылки будут в той же сборке.

## Найдено в данных (исправлено в разделе, исходники не трогал)

- `city_facts.json`: в списках «ближайших» у Мурсии, Аликанте и др. сосед Elche записан как `Q10509` (Wikidata ID вместо имени).
  Раньше на страницах выводилось «Q10509 (21 km)». Теперь раздел ищет город и по ID.
- San Bartolomé de Tirajana: высота 1900 m в Wikidata без первичного источника. Скрыта (`work/geo/overrides.json`).
- Старый текст «junto a el Mediterráneo» на 61 странице исправлен на «junto al Mediterráneo».

## Вопросы владельцу

1. **Фото городов.** Сейчас визуал страниц из данных, карты и настоящих фото машин. Если нужны фото городов, нужен источник
   с лицензией (свои фото или купленные).
2. **Доставка по регионам и на острова.** На страницах только «te confirmamos plazo y coste de envío con el presupuesto».
   Если есть реальные сроки или условия по Канарам и Балеарам, их можно показать на страницах островов.
3. **Склад.** На карте линия идёт от sede (Av. Burjassot 114) и подписана «Sede LamaLux». Если машины отгружаются с другого
   склада и хотите показать его, пришлите адрес.
