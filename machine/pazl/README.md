# LamaLux — база прачечных самообслуживания Испании

Сборщик базы для рассылок/звонков LamaLux (Flander). Что готово и чего ждём — `docs/Отчёт_LamaLux_27.11.pdf`,
план — `ПЛАН.md`, черновики текстов — `офферы/офферы_черновик.md`.

Уже собрано (если в архиве есть папка data/): `data/база.csv` — все целевые прачечные, `data/llamadas.csv` —
таблица менеджера, `data/сводка.txt` — цифры. В них телефоны и почты владельцев — не пересылать дальше.

## Запуск
Python 3.10+, внешних библиотек нет; только `overture` нужен duckdb в `.venv` проекта:
```
python3 -m venv .venv
.venv/bin/pip install --require-hashes -r requirements.txt        # Mac/Linux
.venv\Scripts\pip install --require-hashes -r requirements.txt    # Windows
```
Ниже `python` = `python3` на Mac; для `overture` — `.venv/bin/python` (Windows: `.venv\Scripts\python`).
```
.venv/bin/python collect.py overture         # Overture Maps, бесплатно, ~10 мин (38 квадратов, продолжает после обрыва)
python collect.py osm                        # OpenStreetMap, бесплатно, ~1 мин
python collect.py sites                      # почты/Instagram с сайтов тех, у кого почты нет (кэш data/sites.json)
python collect.py build                      # → data/база.csv (целевые), data/база_все.csv, data/сводка.txt
python collect.py google --max-requests 50   # по желанию: Google Places, нужен GOOGLE_MAPS_KEY в .env (платно)
python -m unittest discover -s tests         # тесты (overture-тесты — тоже системным Python, duckdb им не нужен)
```

## Письма, звонки, CRM — `outreach.py` (подробно — в шапке файла)
`plan` / `preview` (письма файлами в data/outbox, ничего не шлёт) / `send --yes` (нужны SMTP_* в .env) /
`inbox` (ответы, «baja», недоставленные → CRM; входящие только читает, не помечает прочитанными) /
`calls` (data/llamadas.csv — таблица менеджера на испанском: звонки + WhatsApp-ссылка wa.me с готовым текстом,
колонки estado/nota) / `import data/llamadas.csv` (что менеджер отметил → CRM) / `mark <key|почта|телефон> <событие>` /
`ref <код>` (чей код из ссылки ?r= на сайте — «клиент из нашего канала») / `tickets` (заявки бота → data/заявки.csv).
CRM — data/crm.json. Шаблоны — `офферы/шаблоны/*.txt`: письма (первая строка Subject) и wa_*.txt; подстановки
{firmante} {telefono} {web} {enlace} (ссылка на сайт с кодом лида ?r=…&c=e|w).

## WhatsApp-бот по ремонтам — `wa_bot/`
Диалог (поломка / страховой случай / человек → заявка R-ГГГГММДД-NNN в data/tickets.jsonl) + вебхук WhatsApp
Cloud API с проверкой подписи. Запуск — `python -m wa_bot.server` после того, как будет номер LamaLux и ключи
Meta (WA_TOKEN, WA_PHONE_ID, WA_APP_SECRET, WA_VERIFY_TOKEN в .env) и HTTPS-адрес. Бот только отвечает
написавшим сам — шаблоны и согласие для этого не нужны. Каждая заявка — письмо менеджеру (TICKETS_TO в .env).

## Справки
`docs/аналог_руспрофиля.md` (пункт 1 Толи), `docs/франшиза.md` (второй этап).

## Колонки базы
segment — заход для оффера: «независимая: место/доход, рассрочка», «замена Primus (La Colada)»,
«франчайзи другой сети». kind: self (самообслуживание — только они в база.csv), unknown (лавандерия без
метки), dry (химчистка), own (своя LamaLux), other (не прачечная, напр. DIA). mobile — испанский мобильный
(6/7). note «общий номер сети (N точек)» — центральный номер франшизы, а не владелец. province — по индексу
(первые 2 цифры), без индекса — по ближайшей точке. crm_stage / crm_last / crm_note — пустые, под CRM-таблицу.

## Источники и честность данных
- Overture Maps (выпуск 2026-11-18.0) — основа: ~8,4 тыс. мест, телефоны у большинства. Данные агрегатора
  (Meta/Microsoft и др.) — бывают закрытые точки и устаревшие номера.
- OpenStreetMap — добавка (~1,4 тыс., контакты редко).
- Google Places — не обязателен; официальный API, не парсинг страниц.
- `data/` и `.env` не в git: телефоны владельцев (часто autónomos) — персональные данные.
- Сети в `base/segments.py` — по частым названиям; какие точки «La Colada» на Primus — уточнить у LamaLux.
