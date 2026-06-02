#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

mkdir -p raw models outputs/asr outputs/claude outputs/imports wiki

if ! command -v docker >/dev/null 2>&1; then
  echo "Docker is not installed or not available in this WSL environment." >&2
  echo "Install Docker Desktop on Windows, enable WSL integration, then rerun this script." >&2
  exit 1
fi

if docker compose version >/dev/null 2>&1; then
  COMPOSE=(docker compose)
elif command -v docker-compose >/dev/null 2>&1; then
  COMPOSE=(docker-compose)
else
  echo "Docker Compose is not available. Install Docker Desktop with Compose support." >&2
  exit 1
fi

"${COMPOSE[@]}" build n_medical

cat <<'EOF'
n_medical Docker environment is ready.

Enter the environment:
  docker compose run --rm n_medical bash

Put local large files here before processing:
  raw/                 course videos, PDFs, data, scripts
  models/              local Whisper models, for example models/faster-whisper-medium/
  outputs/asr/         generated transcripts
EOF
