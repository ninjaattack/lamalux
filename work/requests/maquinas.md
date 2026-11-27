# Запросы раздела «maquinas» к ядру (14.11.2026)

## 1. Квиз пишет «Según tu cálculo de rentabilidad» на страницах моделей (важно)
`app.js`, `renderRec()`: если у кнопки есть `data-equip`, в `#qFor` всегда пишется
«Según tu cálculo de rentabilidad. …». Страницы моделей по ТЗ передают `equip=[[1, "LX35-W"]]`,
и клиент видит неправду про калькулятор.
Предложение: в `quiz_btn(...)` добавить параметр `note=""` → `data-for="…"`, а в `renderRec()`
брать `el.dataset.for`, если он есть. Для моделей я передам `note="Te interesa el LX35-W."`.
Минимум: если `equip.length === 1`, писать «Te interesa el <модель>.» вместо текста про расчёт.

## 2. Логотип SimpleClean на фото `assets/machines/wd_side.png`
На ручке люка лавадоры (примерно x 195–233, y 1755–1773 px) осталась плашка SIMPLECLEAN.
Ядро показывает это фото как `CAT["wd"]["side"]` (`/assets/img/m/wd_side@2x.webp`) на главной и в других разделах.
Плюс бледно-красный ореол от старого овала вокруг плашки LamaLux на `dd_front`, `dd_side`, `wd_front`, `wd_side`.
Чистые копии уже есть: `site/assets/img/maquinas/{fam}-{front|side}{-xs,,@2x}.webp`
(скрипт `tools/maquinas_media.py`, функции `fix_handle()` и `clean_halo()`).
Варианты: перевести `cats_data()` на эти файлы или перенести две функции в `tools/brand_photos.py` и пересобрать `assets/machines`.

## 3. Высота шапки как токен
Липкая навигация модели стоит на `top:76px` (высота `.hdr .wrap`). Если шапка поменяет высоту,
удобно иметь `--hdr-h` в `:root`, я перейду на него.

## 4. Ссылки на страницы решений
«Para quién» и «Dónde la proponemos» ссылаются на `/soluciones/<slug>/` из `SOLUTIONS`.
Если раздел «sectores» переедет на `/sectores/`, нужен общий помощник (например `sol_url(s)`) или предупреждение.

## 5. llms.txt
Раздел отдаёт через `llms()` блок «## Modelos LamaLux»: 21 строка, модель, ключевые цифры, медидас и вес.
Проверить после полной сборки.

## Наблюдение (не моё)
При `--only maquinas` ядро печатает SyntaxError в `src/sections/sectores.py` (строка 137, f-string).
Похоже на незавершённую правку сессии «sectores»; на сборку машин не влияет.

## 6. Три новые посадочные (14.11, по semantica.md, раздел 4)
`/maquinas/lavadoras-con-monedero/`, `/maquinas/secadoras-industriales-a-gas/`, `/maquinas/por-capacidad/`.
Попадают в sitemap через `write_page`, в llms.txt через `llms()` (блок «Máquinas por necesidad»).
Просьба: добавить первые две в колонку «Máquinas» подвала (`_foot.html`), это частые коммерческие запросы.
Отдельные страницы «20 kg», «15 kg» не делал (риск doorway): одна страница с якорями `#lavadora-20-kg`, `#secadora-15-kg` и т.д.
Вопрос владельцу (не выдумывал): какой газ у секадор (natural, butano, propano). На странице: «Dinos qué gas tienes… te confirmamos la versión».
