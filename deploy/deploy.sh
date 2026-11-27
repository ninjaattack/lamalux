#!/usr/bin/env bash
# Выкладка сайта: сборка, проверка, rsync папки site/ на сервер, конфиг nginx, перезагрузка nginx.
#   ./deploy/deploy.sh
# Адрес сервера и ключ в deploy/server.env (SERVER_IP=..., SSH_KEY=...). Первичная настройка: deploy/setup_server.sh.
set -euo pipefail
cd "$(dirname "$0")/.."
source deploy/server.env
KEY="${SSH_KEY/#\~/$HOME}"
SSH=(ssh -i "$KEY" -o StrictHostKeyChecking=accept-new "root@$SERVER_IP")

# Python с Pillow: после обновления Homebrew `python3` может оказаться новым и без пакетов (19.11.2026)
PY=""
for p in .venv/bin/python python3 /usr/local/bin/python3 /usr/local/bin/python3.13 /Library/Frameworks/Python.framework/Versions/3.13/bin/python3; do
  if command -v "$p" >/dev/null 2>&1 && "$p" -c 'import PIL' 2>/dev/null; then PY="$p"; break; fi
done
[ -n "$PY" ] || { echo "Нет Python с Pillow (pip install pillow)"; exit 1; }
"$PY" -I src/build_site.py
# языковые версии /en/ /ca/ /eu/ /gl/ из памяти переводов work/i18n/tm (нужен beautifulsoup4: окружение .venv проекта)
if [ -x .venv/bin/python ] && .venv/bin/python -c 'import bs4' 2>/dev/null; then .venv/bin/python -I tools/i18n.py apply; else echo "Нет .venv с beautifulsoup4: языковые версии не собраны"; exit 1; fi
"$PY" -I tools/check_site.py

rsync -az --delete --exclude '_redirects' --exclude '_headers' --exclude '.DS_Store' \
  -e "ssh -i $KEY -o StrictHostKeyChecking=accept-new" site/ "root@$SERVER_IP:/var/www/lamalux/site/"
scp -i "$KEY" -o StrictHostKeyChecking=accept-new deploy/nginx-lamalux.conf "root@$SERVER_IP:/etc/nginx/sites-available/lamalux"
# приём заявок: сохраняет каждую на сервере (/var/lib/lamalux-leads/leads.jsonl) и шлёт письмо
"${SSH[@]}" 'mkdir -p /opt/lamalux /etc/lamalux'
scp -i "$KEY" -o StrictHostKeyChecking=accept-new deploy/lead_server.py "root@$SERVER_IP:/opt/lamalux/lead_server.py"
scp -i "$KEY" -o StrictHostKeyChecking=accept-new deploy/lamalux-leads.service "root@$SERVER_IP:/etc/systemd/system/lamalux-leads.service"
"${SSH[@]}" 'systemctl daemon-reload && systemctl enable lamalux-leads >/dev/null 2>&1; systemctl restart lamalux-leads && ln -sf /etc/nginx/sites-available/lamalux /etc/nginx/sites-enabled/lamalux && nginx -t && systemctl reload nginx'
echo "OK: сайт выложен на $SERVER_IP"
