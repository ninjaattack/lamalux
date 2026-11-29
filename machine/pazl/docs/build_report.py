"""Отчёт LamaLux на 1 лист A4 → docs/Отчёт_LamaLux_27.11.pdf (HTML → PDF через Edge headless).
Цифры — из последней сборки базы (collect.py build / outreach.py plan / calls), 27.11.2026."""
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = os.path.join(HERE, "Отчёт_LamaLux_27.11.pdf")

ROWS = [
    # (пункт задачи, оценка, что умеет, чего ждём)
    ("1. Аналог Руспрофиля", "9", "Проверено: eInforma / Axesor / Infocif дают только компании. Владельцы прачечных — "
     "autónomos (ИП), их там нет; в нашей базе юрлиц 0,9%. Подписка не нужна, источник — карты.", "—"),
    ("2а. База с карт", "9", "<b>5&nbsp;356</b> прачечных самообслуживания по всей Испании — из открытых карт "
     "(Overture и OpenStreetMap; это вместо Google, бесплатно) и сайтов прачечных: <b>3&nbsp;224</b> своих телефона "
     "(2&nbsp;676 мобильных), <b>1&nbsp;475</b> своих почт. Общие номера сетей и химчистки отделены.",
     "Google Maps — по желанию: нужен платный ключ"),
    ("2б. Email-рассылка", "9", "3 сегмента: независимые (2 письма), La Colada с Primus, франчайзи. 20 писем в день, "
     "пауза между письмами, отписка «baja», учёт ответов / отписок / недоставленных. В очереди 1&nbsp;386 адресов.",
     "почтовый ящик LamaLux под канал"),
    ("2в. WhatsApp", "8", "Для каждого мобильного — ссылка с готовым текстом: открывается чат, менеджер нажимает "
     "«отправить». Без массовой автоотправки — за неё WhatsApp банит номер.", "подпись, телефон, сайт"),
    ("3. WA-бот ремонтов", "9", "Поломка / страховой случай / «позвать человека» → заявка с номером → письмо "
     "менеджеру (фото — в чате клиента). Отвечает только написавшим — по правилам WhatsApp.",
     "номер WhatsApp Business, доступ Meta, сервер"),
    ("4. Оффер маленьким", "9", "Тексты на испанском: «больше машин на той же площади», рассрочка без банка, 3 года "
     "гарантии, склад и быстрая поставка; 3B («bonito, barato, bueno») — в письме для La Colada. Письма, WhatsApp, "
     "шпаргалка звонка.", "одобрение текстов и цифр"),
    ("Франшиза", "6", "Записка: кому продавать (кто хочет открыть), где искать, что нужно от LamaLux.",
     "условия франшизы (2&#8209;й&nbsp;этап)"),
    ("CRM («ремка»)", "8", "Таблица для Карлоса на испанском: телефон, WhatsApp, карта, статус и заметка → обратно в CRM. "
     "Этапы: письмо → ответ → звонок → интерес → сделка.", "—"),
    ("«Клиент из нашего канала»", "8", "В каждой ссылке на сайт — короткая метка лида; по метке находится прачечная.",
     "отдельные тел./почта; lamalux.online сохраняет метку из ссылки"),
]

CSS = """
@page { size: A4; margin: 11mm 12mm; }
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 9.2pt; color: #1d1d1f; line-height: 1.33; margin: 0; }
h1 { font-size: 15pt; margin: 0 0 2px; }
.sub { color: #555; font-size: 8.6pt; margin-bottom: 8px; }
.total { display: inline-block; background: #1F2A26; color: #fff; border-radius: 4px; padding: 1px 7px; font-weight: 600; }
h2 { font-size: 10.5pt; margin: 10px 0 4px; padding-bottom: 2px; border-bottom: 1.5px solid #1F2A26; }
table { border-collapse: collapse; width: 100%; font-size: 8.6pt; }
td, th { border: 1px solid #d5d5d5; padding: 3px 5px; text-align: left; vertical-align: top; }
th { background: #1F2A26; color: #fff; font-weight: 600; }
td.n { text-align: center; font-weight: 700; width: 34px; }
td.p { width: 118px; font-weight: 600; }
td.w { width: 132px; color: #6b4b00; }
ul { margin: 2px 0 0 0; padding-left: 15px; } li { margin: 1px 0; }
.cols { display: flex; gap: 12px; } .cols > div { flex: 1; }
.foot { margin-top: 8px; font-size: 7.8pt; color: #666; }
"""


def build_html() -> str:
    rows = "".join(f"<tr><td class='p'>{p}</td><td class='n'>{n}</td><td>{d}</td><td class='w'>{w}</td></tr>"
                   for p, n, d, w in ROWS)
    avg = f"{sum(int(n) for _, n, _, _ in ROWS) / len(ROWS):.1f}".replace(".", ",")   # итог считаем, не пишем руками
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>LamaLux × Pazl — рассылки и бот: что готово</h1>
<div class="sub">27.11.2026 · задача от 26.11 (чат, голосовые, созвон) · код и инструкция: архив lamalux.zip, README.md ·
62 автотеста + ревью кода отдельным агентом · ничего никому не отправлялось · итог <span class="total">{avg} / 10</span>
— всё, что не 10, ждёт данных от LamaLux. Почта, WhatsApp и бот проверены на тестовых подделках; на живом ящике и
номере — после подключения.</div>

<h2>Оценка по пунктам задачи</h2>
<table><tr><th>Пункт</th><th>Оценка</th><th>Что умеет</th><th>Чего ждём</th></tr>{rows}</table>

<div class="cols">
<div><h2>Как запускаем, когда придут данные</h2><ul>
<li>Почта: вписать в настройки доступ к ящику, подпись, телефон и сайт → пробный просмотр писем глазами → отправка 20 в день → ответы разбираются раз в день.</li>
<li>Таблицу звонков — в Google Таблицы Карлосу; его отметки раз в день — обратно в CRM.</li>
<li>WA-бот: номер, доступ Meta, адрес сервера с https → запуск → тестовая заявка.</li>
<li>Метку лида из ссылки — сохранять в аналитике lamalux.online.</li>
</ul></div>
<div><h2>Ждём от LamaLux</h2><ul>
<li>Отдельные телефон и почта под наш канал (+ доступ к ящику).</li>
<li>Кто подписывает письма (Карлос?), решение по домену .online / .es.</li>
<li>Одобрение текстов; можно ли писать «на 15–20% дешевле Primus».</li>
<li>Номер WhatsApp Business и кому слать заявки.</li>
<li>Наши финансовые условия — письменно в чате.</li>
</ul></div>
</div>

<h2>Риски — сказать до запуска</h2><ul>
<li>Испания (закон LSSI, ст. 21): реклама по email без согласия запрещена; штрафы AEPD обычно до 30&nbsp;000&nbsp;€, бывали и 52&nbsp;000&nbsp;€ — пишем мало и персонально, с ящика LamaLux, отписка в каждом письме; решение и риск — за отправителем.</li>
<li>WhatsApp: массовые сообщения незнакомым → бан номера; поэтому только отправка менеджером в 1 клик и ответы тем, кто написал.</li>
<li>Данные с открытых карт: часть точек может быть закрыта, номера — устаревшие. Телефоны владельцев — персональные данные: только у нас и LamaLux.</li>
</ul>
<div class="foot">Справки: docs/аналог_руспрофиля.md · docs/франшиза.md · офферы/ (тексты ES) · ПЛАН.md · README.md</div>
</body></html>"""


def main() -> None:
    html_path = os.path.join(HERE, "_report.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(build_html())
    prof = tempfile.mkdtemp(prefix="edgepdf_")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={prof}", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT}", "file:///" + html_path.replace("\\", "/")], check=True, timeout=120,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(html_path)
    print(OUT)


if __name__ == "__main__":
    main()
