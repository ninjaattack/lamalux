# Search Console: промпт для Claude в браузере

Домен `lamalux.online` (DNS в GoDaddy), сервер Fornex. Запускать, когда сайт открывается
по `https://lamalux.online/` и отдаёт `https://lamalux.online/sitemap.xml` (собирается сам: `python3 -I src/build_site.py`,
адрес берётся из `CONFIG["SITE_URL"]` в `src/build_site.py`).

Что нужно от тебя до запуска промпта:
- войти в Google в Chrome под аккаунтом, которому нужен доступ к Search Console (Claude не вводит пароли);
- быть залогиненным в GoDaddy (там DNS домена): Search Console умеет сам добавить TXT-запись через кнопку GoDaddy.

---

## Промпт (скопировать в Claude в Chrome целиком)

Помоги подключить сайт https://lamalux.online/ к Google Search Console. Я уже вошёл в свой Google-аккаунт. Пароли и коды
подтверждения не вводи: если они понадобятся, остановись и скажи мне.

1. Открой https://search.google.com/search-console и добавь ресурс типа **«Домен»** для `lamalux.online`
   (не «Префикс URL»).
2. Google покажет способ подтверждения. Если есть кнопка автоматического подтверждения через GoDaddy, используй её
   (я уже вошёл в GoDaddy). Если её нет, скопируй TXT-запись `google-site-verification=...` и добавь её в GoDaddy:
   https://dcc.godaddy.com/control/portfolio/lamalux.online/settings?tab=dns → Add New Record → TXT, имя `@`, TTL 1 час.
   Существующие записи не трогай. Если GoDaddy попросит пароль или код, остановись и скажи мне.
3. Нажми «Подтвердить». Если не прошло, подожди 5 минут и попробуй ещё раз (DNS обновляется не сразу).
4. В ресурсе открой **Файлы Sitemap**, добавь `https://lamalux.online/sitemap.xml` и отправь. Проверь, что статус «Успешно»
   и число найденных URL около 143. Пришли мне статус и число.
5. Открой **Проверка URL** и по очереди проверь эти адреса. Для каждого нажми «Запросить индексирование»:
   - https://lamalux.online/
   - https://lamalux.online/maquinas/
   - https://lamalux.online/maquinas/lavadoras-industriales/
   - https://lamalux.online/maquinas/secadoras-industriales/
   - https://lamalux.online/sectores/
   - https://lamalux.online/sectores/lavanderia-autoservicio/
   - https://lamalux.online/sectores/hoteles/
   - https://lamalux.online/franquicia/
   - https://lamalux.online/guias/
   - https://lamalux.online/zonas/
   Если Google напишет, что дневной лимит исчерпан, остановись и скажи, на каком адресе.
6. В **Настройки → Пользователи и разрешения** ничего не меняй.
7. В конце пришли короткий отчёт: ресурс подтверждён (да/нет), статус sitemap и число URL, какие адреса отправлены
   на индексирование, какие ошибки видел.

---

## Потом (через 3–7 дней)

- **Страницы → Индексирование:** сколько в индексе, причины исключения. Страницы с `noindex` (часть городов и «ниша × город») в индексе быть не должны, это нормально.
- **Bing Webmaster Tools:** https://www.bing.com/webmasters → «Импорт из Google Search Console». Это перенесёт сайт и sitemap в один клик (нужен вход в Microsoft).
- **Удаление старых адресов** не нужно: 301 и 410 уже настроены в `site/_redirects` и `deploy/nginx-lamalux.conf`.
