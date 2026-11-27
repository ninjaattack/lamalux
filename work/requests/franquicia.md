# Franquicia: вопросы владельцу и запросы к ядру (14.11.2026)

Раздел: `src/sections/franquicia.py`, `src/site/css/franquicia.css`, `src/site/js/franquicia.js`.
Страницы: `/franquicia/`, `/franquicia/como-funciona/`, `/franquicia/rentabilidad/`. Источники: `work/content/franquicia/research.md`.

## Вопросы владельцу (без ответов на странице этих цифр нет)

1. **Условия франшизы.** Общая инвестиция (от/до), вступительный взнос (canon de entrada), роялти или ежемесячная плата, срок договора, срок от подписания до открытия, минимальная площадь помещения. Когда пришлёте, вписать в `FR_TERMS` в `franquicia.py`: блок «Condiciones de la franquicia» появится сам на хабе и на «Cómo funciona».
2. **Франшиза = «llave en mano» с главной?** На главной написано «Llave en mano… Máquinas LamaLux». Это одно и то же предложение, что «Invierte en tu propia franquicia» в Instagram? Франчайзи работает под вывеской Flander?
3. **Машины в франшизе — LamaLux?** Сейчас в симуляторе: «Máquinas de ejemplo para tus metros» (наборы LamaLux из PLANS), но прямо не пишем, что франшиза ставит LamaLux. Подтвердите, и напишем.
4. **Где можно открыть?** Только Валенсия и провинция или вся Испания? Сейчас в FAQ: «Cuéntanos la ciudad y el barrio y lo estudiamos contigo. Hoy la red Flander tiene 17 lavanderías en Valencia y Torrent.»
5. **Какие из 17 точек свои, а какие у франчайзи?** Если есть франчайзи, можно ли показать 1-2 истории (имя, район, год открытия, фото, цитата)? Это сильнейшее доказательство для рекламы. Только с их согласия.
6. **Телефон для заявок по франшизе.** Сейчас стоит телефон сайта +34 613 856 675. У сети на Google другой: +34 960 73 08 62. Какой давать франчайзи?
7. **Реальные цены в лавандериях Flander** (стирка, сушка) и часы работы (сейчас знаем только «abren a las 8:00»). Можно поставить их рядом с данными OCU.
8. **Фото и видео настоящих точек Flander.** 14.11 поставлены 13 фото владельца из Google Maps (мозаика на хабе, шаги «Local», «Maquinaria», «Soporte», полосы фото, финальные блоки). Сгенерированы остались только пустой local (видео в hero «Cómo funciona»), план на столе, ремонт и ключи: реальных аналогов нет. Нужны: владелец в своей точке, ремонт реальной точки, видео витрины.
9. **Год основания Flander** и сколько точек открыто по годам: это дало бы честный график роста сети.
10. Регламент Валенсии «Requisitos higiénico-sanitarios para la apertura de autoservicios de lavandería» (ссылка в research.md): хотите, чтобы мы его разобрали на странице «Cómo funciona»?

## Запросы к ядру (главная сессия)

1. **Квиз: вариант «Franquicia Flander».** Кнопки раздела зовут `quiz_btn(..., biz="Franquicia Flander")`, но в шаге 1 такого варианта нет, поэтому квиз начинается с «¿Qué vas a montar?» (текст франшизы всё равно уходит в `msg`). Предложение: добавить кнопку «Franquicia Flander» в `[data-q=negocio]` (тогда шаг 1 пропустится), а для неё в `kind()` брать план «autoservicio». Ещё лучше: свои вопросы для франшизы («¿Tienes local?», «¿En qué ciudad?», «¿Cuándo quieres abrir?»).
2. **Главная, блок «Llave en mano»:** добавить ссылку «Cómo funciona la franquicia» → `/franquicia/como-funciona/` рядом с кнопкой «Quiero mi lavandería».
3. **Главная, калькулятор «¿Cuánto puede facturar tu lavandería?»:** ссылка «Simulador con gastos y punto de equilibrio» → `/franquicia/rentabilidad/`.
4. **Гид `/guias/cuanto-factura-una-lavanderia-autoservicio/`:** ссылка на `/franquicia/rentabilidad/` (там та же формула плюс расходы и точка безубыточности).
5. **Sitemap/llms.txt:** раздел отдаёт строки через `llms()`; они попадут в `/llms.txt` при полной сборке.
6. Пункт меню «Franquicia» и ссылка в подвале уже есть, спасибо.

## Higgsfield (лимит раздела $2,0)

Потрачено **$1,654**: 5 фото Soul по $0,188 (local_vacio, plano, obra, llaves, medir) и 1 видео Kling 5 с ($0,714, записано вручную в `work/hf_spend.jsonl` с `"sec": "franquicia"`). Исходники: `work/content/franquicia/hf/`, скрипт `work/content/franquicia/gen_media.py`.
