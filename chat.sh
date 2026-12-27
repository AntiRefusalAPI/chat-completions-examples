#!/usr/bin/env bash
# One request charged to account credit. Keep the key out of curl's arguments.
set -euo pipefail
: "${ANTI_REFUSAL_API_KEY:?Set ANTI_REFUSAL_API_KEY first.}"
printf 'Authorization: Bearer %s\n' "$ANTI_REFUSAL_API_KEY" |
  curl -q --silent --show-error --fail-with-body --max-time 60 \
    --header @- --header 'Content-Type: application/json' \
    --data '{"model":"deepseek-v4.1-flash-uncensored","messages":[{"role":"user","content":"Reply with OK."}],"max_tokens":64,"stream":false}' \
    https://api.antirefusal.com/v1/chat/completions
