#!/usr/bin/env bash
# Crée l'environnement virtuel et installe les dépendances.
set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo "Environnement prêt. Activez-le avec : source .venv/bin/activate"
