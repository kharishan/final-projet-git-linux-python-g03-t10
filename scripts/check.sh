#!/usr/bin/env bash
# Lance les mêmes vérifications que la CI, sans accès réseau.
set -euo pipefail

cd "$(dirname "$0")/.."

echo "== ruff check =="
ruff check .

echo "== ruff format --check =="
ruff format --check .

echo "== pytest =="
pytest -q
