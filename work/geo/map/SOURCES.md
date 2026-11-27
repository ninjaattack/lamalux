# Карта Испании для /zonas/: источники

Собрано 14.11.2026. Пересборка: `python3 -I work/geo/map/build_map.py`, потом `python3 -I src/build_site.py --only zonas`.

| Файл | Что | Источник | Лицензия |
|---|---|---|---|
| `src/geoBoundaries-ESP-ADM1_simplified.geojson` | Контуры 19 автономий (ADM1), упрощённые | geoBoundaries gbOpen ESP ADM1, build 12.12.2023, данные IGN/CNIG (centrodedescargas.cnig.es), 2017. API: https://www.geoboundaries.org/api/current/gbOpen/ESP/ADM1/ , файл: https://github.com/wmgeolab/geoBoundaries/raw/9469f09/releaseData/gbOpen/ESP/ADM1/geoBoundaries-ESP-ADM1_simplified.geojson | CC BY 4.0 (нужна подпись: «IGN/CNIG vía geoBoundaries») |
| `src/geoBoundaries-ESP-ADM1_meta.json` | Метаданные выпуска (лицензия, источник, дата) | тот же API | |
| `src/ne_50m_neighbors.geojson` | Соседние страны для фона: Португалия, Франция, Андорра, Марокко, Алжир и др. | Natural Earth 50m admin 0 countries v5.1.2: https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_50m_admin_0_countries.geojson (отфильтровано) | Public domain |
| `../city_facts.json` | Координаты 155 городов | Wikidata (P625), см. `work/geo/q_basics.rq` | CC0 |

Подпись на страницах: «Mapa: IGN/CNIG vía geoBoundaries (CC BY 4.0) y Natural Earth» со ссылками, в строке «Fuentes» под данными
(хаб, регионы, города). В самом SVG-спрайте тоже есть комментарий с источником.

## Что делает build_map.py

- Проекция: коническая Ламберта, стандартные параллели 37° и 43°, центр 40° N, 3,5° W (как на картах IGN).
- Упрощение Дугласа-Пекера с допуском 0,42 единицы viewBox (около 0,5 км), острова меньше 1,2 ед.² выброшены
  (кроме Сеуты и Мелильи).
- Соседи обрезаны по рамке карты (Сазерленд-Ходжман).
- Канары во врезке слева снизу, масштаб × 0,6 от материка. Расстояния до Канар на страницах берутся из данных
  (`d_sede`, по координатам), а не с карты.
- Выход: `site/assets/img/zonas/espana.svg` (спрайт, около 61 КБ, 19 КБ в gzip, кэшируется браузером; страницы
  ссылаются на контуры через `<use href="...espana.svg?v=<md5>#r-<slug>">`) и `espana_map.json` (viewBox, bbox
  автономий, координаты городов и sede в той же проекции).

## Исправления данных

`work/geo/overrides.json`: San Bartolomé de Tirajana, высота 1900 m в Wikidata (Q693258, P2044) импортирована из
Википедии без первичного источника и не описывает центр муниципалитета. На сайте высота для этого города не показана.
Для Канар вывод «высоко, зимы холодные, нужно больше сушилок» не делается вообще: муниципалитеты идут от берега до вершин.
