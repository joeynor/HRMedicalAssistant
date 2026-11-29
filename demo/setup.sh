#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export MODEL="${MODEL:-qwen2.5:3b}"
# Persist the selection so subsequent offline compose commands use the same model.
printf 'MODEL=%s\n' "$MODEL" > .env
online=(docker compose -f docker-compose.yml -f compose.prepare.yml)
cleanup() { "${online[@]}" down --remove-orphans; }
trap cleanup EXIT
"${online[@]}" pull --policy always ollama
docker compose build --pull gateway
"${online[@]}" up -d --no-build ollama
for attempt in {1..60}; do
  if "${online[@]}" exec -T ollama ollama list >/dev/null 2>&1; then break; fi
  sleep 2
done
"${online[@]}" exec -T ollama ollama pull "$MODEL"
"${online[@]}" exec -T ollama ollama show "$MODEL" > model-manifest.txt
cleanup
trap - EXIT
docker compose up -d --pull never --no-build --wait --wait-timeout 300
curl --fail --silent http://127.0.0.1:8000/health
printf '\nPrepared. Open http://127.0.0.1:8000 and rehearse all three prompts before disconnecting.\n'
