# Разделы сайта (src/sections)

Сайт собирается одной командой, разделы подключаются сами:

```
python3 -I src/build_site.py                 # всё: главная, разделы, sitemap, robots, llms.txt
python3 -I src/build_site.py --only franquicia   # только свой раздел (быстро, другие не трогает)
```

Сервер для просмотра уже запущен: http://localhost:8812 (раздаёт папку `site/`). Если не отвечает:
`python3 -m http.server 8812 --directory site`.

## Контракт раздела

Файл `src/sections/<имя>.py`. Ядро исполняет его в копии своих глобальных имён: `write_page`, `esc`, `slug`,
`quiz_btn`, `wa_btn`, `line_wa`, `cta_box`, `crumbs_html`, `crumbs_ld`, `faq_html`, `faq_ld`, `model_card`,
`guide_card`, `plan_list`, `main_wrap`, `CATS`, `CAT`, `MODEL`, `PLANS`, `PACKS`, `GUIDES`, `REGIONS`, `GEO`,
`CONFIG`, `LEGAL`, `ORG`, `S` (specs.py) и т.д. Их можно вызывать, но **нельзя переприсваивать**.

Обязательно:
- `DIRS = ["франшиза-папка"]`: папки в `site/`, которые раздел пересоздаёт целиком (ядро удаляет их перед `build()`).
- `def build():` пишет страницы только через `write_page(path, title, desc, body, ld=[...], og=..., priority=..., data_extra=..., head_extra=...)`.
  `write_page` сам ставит шапку, подвал, SEO-мета, canonical, OG, JSON-LD и добавляет страницу в sitemap.
  Проверки внутри: нет незаменённых `{{...}}`, **нет длинного тире «—» в тексте**.

Необязательно:
- `FOOTER = [("Hoteles", "/sectores/hoteles/"), ...]`: заменяет колонку «Para tu negocio» в подвале всех страниц.
- `write_page(..., canon="/другой/адрес/", lastmod="2026-11-14")`: canonical на другую страницу и честная дата в sitemap.
- `quiz_btn(..., note="Según tu cálculo de kilos al día.", skip_local=True)`: подпись над набором и пропуск вопроса про метры.
- `def llms(): return ["## Раздел", "- [Título](https://lamalux.es/...): una línea", ""]`: строки в /llms.txt.

Свой CSS: `src/site/css/<имя>.css` → `/css/<имя>.css`, подключается **только на страницах, которые пишет раздел** (14.11, ради скорости:
общий CSS был 215 КБ). Свой JS: `src/site/js/<имя>.js` склеивается с ядром в `/js/app.js`. Поэтому:
- CSS: все селекторы с префиксом раздела (`.fr-…` для франшизы, `.sx-…` для секторов, `.zn-…` для зон, `.mq-…` для машин, `.gd-…` для гидов).
  Токены ядра (`--ultra`, `--ink`, `--glow`, `--steel-*`, `--wa`, `--radius-*`, `--display`) использовать, не переопределять.
- JS: всё внутри `(() => { ... })();` и с проверкой, что нужный элемент есть на странице. Без библиотек и без внешних скриптов.

Картинки и видео раздела: `site/assets/img/<имя>/`, `site/assets/video/<имя>/` (webp/mp4, с `-sm` версиями для мобилы).

## Общие блоки ядра (готовы, использовать)

- `quiz_btn(label, biz, msg, equip=[(n, "LX13-W")], ev="quiz_x")`: открывает квиз-заявку с контекстом. Главная конверсия сайта.
- `wa_btn(msg)`, `line_wa(msg, label)`: WhatsApp. **Не больше одной зелёной WhatsApp-кнопки на экран** (владелец: «столько вотсапов»).
- `reviews_html(limit=6, point=None)`: настоящие отзывы Google с лавандерий Flander.
- `points_map_html()`: схема сети: 17 лавандерий Flander в Валенсии, рейтинги, Google Maps по клику.
- `flander_img(name, sizes, cls, eager)`, `flander_gallery()`: настоящие фото точек Flander (`work/flander_photos/manifest.json`).
  В интерьерах машины другой марки (Electrolux): подпись только «Lavandería Flander, адрес», на страницах машин LamaLux не ставить.
- `net_badge(dark=False)`: плашка «4,5 ★, 515 reseñas en Google, 17 lavanderías».
- `NETWORK`, `POINTS`, `GREVIEWS`: данные сети (`work/content/points.json`).
- `stars_svg(4.5)`, `fmtn(1234)` → «1.234».

## Правила контента (жёсткие)

- Язык сайта испанский (Испания). Коротко. Без длинных тире. Без капса в лейблах.
- **Ни одной выдуманной цифры, отзыва, клиента, цены.** Цифры машин только из `specs.py`/`CATS`. Внешние цифры
  (рынок, демография, INE) только с источником, ссылкой на него на странице.
- Сеть Flander: 17 лавандерий в Валенсии, 4,5 ★, 515 отзывов (Google Maps, 14.11.2026). Это компания, которая стоит за LamaLux
  (Lavanderías Industriales Flander S.L.). Не писать, что в них стоят именно машины LamaLux: владелец ещё не подтвердил.
- Цен нет: всё через «Pedir precio» (квиз) или WhatsApp.
- Сгенерированные ИИ сцены с нашими машинами владелец забраковал. Машины показывать только настоящими фото
  (`site/assets/img/m/*.webp`, `assets/machines/*.png`, `tools/pack_images.py`).
