#!/usr/bin/env bash
# Записывает на сервер логин и ключ SMTP Brevo для писем о заявках и перезапускает службу заявок.
#   ./deploy/set_mail.sh
# Ключ вводится скрыто и сразу уходит на сервер в /etc/lamalux/leads.env (права 600). В этой папке он не сохраняется.
set -euo pipefail
cd "$(dirname "$0")/.."
source deploy/server.env
KEY="${SSH_KEY/#\~/$HOME}"
SMTP_USER="${SMTP_USER:-c32a4b001@smtp-brevo.com}"  # логин SMTP аккаунта Brevo (hello@pazl.ai), не секрет
read -r -s -p "SMTP key Brevo (не отображается): " SMTP_PASS; echo
[ -n "$SMTP_USER" ] && [ -n "$SMTP_PASS" ] || { echo "Пусто, ничего не меняю."; exit 1; }
printf 'SMTP_HOST=smtp-relay.brevo.com\nSMTP_PORT=587\nSMTP_USER=%s\nSMTP_PASS=%s\nMAIL_FROM=solicitudes@lamalux.online\nMAIL_TO=info@lamalux.com\n' \
  "$SMTP_USER" "$SMTP_PASS" | ssh -i "$KEY" "root@$SERVER_IP" \
  'umask 077; mkdir -p /etc/lamalux; cat > /etc/lamalux/leads.env; chmod 600 /etc/lamalux/leads.env; systemctl restart lamalux-leads; systemctl is-active lamalux-leads'
echo "OK: почта для заявок настроена."
