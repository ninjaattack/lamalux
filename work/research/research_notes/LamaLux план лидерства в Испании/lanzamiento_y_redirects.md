# Запуск нового lamalux.es: карта 301 со старого сайта и технический/юридический чек-лист (Испания, ноябрь 2026)

Дата проверки: 14.11.2026. Файл редиректов: `/Users/anatoliymikhaylow/lamalux/work/research/redirects.csv` (66 строк). Все «собственные проверки» сделаны curl/dig/REST API только на чтение; браузер, Lighthouse и вход куда-либо не использовались. Пометка «оценка» = мой вывод, а не правило из источника.

## A1. Что сейчас стоит на lamalux.es и какие у него URL

### Takeaway
Старый lamalux.es — маленький WordPress на nginx (DigitalOcean), всего около 20 содержательных URL: главная ES, /en/, 4 страницы-семейства (ES) + 4 (EN), 8 архивов таксономии и PDF-каталоги. Отдельных страниц моделей нет (модели во вкладках семейства), поэтому карта простая. Wayback знает о домене только парковку Gandi (апрель 2026), а поиск не нашёл ни одной проиндексированной страницы: SEO-риск переезда низкий.

### Cited Findings
- Сервер: `Server: nginx/1.18.0 (Ubuntu)`, A-запись 64.227.121.81, NS ns1/ns2/ns3.digitalocean.com; http → https 301 уже есть; `www.lamalux.es` не резолвится (нет DNS-записи); TTL A-записи ≈ 3600 с (в момент проверки осталось 2873), SOA minimum 1800; DS/DNSKEY нет (DNSSEC выключен); CAA нет; MX у lamalux.es нет (почта info@ живёт на lamalux.com, MX = Google Workspace) — собственная проверка curl -I / dig [https://lamalux.es/](https://lamalux.es/)
- CMS = WordPress: открыт REST API, namespaces `wp/v2`, `contact-form-7/v1` и т.д.; тема `wp-content/themes/theme`, плагин Contact Form 7 5.9.8 с Google reCAPTCHA v3; /wp-login.php отдаёт 200 — [https://lamalux.es/wp-json/](https://lamalux.es/wp-json/)
- Всего 2 страницы WP: «Главная — Espanol» (id 382, изменена 2026-07-29) и «Главная — English» (id 14, 2024-11-15); записей (posts) 0; пользователь `admin` — [https://lamalux.es/wp-json/wp/v2/pages](https://lamalux.es/wp-json/wp/v2/pages?per_page=100&_fields=id,link,slug,status,title,modified)
- `/sitemap.xml` → 301 → `/wp-sitemap.xml`; индекс содержит 8 под-sitemap (pages, prod, prod_cat, users × ES/EN) — [https://lamalux.es/wp-sitemap.xml](https://lamalux.es/wp-sitemap.xml)
- URL из sitemap: `/`, `/en/`; `/prod/lavadora/`, `/prod/secadora-de-tambor-individual/`, `/prod/secadora-de-tambor-apilable/`, `/prod/lavadora-secadora-apilable/` (lastmod 2024-12-17); `/en/prod/washing-machines/`, `/en/prod/single-tumble-dryer/`, `/en/prod/stack-tumble-dryer/`, `/en/prod/stack-washer-dryer/`; `/prod_cat/…` ×4 и `/en/prod_cat/…` ×4; `/author/admin/`, `/en/author/admin/` — [https://lamalux.es/wp-sitemap-posts-prod-1.xml](https://lamalux.es/wp-sitemap-posts-prod-1.xml), [https://lamalux.es/en/wp-sitemap-posts-prod-1.xml](https://lamalux.es/en/wp-sitemap-posts-prod-1.xml)
- Вне sitemap, но отдают 200: 4 пустые русские таксономии (`/prod_cat/stiralnye-mashiny/`, `/prod_cat/sushilnye-mashiny/`, `/prod_cat/tandem-sushilnyh-mashin/`, `/prod_cat/stiralno-sushilnyj-tandem/`, count 0), рубрики «без рубрики» ES/EN/RU, `/feed/`, `/en/feed/`, `/comments/feed/`, `/page/2/`; `/glavnaya-espanol/` и `/glavnaya-english/` уже 301 на / и /en/ — [https://lamalux.es/wp-json/wp/v2/prod_cat](https://lamalux.es/wp-json/wp/v2/prod_cat?per_page=100)
- Навигация главной: только якоря (#intro, #catalog, #delivery, #demonstration), 4 ссылки на семейства, переключатель ES/EN, кнопка «Descargar catálogo ES» → `/wp-content/uploads/2024/11/lamalux_isp_ekranbez-dozaczii.pdf`; на /en/ — `lamalux_angl_ekran.pdf` и ссылка на franchise.prachka.com; контакты info@lamalux.com, tel:34613856675; юридических страниц (aviso legal/privacidad/cookies) в навигации и sitemap нет — [https://lamalux.es/](https://lamalux.es/), [https://lamalux.es/en/](https://lamalux.es/en/)
- Страницы семейств: «Lavadora» содержит вкладки «Lavadora de montaje suave» (LX13/16/22/27-W) и «Lavadora de montaje rigido» (LX13/16/22/27-WH); «Lavadora-secadora apilable» — LX13/16/22/27-WD и hard mount LX13/16/19/22/27-WDH; сушильные LX13…LX33-DS и двойные LX13…LX27-DD. Вкладка «Planos y archivos» ведёт на 4 PDF-чертежа: `/wp-content/uploads/2024/10/soft-mount-washer.pdf`, `soft-mount-stack-washer-dryer.pdf`, `single-tumble-dryer.pdf`, `stack-dryer.pdf` (все 200) — [https://lamalux.es/prod/lavadora/](https://lamalux.es/prod/lavadora/), [https://lamalux.es/prod/lavadora-secadora-apilable/](https://lamalux.es/prod/lavadora-secadora-apilable/)
- Медиатека: X-WP-Total = 132, публично видно 35; PDF: каталоги ES, EN и RU (`lamalux_rus_ekran.pdf`, 12,8 МБ) — [https://lamalux.es/wp-json/wp/v2/media](https://lamalux.es/wp-json/wp/v2/media?per_page=100)
- Wayback CDX по `lamalux.es/*` и по домену целиком: всего 3 захвата, все апрель 2026 (`/`, `/favicon.ico`, `/main-dbee9253.css`); страница — парковка «This domain name has been registered with Gandi.net» — [CDX](https://web.archive.org/cdx/search/cdx?url=lamalux.es&matchType=domain&output=json&fl=original,statuscode,timestamp,mimetype&limit=5000), [захват 2026-04-12](https://web.archive.org/web/20260412212827/http://lamalux.es/)
- Поиск `site:lamalux.es` не вернул ни одной страницы домена (инструмент не Google, US-индекс) — WebSearch 14.11.2026
- robots.txt на старом сайте: 404 — [https://lamalux.es/robots.txt](https://lamalux.es/robots.txt)
- На том же IP 64.227.121.81 живёт lamalux.com: тот же WordPress, `lang="ru-RU"`, hreflang ru/en/es, телефон +7 812…; у него есть копия испанского контента `lamalux.com/es/` и `/es/prod/lavadora/`, `/es/prod/secadora-de-tambor-individual/`, `/es/prod/secadora-de-tambor-apilable/`, `/es/prod/lavadora-secadora-apilable/` с canonical на себя — [https://lamalux.com/wp-sitemap.xml](https://lamalux.com/wp-sitemap.xml), [https://lamalux.com/es/](https://lamalux.com/es/)
- История lamalux.com в Wayback (2012–2018: about50.html, services.html, lamalux.pdf и т.п.) к нынешнему бизнесу не относится — [CDX lamalux.com](https://web.archive.org/cdx/search/cdx?url=lamalux.com/*&output=json&fl=original,statuscode,timestamp&collapse=urlkey&limit=3000)

### Inferences
- Оценка: WordPress на .es поднят после апреля 2026 (до этого парковка Gandi), поэтому внешних ссылок и индекса почти нет; главное, что стоит сохранить, — PDF-каталоги (их рассылали в WhatsApp/почте) и 4 страницы семейств.
- Оценка: регистратор .es, скорее всего, Gandi (по парковке апреля 2026); NS при этом у DigitalOcean. Точно видно только в панели регистратора.
- Оценка: старый REST API отдаёт логин `admin`, список медиа и страниц; после переезда все `/wp-*` пути просто исчезнут, это и хорошо.

### Gaps
- Логи nginx и данные Google Search Console старого сайта недоступны: реальных входящих ссылок и проиндексированных URL в Google не видно. Надо открыть GSC (если был) или выполнить `site:lamalux.es` в Google вручную.
- 97 из 132 медиафайлов скрыты от REST API (вероятно, фильтр языка плагина переводов); их пути не перечислены, покрыты паттерном `/wp-content/uploads/*`.
- Плагин мультиязычности не виден в REST namespaces (по URL /en/ похоже на Polylang; не подтверждено).

## A2. Карта редиректов (redirects.csv), нормализация вариантов и что делать с /soluciones/ и lamalux.com

### Takeaway
В CSV 66 строк: 28 × 301, 2 × 302 (временные для /en/), 31 × 410 (мусор WP), 5 × keep. Все цели существуют в `site/` (проверено скриптом). Цепочек нет, на главную ведут только /en/ и slug-и главных. Hard mount WH/WDH отдельных URL не имели — их страницы ведут на семейства, строки помечены «HARD MOUNT DISCONTINUED».

### Cited Findings
- Google: для переезда со сменой URL составить карту старый→новый URL, ставить серверные 301/308, не вести массово на главную, избегать цепочек (если неизбежно, «ideally no more than 3 and fewer than 5»), держать редиректы «generally at least 1 year», для контента, который не переносится, отдавать 404/410; Change of Address не нужен при «moving paths within the same domain» и смене www/non-www — [Google: Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- Google обрабатывает все 4xx кроме 429 одинаково (404 = 410 для индексации); 301 и 308 — сильный сигнал, 302 и 307 — слабый — [Google: HTTP status codes](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)
- 301 и 308 «heuristically cacheable» по умолчанию (браузер может запомнить редирект навсегда), для 302 такого нет — [RFC 9110 §15.4.2, §15.4.9](https://www.rfc-editor.org/rfc/rfc9110.txt)
- Cloudflare `_redirects` не матчит query-строку («Matching on query parameters is not supported»), коды только 301/302/303/307/308 и 200-прокси, 404/410 не поддерживаются, по умолчанию 302 — [Cloudflare Workers: Redirects](https://developers.cloudflare.com/workers/static-assets/redirects/)
- Netlify матчит правила независимо от завершающего слэша; редирект не применяется, если по пути есть файл (нужен `!`); поддерживает 301/302/404/200 — [Netlify: Redirect options](https://docs.netlify.com/manage/routing/redirects/redirect-options/)
- Сам старый сервер: `/prod/lavadora` (без слэша) → 301 → `/prod/lavadora/`; `/en` → 301 → `/en/`; `?p=382` → 301 → `/`; `?page_id=14` → 301 → `/en/` — собственная проверка curl [https://lamalux.es/prod/lavadora](https://lamalux.es/prod/lavadora)

### Сводка карты (полная — в CSV)
| Старый URL | Новый | Код |
|---|---|---|
| `/prod/lavadora/`, `/prod_cat/lavadora/` | `/maquinas/lavadoras-industriales/` | 301 (WH discontinued) |
| `/prod/secadora-de-tambor-individual/`, `/prod_cat/…` | `/maquinas/secadoras-industriales/` | 301 |
| `/prod/secadora-de-tambor-apilable/`, `/prod_cat/…` | `/maquinas/secadoras-dobles/` | 301 |
| `/prod/lavadora-secadora-apilable/`, `/prod_cat/…` | `/maquinas/columnas-lavadora-secadora/` | 301 (WDH discontinued) |
| `/en/prod/washing-machines/` и т.п. (8 URL) | те же ES-семейства | 301, closest, цель сменить на EN позже |
| `/en/` и `/en/*` | `/` | **302** (временный) |
| `…/2024/11/lamalux_isp_ekranbez-dozaczii.pdf` | `/catalogo/LamaLux-catalogo-ES.pdf` | 301 |
| `…/2024/11/lamalux_angl_ekran.pdf` | `/catalogo/LamaLux-catalogo-EN.pdf` | 301 |
| `…/2024/11/lamalux_rus_ekran.pdf` | `/catalogo/LamaLux-catalogo-EN.pdf` | 301 closest (lang=ru) |
| 4 PDF-чертежа `…/2024/10/*.pdf` | страницы семейств | 301 closest |
| `/wp-sitemap.xml` | `/sitemap.xml` | 301 |
| `/author/*`, `/category/*`, `/feed/`, под-sitemap, русские prod_cat, `/wp-*` | — | 410 (на Cloudflare = 404) |

### Нормализация вариантов (не дублируется построчно в CSV)
- http → https: делает хостинг (Cloudflare «Always Use HTTPS» или nginx); правила `_redirects` пишутся только для https и относительных путей.
- www → без www: каноника нового сайта `https://lamalux.es/…`; `www` сейчас не существует в DNS. Создать proxied-запись `www` и правило 301 `https://www.*` → `https://${1}` с сохранением query — [Cloudflare: Redirect www to root](https://developers.cloudflare.com/rules/url-forwarding/examples/redirect-www-to-root/). Change of Address не нужен (см. выше).
- Завершающий слэш: на Cloudflare Workers по умолчанию `auto-trailing-slash`: `/folder` → 307 → `/folder/` — [Cloudflare: HTML handling](https://developers.cloudflare.com/workers/static-assets/routing/advanced/html-handling/). Для старых путей без слэша (`/prod/lavadora`) файла нет, поэтому в `_redirects` добавить вторую строку без слэша для 8 страниц семейств, 8 prod_cat и `/en` (Cloudflare сам слэш в правилах не нормализует: в документации только явный пример `/trailing /trailing/ 301`). На Netlify это не нужно (матчит оба варианта).
- Query-варианты (`/?p=382`, `/?page_id=14`, `/?s=…`, `/prod/…/?lang=en`): на Cloudflare по query не матчить; `/?p=…` и `/?s=…` просто откроют главную (200), что приемлемо. Если нужен строгий ответ, это делается только Worker-ом (оценка).
- Регистр: пути WP были в нижнем регистре; отдельных правил не нужно.
- 410 vs 404: Google их не различает; на Cloudflare 410 через `_redirects` невозможен, поэтому все строки 410 можно не переносить в `_redirects` (они и так дадут 404 с `404.html`). На nginx/Netlify 410 можно оставить.
- Порядок в `_redirects`: сначала точные строки (статические, лимит 2000), затем паттерны со `*` (динамические, лимит 100); `/en/*` — последней — [Cloudflare: Redirects](https://developers.cloudflare.com/workers/static-assets/redirects/).

Пример `_redirects` (оценка; генерировать из CSV, строки 301/302 c относительными путями):
```
/prod/lavadora/                       /maquinas/lavadoras-industriales/      301
/prod/lavadora                        /maquinas/lavadoras-industriales/      301
/prod_cat/lavadora/                   /maquinas/lavadoras-industriales/      301
/wp-content/uploads/2024/11/lamalux_isp_ekranbez-dozaczii.pdf  /catalogo/LamaLux-catalogo-ES.pdf  301
/wp-sitemap.xml                       /sitemap.xml                            301
/en/prod/washing-machines/            /maquinas/lavadoras-industriales/      301
/en/                                  /                                       302
/en                                   /                                       302
/en/*                                 /                                       302
```

### /soluciones/ → /sectores/ (внутренний переезд нового сайта)
- В исходниках раздела sectores уже есть карта `SOLUCIONES_MAP`: `lavanderia-autoservicio`→`/sectores/lavanderia-autoservicio/`, `hostels-y-apartamentos-turisticos`→`/sectores/hostels-y-albergues/`, `residencias-de-estudiantes`→`/sectores/residencias-de-estudiantes/`, `hoteles-y-restaurantes`→`/sectores/hoteles/`, `tintorerias`→`/sectores/tintorerias/`; старые страницы генерируются как noindex + meta refresh + canonical на новую — `/Users/anatoliymikhaylow/lamalux/src/sections/sectores.py` (строки 31–37, 326–336).
- На момент проверки в `site/` ещё нет `/sectores/` и `/franquicia/`, а `/soluciones/*` есть и стоят в sitemap.xml (241 URL); главная уже ссылается на `/sectores/` — собственная проверка `site/`.
- Оценка: `/soluciones/` никогда не публиковался на lamalux.es, поэтому внешних ссылок нет и редиректы для него не обязательны. Если страницы-заглушки всё же выкладываются, лучше заменить meta refresh настоящими 301 в `_redirects` (Google называет клиентские редиректы крайней мерой — [site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)) и убрать `/soluciones/` из sitemap. В CSV эти строки не включены (source не со старого сайта).

### lamalux.com/es/ (дубль испанского контента)
- Оценка: после запуска стоит решить с владельцем, гасить ли `lamalux.com/es/…` 301-ми на lamalux.es (`/es/`→`/`, `/es/prod/lavadora/`→`/maquinas/lavadoras-industriales/` и т.д. по той же схеме), иначе два домена конкурируют одним ES-текстом. Это другой сайт и другая зона DNS, в CSV не включено.

### Inferences
- Оценка: для EN-страниц выбран 301 на ES-аналог (старые пути `/en/prod/…` в будущей EN-версии не повторятся), а для самого `/en/` — 302, чтобы браузеры не закэшировали редирект на путь, который скоро снова станет страницей.
- Оценка: PDF-чертежи монтажники могли сохранить ссылками; если владелец подтвердит, что чертежи нужны, проще оставить файлы по старым путям (keep) или выложить новые PDF и вести на них.

### Gaps
- Нет данных GSC/логов о том, какие из старых URL реально получают трафик; приоритеты 301 выставлены по навигации.
- Решение по RU-каталогу (301 на EN или 410) и по чертежам — за владельцем.

## B1. Хостинг статики: варианты, лимиты, файлы редиректов/заголовков, рекомендация

### Takeaway
Рекомендация: Cloudflare (Workers Static Assets, либо Pages) с переносом DNS lamalux.es в Cloudflare. Бесплатно, запросы к статике бесплатные и безлимитные, 20 000 файлов (у сайта ~402 файла, 59 МБ), до 25 МиБ на файл (самый большой — каталог 10 МБ), `_redirects` и `_headers` из папки. Vercel Hobby и GitHub Pages для коммерческого сайта не подходят по условиям, Netlify Free подходит, но при исчерпании кредитов сайт ставится на паузу.

### Cited Findings
- Cloudflare Workers Static Assets: Free — 20 000 файлов на версию, Paid — 100 000; 25 MiB на файл; «Requests to static assets are free and unlimited» — [Workers limits](https://developers.cloudflare.com/workers/platform/limits/), [Static assets billing](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/)
- Если Worker-скрипт запускается первым (`run_worker_first`) и бесплатный лимит исчерпан, запросы получают 429, а не статику — [Static assets billing](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/)
- Cloudflare Pages: Free 500 сборок/мес, 20 000 файлов, 25 MiB на файл, 100 кастомных доменов на проект; `_redirects` до 2000 статических + 100 динамических; `_headers` до 100 правил, строка до 2000 символов — [Pages limits](https://developers.cloudflare.com/pages/platform/limits/)
- `_redirects` (Workers): формат `[source] [destination] [code?]`, по умолчанию 302, один `*` на правило (`:splat`), плейсхолдеры `:name`, лимит 2000+100, 1000 символов на строку, редиректы срабатывают даже если файл существует и идут раньше заголовков — [Cloudflare Redirects](https://developers.cloudflare.com/workers/static-assets/redirects/)
- `_headers` (Workers): блок «путь + строки `Name: value`», до 100 правил, 2000 символов на строку, `!Header` удаляет заголовок, по умолчанию `Cache-Control: public, max-age=0, must-revalidate`; пример для фингерпринтованных ассетов `public, max-age=31556952, immutable`; правила не применяются к ответам Worker-кода — [Cloudflare Headers](https://developers.cloudflare.com/workers/static-assets/headers/)
- Apex-домен на Pages требует, чтобы зона была в Cloudflare (смена NS); поддомен можно подключить CNAME с внешнего DNS; CNAME, добавленный вручную до привязки в Pages, даёт ошибку 522; CAA может блокировать выпуск сертификата — [Pages custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/)
- Netlify Free: лимит 300 кредитов, кастомные домены с SSL; Personal $9/мес (1000 кредитов), Pro $20/мес (3000) — [Netlify pricing](https://www.netlify.com/pricing/); при исчерпании кредитов проекты Free ставятся на паузу до следующего цикла (страница «Site not available») — по [Netlify billing FAQ](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/billing-faq-for-credit-based-plans/) (по сводке поиска, страницу целиком не открывал)
- Netlify `_redirects` + `netlify.toml`; жёсткого лимита правил нет, при 10 000+ советуют плейсхолдеры; правила `_redirects` обрабатываются раньше toml — [Netlify redirects overview](https://docs.netlify.com/manage/routing/redirects/overview/)
- Vercel Hobby: «You shall only use the Services under a Hobby plan for your personal or non-commercial use» — [Vercel Terms §4](https://vercel.com/legal/terms); Hobby включает 100 GB Fast Data Transfer, 1 млн CDN-запросов — [Vercel Hobby](https://vercel.com/docs/plans/hobby)
- GitHub Pages: сайт до 1 GB, мягкий лимит 100 GB/мес трафика, «is not intended for or allowed to be used as a free web-hosting service to run your online business» — [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

### Inferences
- Оценка: Cloudflare лучше всего по сочетанию «бесплатно + коммерческое использование + безлимит статики + `_redirects/_headers` из папки + edge в Испании». Деплой из папки: `wrangler deploy` (Workers, `assets.directory = "site"`) или загрузка папки в Pages (Direct Upload). 404: положить `404.html` в корень (уже есть) и включить `not_found_handling = "404-page"`.
- Оценка: альтернатива без переноса DNS — тот же droplet DigitalOcean (nginx уже работает и обслуживает lamalux.com): статика в root, редиректы через `map` + `return 301/410`, заголовки `add_header`. Минус: обновления ОС/nginx и сертификата на вас, нет CDN.
- Оценка: испанский хостинг (Apache + .htaccess) тоже возможен (поддерживает 410 и любые заголовки), но для статики это лишние деньги; конкретные тарифы не проверял.
- Пример `_headers` (оценка, проверить CSP в режиме Report-Only перед включением):
```
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Strict-Transport-Security: max-age=300
/css/*
  Cache-Control: public, max-age=31536000, immutable
/js/*
  Cache-Control: public, max-age=31536000, immutable
/assets/*
  Cache-Control: public, max-age=604800
/catalogo/*
  Cache-Control: public, max-age=86400
```
  CSS/JS подключаются с `?v=…`, поэтому долгий кэш безопасен; картинки в `/assets/` без хеша в имени — длинный immutable опасен при замене файла с тем же именем (оценка).

### Gaps
- Не проверены тарифы и возможности конкретных испанских хостеров.
- Точный текст Netlify billing FAQ про паузу на Free — по сводке поиска, не по прямому чтению страницы.

## B2. Перенос домена/DNS без простоя, www vs non-www, HSTS

### Takeaway
Порядок: снизить TTL у DigitalOcean → поднять сайт на Cloudflare (на *.workers.dev/*.pages.dev) и проверить редиректы → добавить зону lamalux.es в Cloudflare и вручную сверить записи → сменить NS у регистратора → после активации привязать домен и www. DNSSEC у домена сейчас выключен, MX у .es нет, поэтому переезд простой. Каноническая версия — без www. HSTS включать постепенно, preload — только когда уверены во всех поддоменах.

### Cited Findings
- Cloudflare full setup: добавить домен, проверить импортированные записи (быстрый скан «is not guaranteed to find all existing DNS records»), перед сменой NS выключить DNSSEC у регистратора, вписать NS Cloudflare точно, ждать до 24 ч — [Cloudflare full setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)
- www → apex: правило редиректа `https://www.*` → `https://${1}`, 301, query сохраняется — [Cloudflare example](https://developers.cloudflare.com/rules/url-forwarding/examples/redirect-www-to-root/)
- HSTS preload требования: валидный сертификат; редирект HTTP→HTTPS на том же хосте; все поддомены по HTTPS (включая www, если у него есть DNS-запись); заголовок с `max-age` ≥ 31536000, `includeSubDomains`, `preload`. Рекомендуемый разгон: 300 → 604800 → 2592000 с ожиданием полного max-age; «inclusion in the preload list cannot easily be undone» — [hstspreload.org](https://hstspreload.org/)
- Текущая зона: A 64.227.121.81 (TTL ≈ 3600), SOA min 1800, NS DigitalOcean, DS-записи нет, www нет, MX/TXT нет — собственная проверка dig [lamalux.es](https://lamalux.es/)

### Inferences (порядок запуска, оценка)
1. За 24–48 ч до переключения: TTL A-записи lamalux.es у DigitalOcean → 300 с.
2. Деплой `site/` + `_redirects` + `_headers` на Cloudflare; прогнать все строки CSV curl-ом на тестовом хосте (ожидаемый код и Location).
3. Добавить зону в Cloudflare; создать apex и proxied `www`; TXT для Google Search Console (см. B3); CAA не нужен (нет).
4. У регистратора (вероятно Gandi) сменить NS на пару Cloudflare. Старый droplet не выключать минимум 48 ч (lamalux.com продолжает на нём жить).
5. После «Active»: привязать lamalux.es (и www) к проекту, включить Always Use HTTPS, правило www→apex.
6. HSTS: начать с `max-age=300`, через неделю 604800, затем 1 месяц, затем год; `includeSubDomains` только когда все поддомены HTTPS; preload — не раньше, чем через несколько месяцев стабильной работы.
7. Почта lamalux.es не используется; оценка: добавить SPF `v=spf1 -all` и DMARC `p=reject` для неотправляющего домена, чтобы от имени lamalux.es нельзя было слать спам.

### Gaps
- Регистратор и доступ к его панели не подтверждены (whois .es закрыт).
- Не проверено, есть ли у lamalux.es другие поддомены, используемые где-то ещё.

## B3. Google Search Console, Bing Webmaster Tools, IndexNow и мониторинг после переезда

### Takeaway
Завести Domain property `lamalux.es` (DNS-верификация), отправить `/sitemap.xml`, следить за отчётами Sitemaps/Pages/Search queries несколько недель; Bing подключить импортом из GSC и добавить IndexNow-ключ в корень.

### Cited Findings
- Domain property «aggregates data for all subdomains, protocols, and subpaths» и требует DNS-верификации; URL-prefix свойство — только конкретный префикс с протоколом — [Search Console: Add a property](https://support.google.com/webmasters/answer/34592?hl=en)
- После переезда: отправить новый sitemap, следить за отчётами Sitemaps, Index Coverage и Search queries; предупреждения о редиректах в старом sitemap нормальны; средним сайтам нужно «a few weeks or more», чтобы Google показал новые URL — [Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- Инструменты проверки после деплоя: URL Inspection (видит ли Google разметку), Rich result status reports — [Google: Intro to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- Bing Webmaster Tools: My Sites → Import, вход в Google, выбор подтверждённых свойств с их sitemap; Bing периодически сверяет владение с GSC — [Bing blog](https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools)
- IndexNow: ключ — UTF-8 файл `{key}.txt` в корне сайта; до 10 000 URL в одном POST — [IndexNow documentation](https://www.indexnow.org/documentation); эндпоинты Amazon, Bing, Naver, Seznam.cz, Yandex, Yep и общий api.indexnow.org; отправка в один движок «will be shared across all IndexNow-enabled search engines» — [IndexNow FAQ](https://www.indexnow.org/faq)

### Inferences
- Оценка: Google в списке участников IndexNow не указан, поэтому для Google — только sitemap + Search Console.
- Оценка: генератор может после каждой сборки отправлять в IndexNow изменившиеся URL (статический ключ-файл в `site/`).
- Оценка: старый sitemap WP (если вообще был отправлен в GSC) удалить из отчёта после падения индексации старых URL до нуля.

### Gaps
- Был ли у старого сайта GSC/Bing — неизвестно.

## B4. Cookies по AEPD, Consent Mode v2, Política de cookies

### Takeaway
Сейчас сайт не ставит аналитических/рекламных cookies (нет сторонних скриптов, Google Maps грузится по клику), поэтому баннер формально не обязателен. Как только появятся GA4/Google Ads, нужен баннер по AEPD: «Rechazar» в той же первой капле, на том же уровне и с той же заметностью, что «Aceptar»; продолжение навигации не согласие; отзыв согласия так же прост; плюс отдельная Política de cookies. Действующая версия гида AEPD — «Guía actualizada en mayo 2024».

### Cited Findings
- LSSI art. 22.2: хранение/доступ к данным на устройстве требует согласия после «información clara y completa»; исключение — техническое хранение для передачи коммуникации или строго необходимое для услуги, которую пользователь явно запросил — [BOE LSSI](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758)
- Гид AEPD: на обложке «Guía actualizada en mayo 2024» — [AEPD Guía sobre el uso de las cookies](https://www.aepd.es/guias/guia-cookies.pdf)
- «la opción de rechazar las cookies deberá ofrecerse al usuario al mismo tiempo, al mismo nivel y con la misma visibilidad que la de aceptarlas, sin remitirle a otra capa» — [AEPD guía](https://www.aepd.es/guias/guia-cookies.pdf)
- Первая капля: идентификация издателя, цели, свои/третьих лиц, тип данных при профилировании, как принять/настроить/отклонить, заметная ссылка на вторую каплю; если «Aceptar» — кнопка, то и «Rechazar» — кнопка с текстом «Rechazar cookies»/«Rechazar» — [AEPD guía](https://www.aepd.es/guias/guia-cookies.pdf)
- «El CEPD ha establecido que seguir navegando no es una forma válida de prestar el consentimiento» — [AEPD guía](https://www.aepd.es/guias/guia-cookies.pdf)
- Срок: AEPD считает хорошей практикой, чтобы согласие действовало не более 24 месяцев — [AEPD guía §3.2.8](https://www.aepd.es/guias/guia-cookies.pdf)
- Отзыв: «El sistema que se ofrezca para retirar el consentimiento debe ser tan fácil como el utilizado cuando se prestó» (например, постоянный доступ к панели настроек) — [AEPD guía §3.2.9](https://www.aepd.es/guias/guia-cookies.pdf)
- Cookie walls без альтернативы запрещены; альтернатива «no necesariamente gratuita» — [AEPD guía §3.2.10](https://www.aepd.es/guias/guia-cookies.pdf)
- Аналитические cookies не освобождены от согласия (GT29: низкий риск, если первые, агрегированные, только статистика и с возможностью отказа) — [AEPD guía §2.1.2](https://www.aepd.es/guias/guia-cookies.pdf)
- Содержание Política de cookies: a) что такое cookies; b) типы и цели; c) кто их использует (свои/третьих лиц); d) как принять, отклонить, отозвать; e) передачи в третьи страны; f) профилирование с автоматическими решениями; g) срок хранения — [AEPD guía §3.1.1](https://www.aepd.es/guias/guia-cookies.pdf)
- Обновление июля 2023: адаптация к Directrices 03/2022 CEPD о «patrones engañosos», срок внедрения до 11.01.2024 — [AEPD nota de prensa](https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-actualiza-guia-cookies-para-adaptarla-a-nuevas-directrices-cepd) (по сводке поиска; [Cuatrecasas](https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/entra-vigor-nuevo-criterio-aepd-uso-de-cookies))
- Consent Mode: параметры `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`; Basic — теги не грузятся до взаимодействия с баннером («no data is transferred to Google at all»); Advanced — теги грузятся сразу и шлют измерения без cookies до согласия — [Google Consent mode](https://developers.google.com/tag-platform/security/concepts/consent-mode)
- Для ЕЭЗ: чтобы пользоваться измерением, персонализацией и ремаркетингом, надо собирать согласие и передавать сигналы; для персонализации нужны оба `ad_user_data` и `ad_personalization` — [Google Ads: Updates to consent mode for EEA](https://support.google.com/google-ads/answer/13695607?hl=en)
- Новый сайт: `app.js` только пушит события в `dataLayer` («GA4/GTM los recogen cuando se conecten»), `localStorage`/`document.cookie` не используются; Google Maps в «Sobre LamaLux» подгружается из `data-maps` (по клику); внешних скриптов нет; политика приватности говорит «Esta web no usa cookies de analítica ni de publicidad» — собственная проверка `site/js/app.js`, `site/sobre-lamalux/index.html`, `site/politica-de-privacidad/index.html`

### Inferences
- Оценка: при подключении GA4/Ads выбрать Consent Mode Basic (ничего до согласия) — это прямо совместимо с позицией AEPD; Advanced шлёт «cookieless pings» до согласия, и позиция AEPD по ним в гиде не разобрана (см. Gaps).
- Оценка: CMP — любая, умеющая Consent Mode v2 и кнопки Aceptar/Rechazar/Configurar одного вида; в подвале постоянная ссылка «Configurar cookies»; новая страница `/politica-de-cookies/` с пунктами a–g и таблицей cookies (имя, владелец, цель, срок).
- Оценка: перед загрузкой карты Google по клику показывать строку «al cargar el mapa, Google puede instalar cookies» и упомянуть это в Política de cookies.
- Оценка: текст политики приватности о cookies надо будет обновить в день подключения аналитики.

### Gaps
- Позиция AEPD по Advanced Consent Mode (pings без cookies до согласия) в гиде отдельно не разобрана.
- Точный перечень изменений версии «mayo 2024» по сравнению с июлем 2023 не извлекал.

## B5. Aviso legal (LSSI art. 10) и Política de privacidad (RGPD/LOPDGDD): что есть и чего не хватает

### Takeaway
Aviso legal на новом сайте уже содержит denominación social, CIF/NIF B44968501, domicilio (Avenida Burjassot 114-BJ, 46015 Valencia), email и телефон. Не хватает данных регистрации в Registro Mercantil (art. 10.1.b). В политике приватности не хватает пунктов RGPD art. 13: передачи в третьи страны (WhatsApp/Meta, Google Workspace), права отозвать согласие, обязательности данных, конкретных сроков хранения. Её нужно будет переписать, когда заработает вебхук заявок (сейчас `endpoint` пустой).

### Cited Findings
- LSSI art. 10.1: a) имя/denominación social, domicilio, email и любые данные для прямой связи; b) «datos de inscripción en el Registro Mercantil»; c) разрешения, если деятельность их требует; d) данные регулируемой профессии; e) NIF; f) при ценах — ясная информация о цене, с налогами и доставкой; g) кодексы поведения — [BOE LSSI (consolidado 23/01/2025)](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758)
- RGPD art. 13(1): личность и контакты ответственного; контакты DPO (если есть); цели и правовое основание; законный интерес (если 6.1.f); получатели; передачи в третьи страны и гарантии. 13(2): срок хранения или критерии; права; право отозвать согласие; право жалобы; обязательность данных и последствия отказа; автоматические решения — [GDPR art. 13 (текст)](https://gdpr-info.eu/art-13-gdpr/)
- LOPDGDD art. 11: можно дать «información básica» (ответственный, цель, права ст. 15–22 RGPD) и ссылку на остальное — [BOE LOPDGDD](https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673)
- Текущий `/aviso-legal/`: Titular (Lavanderías Industriales Flander S.L., CIF B44968501, Avenida Burjassot 114-BJ, 46015 Valencia), Contacto (info@lamalux.com, +34 613 856 675), Actividad, Uso del sitio, Propiedad intelectual, Enlaces, Ley aplicable; упоминаний Registro Mercantil нет — собственная проверка `site/aviso-legal/index.html`
- Текущая `/politica-de-privacidad/`: Responsable, Qué datos (имя, телефон, тип бизнеса, сообщение), Para qué, Base legal (согласие + преддоговорные меры), «Los formularios abren tu WhatsApp o tu correo… La web no guarda tus datos», Cuánto tiempo («Lo necesario…»), Destinatarios (WhatsApp/Meta по своим условиям), права + AEPD, Cookies («no usa cookies de analítica ni de publicidad») — собственная проверка `site/politica-de-privacidad/index.html`
- В `site/js/data.js` `endpoint: ""`, а `app.js` умеет POST на `D.endpoint` (CRM) — собственная проверка

### Inferences (что добавить, оценка)
- Aviso legal: строка «Inscrita en el Registro Mercantil de Valencia, Tomo …, Folio …, Hoja V-…, Inscripción …» (данные взять из nota simple или из выписки — у клиента). Пункт f) станет обязательным, если на сайт добавят цены «desde» (указать, с IVA или без). g) — только если компания присоединилась к кодексу поведения.
- Privacidad: (1) право отозвать согласие; (2) обязательные поля и последствия (без телефона не сможем ответить); (3) получатели/обработчики: хостинг (Cloudflare или другой), Google Workspace (почта info@lamalux.com на lamalux.com), Meta/WhatsApp, будущая CRM; (4) передачи в США и основание (например, EU-US Data Privacy Framework у провайдеров; проверить у каждого); (5) конкретный срок (например, 12 месяцев без договора, затем сроки по налоговому/торговому праву); (6) убрать фразу «La web no guarda tus datos», как только включат вебхук; (7) basic info по LOPDGDD art. 11 рядом с кнопкой отправки квиза (одна строка + ссылка).
- Оценка: email info@lamalux.com на другом домене — допустимо, но лучше указать и юридический email компании, если есть.

### Gaps
- Данные Registro Mercantil Flander S.L. не искал (нужен документ клиента; публичные агрегаторы не проверял).
- Не определено, кто для WhatsApp Business app — Meta как получатель или обработчик; формулировку лучше согласовать с юристом.

## B6. Google Business Profile для LamaLux

### Takeaway
Профиль можно получить, только если по адресу Av. Burjassot 114-BJ есть место, куда клиенты реально приходят в указанные часы, с персоналом и постоянной вывеской LamaLux (тогда storefront/hybrid). Если это просто офис/склад без приёма клиентов, вариант — service-area business со скрытым адресом, но центральный офис всё равно должен работать с персоналом. Верификация, скорее всего, видео: непрерывная запись ≥30 с с улицы, вывески, оборудования и доступа «только для персонала».

### Cited Findings
- Право на профиль: бизнес «has a physical location that customers can visit, or travels to customers where they are»; виртуальные офисы и почтовые ящики не допускаются; коворкинг — только с вывеской, приёмом клиентов и персоналом в часы работы; «Sales associates or lead generation agents for corporations aren't individual practitioners and aren't eligible» — [GBP guidelines](https://support.google.com/business/answer/3038177?hl=en)
- Service-area: один профиль на центральный офис с зоной обслуживания; «can't list a 'virtual' office unless that office is staffed during business hours»; адрес скрыть; зона обычно не дальше ~2 ч езды — [GBP guidelines](https://support.google.com/business/answer/3038177?hl=en)
- Категории: как можно меньше, «This business IS a», максимально конкретно; не использовать категории как ключевые слова — [GBP guidelines](https://support.google.com/business/answer/3038177?hl=en)
- Название — реальное имя, как на вывеске, сайте, бланках; без слоганов, городов, телефонов — [GBP guidelines](https://support.google.com/business/answer/3038177?hl=en)
- Способы верификации: телефон/SMS, email, живой видеозвонок (только в рабочие часы, показать вывески/улицу, оборудование, доступ в служебные зоны или ключи), открытка (код до 14 дней, действует 30 дней), видеозапись; проверка до 5 рабочих дней; мгновенная — через подтверждённый в Search Console сайт — [GBP verification](https://support.google.com/business/answer/7107242?hl=en)
- Видео: storefront/hybrid — улица, номер дома, соседние бизнесы; витрина/шоурум/вывеска с названием на постоянном носителе; доступ, который есть только у сотрудника. SAB — ориентиры у адреса, инструменты/оборудование/товар, можно показать «business permit, invoice, or utility bill» на имя профиля. Запись без монтажа, без пауз, ≥30 с, только вживую с мобильного через профиль, без банковских/налоговых/ID-номеров и чужих лиц — [GBP video verification](https://support.google.com/business/answer/14271705?hl=en)

### Inferences
- Оценка: что нужно от владельца: (1) подтвердить, что по Av. Burjassot 114-BJ клиенты LamaLux принимаются (есть ли шоурум/машины), и часы; (2) постоянная вывеска «LamaLux» (иначе видео не пройдёт); (3) телефон +34 613 856 675, сайт lamalux.es; (4) кто выступает владельцем аккаунта; (5) записать видео на месте; (6) счёт/квитанция на Flander S.L., если пойдёт как SAB.
- Оценка: если по этому адресу уже есть профиль одной из лавандерий Flander, второй профиль на тот же адрес — риск отклонения; сначала проверить, какие профили уже есть.
- Оценка: подтверждённый в Search Console сайт может дать мгновенную верификацию — сделать GSC до GBP.

### Gaps
- Точные названия подходящих категорий (вроде поставщика оборудования для прачечных) не подтверждены: Google не публикует полный список, проверять в интерфейсе GBP.
- Правило о нескольких бизнесах по одному адресу не извлекал.

## B7. Core Web Vitals, схема, быстрые проверки локальных страниц

### Takeaway
Цели по Google: LCP ≤ 2,5 с, INP ≤ 200 мс, CLS ≤ 0,1 на 75-м перцентиле. Локальные страницы технически аккуратны: самоканоника на `https://lamalux.es/…`, `lang="es"`, `index,follow`, JSON-LD без ошибок парсинга, внешних скриптов нет. Product-разметка без `offers/review/aggregateRating` не даст product snippet. FAQ rich results Google сняла с выдачи в мае 2026. Lighthouse по указанию координатора не запускал.

### Cited Findings
- CWV: LCP «within 2.5 seconds», INP ≤ 200 мс, CLS ≤ 0,1; оценивать 75-й перцентиль отдельно для mobile/desktop; полевые инструменты CrUX, PageSpeed Insights, Search Console, web-vitals JS; лабораторные Chrome DevTools и Lighthouse (INP не измеряет, использует TBT) — [web.dev: Web Vitals](https://web.dev/articles/vitals)
- Rich Results Test (https://search.google.com/test/rich-results), URL Inspection, Rich result status reports; JSON-LD рекомендуется как самый простой формат — [Google: Intro to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data); Schema Markup Validator — [validator.schema.org](https://validator.schema.org/)
- Product snippets: «require either `review` or `aggregateRating` or `offers`» — [Google: Product snippet](https://developers.google.com/search/docs/appearance/structured-data/product-snippet)
- FAQ rich result: «This feature will no longer appear in Google Search starting May 7, 2026»; документацию сняли 15.06.2026 — [Google: FAQPage (журнал изменений)](https://developers.google.com/search/docs/appearance/structured-data/faqpage)
- Проверка 11 страниц на http://localhost:8812 (python http.server, поэтому без security/cache-заголовков): у всех один `<link rel="canonical">` с абсолютным https://lamalux.es/…; hreflang нет; `<meta name="robots" content="index,follow">`; title 21–66 символов; description 79–150 (короче всех `/sobre-lamalux/` — 79); JSON-LD: Organization+WebSite+FAQPage (главная), BreadcrumbList+Product+FAQPage (модель), Article (гид), AboutPage (о компании) — все парсятся; Product `LX13-W` без `offers` — собственная проверка
- Вес главной: HTML ≈ 64 КБ, CSS одним файлом ≈ 184 КБ (несжатый; файл пересобирался во время проверки), JS 61 + 12 КБ, шрифт 88 КБ (preload), постер hero 88 КБ (preload, fetchpriority=high), видео hero 3,2 МБ (мобильная версия 0,7 МБ) — собственная проверка `site/`
- В `site/` 402 файла, 59 МБ; самый тяжёлый — каталог PDF ES 10 МБ (лимит Cloudflare 25 MiB на файл); sitemap 241 URL; robots.txt разрешает всё, кроме /404/, явно пускает GPTBot, ClaudeBot, PerplexityBot и др., указывает sitemap — собственная проверка

### Inferences
- Оценка: главный риск LCP — постер hero и 184 КБ CSS в блокирующем режиме; на Cloudflare сжатие (brotli/gzip) включено по умолчанию для текста, после деплоя проверить в PageSpeed Insights.
- Оценка: у нового B2B-сайта с низким трафиком полевых данных CrUX долго не будет; полагаться на PageSpeed (лаб) и отправлять web-vitals в GA4 после настройки согласия.
- Оценка: для Product можно добавить `offers` только с реальной ценой (правило проекта «без выдуманных цен»), так что ждать rich snippets товара не стоит; FAQPage оставить не вредно (может читаться другими системами), но выигрыша в Google не будет.
- Оценка: после деплоя прогнать 3–5 страниц через Rich Results Test (Breadcrumb, Article, Organization) и URL Inspection.

### Gaps
- Реальные CWV не измерены (Lighthouse запрещён в этой сессии, сайт не опубликован).

## B8. hreflang для будущих EN/FR

### Takeaway
Сейчас hreflang не нужен (одна языковая версия). При запуске EN/FR: подпапки `/en/`, `/fr/`, на каждой странице полный набор взаимных ссылок (включая саму себя) с абсолютными URL, плюс `x-default` (оценка: на ES). Одновременно поменять EN-строки redirects.csv на EN-цели и снять 302 с `/en/`.

### Cited Findings
- Три равноценных способа: `<link rel="alternate" hreflang>` в head, HTTP-заголовки, sitemap (`xhtml:link`) — [Google: Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions)
- «Each language version must list itself as well as all other language versions», без обратных ссылок теги игнорируются; URL полностью квалифицированные — [там же](https://developers.google.com/search/docs/specialty/international/localized-versions)
- `x-default` — для пользователей, чей язык не совпал; коды ISO 639-1 (+ опционально ISO 3166-1 Alpha 2), регион без языка недопустим — [там же](https://developers.google.com/search/docs/specialty/international/localized-versions)
- Google не определяет язык по hreflang или `lang`, а своими алгоритмами — [там же](https://developers.google.com/search/docs/specialty/international/localized-versions)
- Старый сайт уже использовал `hreflang="es"` / `hreflang="en"` между ES и EN-страницами семейств — [https://lamalux.es/prod/lavadora/](https://lamalux.es/prod/lavadora/)

### Inferences
- Оценка: значения `es`, `en`, `fr` (без регионов), так как аудитория EN/FR — не одна страна; `x-default` → ES-страница. Генератору проще ставить ссылки в `<head>` через `write_page`, sitemap не трогать.
- Оценка: каждая EN/FR-страница должна быть настоящим переводом, иначе Google сочтёт её дублем.

### Gaps
- Структура URL будущей EN-версии не определена (переведённые slug-и или одинаковые).

## B9. European Accessibility Act: касается ли LamaLux

### Takeaway
В Испании EAA перенесён Законом 11/2023. Он распространяется на «servicios de comercio electrónico», оказываемые потребителям, а микропредприятия, оказывающие услуги, освобождены. Сайт LamaLux — B2B без онлайн-оформления заказа (цена через квиз/WhatsApp), поэтому, по моей оценке, под обязательные требования не подпадает. Базовую доступность всё равно стоит соблюдать.

### Cited Findings
- Ley 11/2023, art. 2.2: «Las disposiciones de este título se aplican a los siguientes servicios que se presten a los consumidores: … f) Servicios de comercio electrónico» — [BOE-A-2023-11022](https://www.boe.es/buscar/act.php?id=BOE-A-2023-11022)
- Ley 11/2023, art. 3.3: «Las microempresas que presten servicios estarán exentas de cumplir los requisitos de accesibilidad y cualquier obligación relativa al cumplimiento de dichos requisitos» — [BOE-A-2023-11022](https://www.boe.es/buscar/act.php?id=BOE-A-2023-11022)
- Срок эффективного применения директивы — 28.06.2025 (преамбула закона) — [BOE-A-2023-11022](https://www.boe.es/buscar/act.php?id=BOE-A-2023-11022)

### Inferences
- Оценка: обязательства включаются, только если сайт начнёт продавать онлайн потребителям (корзина/оплата/договор на сайте). Квиз-заявка B2B — не «contrato de consumo».
- Оценка: как хорошая практика (и для конверсии) — контраст, alt у картинок, фокус с клавиатуры, подписи у полей квиза; при желании — короткая «Declaración de accesibilidad».

### Gaps
- Определения «consumidor», «servicio de comercio electrónico» и «microempresa» в тексте закона/директивы не извлёк (EUR-Lex не отдал текст). Размер Flander S.L. (штат, оборот) неизвестен.

## B10. WhatsApp Business: приложение или API для заявок

### Takeaway
Для старта достаточно бесплатного WhatsApp Business app на +34 613 856 675 (на него уже ведут все `wa.me`-ссылки). API (Cloud API через партнёра) нужен для автоматизации и CRM. С 01.10.2026 Meta снова берёт плату за сервисные сообщения сверх 1000 в месяц на номер. Режим coexistence позволяет держать один номер одновременно в приложении и в API.

### Cited Findings
- Платформа: оплата за доставленное сообщение с 01.07.2025; категории marketing, utility, authentication, service (+ Meta Business Agent с 01.07.2026); с 01.10.2026 сервисные сообщения снова платные, бесплатно 1000 в месяц на номер; utility в открытом окне тоже платные с 01.10.2026; окно Free Entry Point после клика по рекламе Click-to-WhatsApp — до 7 дней без оплаты — [Meta: WhatsApp pricing](https://developers.facebook.com/docs/whatsapp/pricing)
- Coexistence: тот же номер в Business app (версия ≥ 2.24.17) и в Cloud API через партнёра; пропускная способность 20 сообщений/с; групповые чаты не синхронизируются, рассылки (broadcast lists) отключаются, исчезающие сообщения выключаются; история за ~6 месяцев синхронизируется в течение 24 ч; «messages sent by the business via the WhatsApp Business app will continue to be free» — [Meta: Onboarding business app users](https://developers.facebook.com/docs/whatsapp/embedded-signup/custom-flows/onboarding-business-app-users)
- Сайт: одна точка `wa.me/34613856675` в `site/js/data.js`; форма-квиз открывает WhatsApp или почту с готовым текстом — собственная проверка `site/js/data.js` и `site/politica-de-privacidad/index.html` (на живом lamalux.es этой страницы пока нет)

### Inferences
- Оценка: этап 1 — Business app: профиль компании (адрес, часы, сайт, каталог), ярлыки «nuevo lead / presupuesto enviado», быстрые ответы, приветствие и сообщение «fuera de horario». Этап 2 (когда будет CRM/вебхук) — Cloud API через партнёра в режиме coexistence, чтобы менеджеры продолжали писать из приложения.
- Оценка: для B2B-заявок объём сервисных сообщений вряд ли превысит 1000 в месяц, основная статья расходов будет marketing-шаблоны (если они понадобятся).
- Оценка: использование WhatsApp как канала заявок отразить в Política de privacidad (Meta как получатель, передача в США).

### Gaps
- Официальное сравнение «Business app vs Platform» (количество устройств, автоматизация) на сайте Meta не прочитано: business.whatsapp.com перенаправляет на whatsappbusiness.com, страницу не открывал.
