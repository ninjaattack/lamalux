# Запросы раздела «guias» к ядру (14.11.2026)

Раздел гидов переделан: `src/sections/guias.py`, `src/site/css/guias.css`, `src/site/js/guias.js`, `work/content/guides/*.json`.
Slug старых 28 гидов не менялись. Добавлено 5 новых гидов (ядро подхватит их само через `GUIDES`, в llms.txt тоже).

## 1. Вопросы владельцу по цифрам specs (в гидах не публикуем спорное)
- **LX35-W, фактор G 325.** По формуле G = (2π·rpm/60)²·r/g при барабане 820 мм и 800 rpm выходит 293 (на 11 % меньше).
  У остальных моделей фича выше расчёта на 2 % (LX13-W 363 против 355, LX45-W 325 против 318), у LX35-W расхождение явно ошибка
  копирования. В калькуляторе фактора G пресета LX35-W нет, пока не подтвердят. Нужен верный фактор G или диаметр барабана LX35-W.
- **Газ: kg/h и BTU/h не сходятся.** LX13-DS: 0,6 kg/h и 55.000 BTU/h. 55.000 BTU/h = 16,1 kW, а 0,6 kg/h пропана это около 7,7 kW.
  Так у всех DS/DD/WD. Какой газ и какие единицы верны? В гидах пишем обе цифры как в фиче, без пересчёта в деньги.
- Напряжение и фазы моделей, расход воды за цикл: в гидах везде «confírmalo con LamaLux». Если появятся цифры, добавим.

## 2. Предложения ядру (по желанию)
- `FAM_GUIDES`: добавить новые гиды в ссылки семейств:
  `w` + `potencia-electrica-para-una-lavanderia`, `distribucion-de-una-lavanderia-autoservicio`;
  `ds`, `dd` + `potencia-electrica-para-una-lavanderia`.
- `SOLUTIONS["lavanderia-autoservicio"]["guides"]` (если раздел решений остаётся): + `como-funciona-una-lavanderia-autoservicio`,
  `precios-de-una-lavanderia-autoservicio`, `epigrafe-iae-de-una-lavanderia-autoservicio`.
- sitemap: `lastmod` сейчас TODAY у всех страниц. У гидов есть поле `updated` в JSON. Если `write_page` получит параметр `lastmod`,
  гиды будут отдавать честную дату изменения.
- `ORG.logo` сейчас SVG (`/assets/favicon.svg`). Для Google лучше растровый логотип (PNG 512×512): гиды ссылаются на него в Article.publisher.
- OG-картинка гидов: сейчас фото семейства машины (`/assets/img/m/*_side@2x.webp`). Если будет шаблон OG 1200×630, гиды его возьмут.

## 3. Что раздел использует из ядра
`write_page(..., data_extra={"gd": {...}})` только на страницах с инструментами; `quiz_btn` (одна кнопка на гид, белая на тёмном блоке),
`line_wa` (контурная, в хабе), `net_badge`, `stars_svg`, `GREVIEWS`, `POINTS`, `NETWORK`, `PLANS`, `MODEL`, `CAT`, `FAM`, `LOGO`, `LEGAL`, `ORG`.
Зелёных кнопок WhatsApp в гидах нет: на экране остаётся только FAB/нижняя панель ядра.

## 4. Дополнение 14.11 (5 новых гидов по семантике)
- Гид `montar-lavanderia-autoservicio-con-o-sin-franquicia` ссылается на блок «Llave en mano / Solo máquinas» главной через `/#h-paths`
  (это id заголовка). Если у секции появится свой id (например `llave-en-mano`), скажите: поменяем ссылку.
- Новые slug для `FAM_GUIDES`/главной: `cuanto-cuesta-montar-una-lavanderia-autoservicio`, `montar-lavanderia-autoservicio-con-o-sin-franquicia`,
  `plan-de-negocio-lavanderia-autoservicio`, `lavadora-industrial-nueva-o-de-segunda-mano`, `lavadora-industrial-o-domestica`.
