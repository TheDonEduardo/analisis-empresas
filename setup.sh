#!/usr/bin/env bash
# Instala el entorno: ai-hedge-fund (submódulo) + dependencias de los scripts.
set -euo pipefail
cd "$(dirname "$0")"
git submodule update --init --recursive
command -v uv >/dev/null || pip install --user uv
uv venv --python 3.11 .venv 2>/dev/null || uv venv .venv
uv pip install --python .venv/bin/python -e ./vendor/ai-hedge-fund -r requirements.txt
[ -f .env ] || cp .env.example .env
echo "Listo. Activa con: source .venv/bin/activate  (edita .env con tus claves)"
