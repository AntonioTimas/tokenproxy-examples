#!/usr/bin/env bash
# Подключение Anthropic Claude Code в России без VPN через TokenProxy
# Подробный гайд: https://tokenproxy.ru/claude-code

set -euo pipefail

if [ -z "${TOKENPROXY_API_KEY:-}" ]; then
  echo "Укажите ваш ключ: export TOKENPROXY_API_KEY='tp_live_...'"
  echo "Получить ключ можно в консоли: https://tokenproxy.ru/dashboard"
  exit 1
fi

export ANTHROPIC_BASE_URL="https://tokenproxy.ru/api"
export ANTHROPIC_AUTH_TOKEN="${TOKENPROXY_API_KEY}"
export ANTHROPIC_MODEL="${ANTHROPIC_MODEL:-anthropic/claude-sonnet-5.5}"

echo "Claude Code настроен на TokenProxy (${ANTHROPIC_BASE_URL}, модель: ${ANTHROPIC_MODEL})"
echo "Для постоянной работы добавьте эти 3 строки export в ~/.zshrc или ~/.bashrc"
exec claude "$@"
