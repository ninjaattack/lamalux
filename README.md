# LamaLux: сайт и каталог (ноябрь 2026)

B2B-сайт на испанском (лавандерии самообслуживания, отели, хостелы, ниши под Google Ads, франшиза Flander) и PDF-каталог ES/EN.
LamaLux — марка Lavanderías Industriales Flander S.L. (Valencia), у компании своя сеть: 17 «Lavandería Autoservicio Flander».

## Как собрать и посмотреть

```bash
python3 -I src/build_site.py                  # весь сайт: ~300 HTML, sitemap, robots, llms.txt, _redirects, _headers, deploy/nginx
python3 -I src/build_site.py --only guias     # один раздел (home, misc или имя файла из src/sections/)
python3 -I tools/check_site.py                # проверка: битые ссылки и картинки, дубли title, h1, JSON-LD, длинные тире
python3 -I src/build_catalog.py               # оба PDF
python3 -m http.server 8812 --directory site  # http://localhost:8812
```

## Языковые версии (27.11.2026)

Английский `/en/`, каталанский `/ca/`, баскский `/eu/`, галисийский `/gl/`: по 39 продающих страниц (главная, предложения, машины,
«о компании», таблица, франшиза). Города, ниши и гиды только на испанском: сотни машинных копий Google считает спамом.

```bash
.venv/bin/python -I src/build_site.py        # испанский сайт (в .venv стоят pillow и beautifulsoup4)
.venv/bin/python -I tools/i18n.py apply      # языковые версии, hreflang, переключатель в подвале, sitemap
.venv/bin/python -I tools/check_site.py
```

Поменялся испанский текст: `i18n.py extract`, `chunks` (непереведённое ляжет в `work/i18n/chunks/<язык>/`), перевод положить
в `work/i18n/out/<язык>/` тем же порядком, `python3 -I tools/i18n_check.py <язык>`, `i18n.py merge`, `apply`. Память переводов:
`work/i18n/tm/<язык>.json`. Без перевода строка остаётся испанской, список в `work/i18n/missing.json`. Сообщения в WhatsApp
и юридические страницы не переводятся. `deploy/deploy.sh` запускает `apply` сам. Переводы машинные, носитель не вычитывал.

## Устройство

```
src/build_site.py        ядро: CONFIG (телефон, WhatsApp, email, вебхук), данные машин, write_page, общие блоки, главная,
                         ficha técnica, sobre, юридические страницы, sitemap/robots/llms.txt, файлы деплоя
src/sections/*.py        разделы, подключаются сами (контракт: src/sections/README.md)
  maquinas.py            /maquinas/: хаб, 4 семейства, 21 модель, monedero, secadoras a gas, por capacidad
  sectores.py            /sectores/: 22 ниши под Google Ads + 17 «ниша × город» (данные INE), калькуляторы
  franquicia.py          /franquicia/: хаб, cómo funciona, rentabilidad (симулятор)
  guias.py               /guias/: 38 гидов (work/content/guides/*.json)
  zonas.py               /zonas/: 19 регионов, 155 городов, карта Испании (индексируются только города из белого списка)
  ofertas.py             предложения владельцам работающих прачечных (27.11): /financiacion/, /mas-maquinas-en-el-mismo-local/
                         (расчёт стены), /renovar-maquinas-de-lavanderia/ (оклейка в цвет), /servicio-tecnico/ (гарантия 2 + 1)
  referidos.py           /programa-de-referidos/ (сумма вознаграждения: REF["reward"], пока пусто)
src/site/                шаблоны _head.html и _foot.html, главная index.html, styles.css (ядро), app.js (ядро)
src/site/css|js/<раздел> CSS раздела грузится только на его страницах; JS склеивается с app.js
src/specs.py             ВСЕ цифры машин (из каталога производителя, work/specs_source.json)
work/content/points.json сеть Flander: 17 точек, рейтинги, 6 отзывов Google (14.11.2026)
work/flander_photos/     фото владельца с карточек Google Maps (raw/ и manifest.json); на сайте site/assets/img/flander/
work/research/           исследование «№1 в Испании»: plan_no1.md, заметки, keywords.csv, redirects.csv
work/requests/*.md       вопросы владельцу и пожелания от каждого раздела
deploy/nginx-lamalux.conf конфиг своего сервера (если не Cloudflare/Netlify)
```

## Правила контента

- Ни одной выдуманной цифры, цены, отзыва или клиента. Цифры машин только из `specs.py`; рыночные цифры только со ссылкой на источник.
- Коротко, без длинных тире (сборка падает, если тире есть в тексте).
- Одна зелёная WhatsApp-кнопка на экран.
- Машины LamaLux показываем только настоящими фото. Сгенерированные сцены с нашими машинами владелец забраковал.
- **В лавандериях Flander стоят машины Electrolux** (видно на их фото). Фото сети подписываем «Lavandería Flander, адрес»
  и не ставим на страницы машин LamaLux, пока владелец не пришлёт фото точек с LamaLux.

## Что на сайте для продаж

- Квиз в окне (все «Pedir precio»): ниша, метры, сроки, набор машин, контакт → WhatsApp, звонок или email. Параметры
  `quiz_btn(..., note=, skip_local=)`, ниша передаётся как есть.
- Видео-витрина на первом экране, плашка рейтинга Google, карта и фото сети Flander, настоящие отзывы.
- Подсказка «¿Te ayudamos a elegir?» (40 с или полстраницы) и окно «Antes de irte» при уходе (только десктоп).
  Не чаще раза в 2–3 дня, не появляются, если человек уже открыл квиз или написал.
- Калькуляторы: доходность лавандерии (главная), симулятор франшизы, подбор по кг/день в нишах, фактор G в гидах.
- События для GA4/GTM уже уходят в `dataLayer`: `generate_lead` (с `lead_id`), `contact_whatsapp`, `contact_call`, `contact_email`
  (один клик = одно событие, место кнопки в `cta_location`), `quiz_*`, `nudge_*`, `exit_*`, `maps_open`, `referral_*`.

## Индексация (по исследованию, 14.11)

Полную матрицу «ниша × город» не строим: спроса нет, и Google считает это спамом (scaled content, doorway).
В индексе ~143 страницы. Города вне белого списка (`work/geo/index_whitelist.json`) и «ниша × город» без местной
фактуры LamaLux/Flander закрыты `noindex,follow` и не в sitemap. Открывать по мере кейсов от владельца.

## Запуск

1. Домен `lamalux.online` (GoDaddy, DNS там же), сервер 135.181.109.80 (Hetzner, Ubuntu 26.04), вход по ключу
   `~/.ssh/lamalux_fornex`, адрес в `deploy/server.env`. Первый раз: `ssh -i ~/.ssh/lamalux_fornex root@IP 'bash -s' -- lamalux.online
   < deploy/setup_server.sh` (nginx, Let's Encrypt, файрвол, если на сервере нет других служб). Каждая выкладка: `./deploy/deploy.sh`
   (сборка, проверка, rsync, конфиг nginx, служба заявок). Конфиг `deploy/nginx-lamalux.conf` собирается из `CONFIG["SITE_URL"]`.
   Старый lamalux.es пока на WordPress; если перевести его сюда, добавить server для lamalux.es с 301 на lamalux.online.
2. 301 со старого lamalux.es (в том числе адреса без слэша) и с `/soluciones/` уже в `_redirects`: 62 правила, все цели проверены.
3. HSTS стоит на 300 с. После недели без проблем с HTTPS поднять до `max-age=31536000` в `build_deploy_files()`.
4. Заявки: все формы (квиз, контакт, рефералы) шлют `POST /api/lead` → `deploy/lead_server.py` (служба `lamalux-leads`).
   Каждая заявка пишется в `/var/lib/lamalux-leads/leads.jsonl` на сервере и уходит письмом на info@lamalux.com от
   solicitudes@lamalux.online через SMTP Brevo (аккаунт hello@pazl.ai, домен подтверждён DKIM). Ключ SMTP кладёт на сервер
   `./deploy/set_mail.sh`. Если письмо не ушло, служба повторяет каждые 5 минут. Посмотреть заявки:
   `ssh -i ~/.ssh/lamalux_fornex root@135.181.109.80 tail -n 20 /var/lib/lamalux-leads/leads.jsonl`.
   У каждой заявки код `Ref: LMX-XXXXX` (он же в тексте WhatsApp), метки gclid и UTM.
5. GA4 и Google Ads через GTM: вписать ID в `CONFIG["GTM_ID"]`. Тогда сами включатся баннер cookies (Aceptar, Rechazar и
   Configurar с одинаковым весом), Consent Mode v2 (режим Basic) и ссылка «Configurar cookies» в подвале. В тот же день
   обновить `/politica-de-cookies/` и политику приватности (тексты в `build_misc()`).
6. Search Console и Bing подключены 14.11 (домен, sitemap). Новые страницы: `python3 -I tools/indexnow.py` после выкладки.
7. Google Ads: структура кампаний и минус-слова в `work/research/google_ads_plan.md`, план целиком в `work/research/plan_no1.md`.

## Higgsfield

`work/hf.py`, ключ в `.env`. Лимит $15, потрачено ≈ $12,6 (журнал `work/hf_spend.jsonl`; Kling пишется вручную, оценка API = 0).

## Что ждём от владельца

`ВОПРОСЫ_КЛИЕНТУ.md` (общий список) и `work/requests/*.md` (по разделам). Главное: цены «desde», финансирование,
условия франшизы и рефералов, какие точки Flander с машинами LamaLux, фото и видео точек, срок ответа на заявку.

## Машина продаж (29.11.2026)

Папка `machine/`: очередь «кому писать сегодня», сообщения, личные страницы прачечных, админка менеджера.
Описание, запуск и что не сделано: `machine/README.md`. Никому ничего не отправляет, наружу не выложена.
