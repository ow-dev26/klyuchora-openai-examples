#!/bin/sh
PROMPT="${1:-Привет}"
curl https://klyuchora.ru/v1/chat/completions \
  -H "Authorization: Bearer $KLYUCHORA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"model\":\"$KLYUCHORA_MODEL\",\"messages\":[{\"role\":\"user\",\"content\":\"$PROMPT\"}],\"max_tokens\":200}"
