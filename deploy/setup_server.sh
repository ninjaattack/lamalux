#!/usr/bin/env bash
# Первичная настройка сервера (Ubuntu/Debian) под сайт LamaLux: nginx, сертификат Let's Encrypt, автообновления.
# Запускается один раз, когда DNS домена уже смотрит на сервер:
#   ssh -i ~/.ssh/lamalux_fornex root@IP 'bash -s' -- lamalux.online < deploy/setup_server.sh
# Потом сайт выкладывает deploy/deploy.sh. Скрипт можно запускать повторно.
# Сервер может быть общим: чужие сайты nginx не трогаем, файрвол включаем, только если на сервере нет других служб.
set -euo pipefail
HOST="${1:?укажи домен, например lamalux.online}"
export DEBIAN_FRONTEND=noninteractive

apt-get update -q
apt-get install -y -q nginx certbot rsync unattended-upgrades

# файрвол: если ufw уже включён, просто открываем веб-порты; если выключен, включаем только на чистом сервере
if command -v ufw >/dev/null && ufw status | grep -q "Status: active"; then
  ufw allow 'Nginx Full' || { ufw allow 80/tcp; ufw allow 443/tcp; }
else
  OTHER=$(ss -tlnH | awk '{print $4}' | grep -vE '(^127\.|^\[::1\]|:22$|:80$|:443$|:53$)' || true)
  if [ -z "$OTHER" ]; then
    apt-get install -y -q ufw
    ufw allow OpenSSH; ufw allow 'Nginx Full'; ufw --force enable
  else
    echo "ufw не включаю: на сервере есть другие службы: $OTHER"
  fi
fi

mkdir -p /var/www/lamalux/site /var/www/acme
# стандартную заглушку nginx убираем только если других сайтов нет
if [ "$(ls /etc/nginx/sites-enabled | grep -v -e '^default$' -e '^lamalux$' | wc -l)" -eq 0 ]; then
  rm -f /etc/nginx/sites-enabled/default
fi

if [ ! -f "/etc/letsencrypt/live/$HOST/fullchain.pem" ]; then
  # временный конфиг только на 80 порту, чтобы Let's Encrypt проверил домен
  cat > /etc/nginx/sites-available/lamalux <<EOF
server {
    listen 80;
    listen [::]:80;
    server_name $HOST www.$HOST;
    location ^~ /.well-known/acme-challenge/ { root /var/www/acme; }
    location / { return 404; }
}
EOF
  ln -sf /etc/nginx/sites-available/lamalux /etc/nginx/sites-enabled/lamalux
  nginx -t && systemctl reload nginx
  certbot certonly --webroot -w /var/www/acme -d "$HOST" -d "www.$HOST" \
    --agree-tos --register-unsafely-without-email --non-interactive \
    --deploy-hook "systemctl reload nginx"
fi

systemctl enable --now nginx
systemctl enable --now certbot.timer 2>/dev/null || true
echo "OK: сервер готов, сертификат для $HOST есть. Дальше: deploy/deploy.sh"
