# MarketPulse — Banques françaises vs CAC 40

Projet final du cours Python · Git · Linux (ESILV, IF3 — Groupe 10, équipe NHT).

MarketPulse acquiert, analyse et compare **deux actions bancaires françaises** à **leur indice de référence**, sur la même période d'un an, et affiche les résultats dans un dashboard Dash.

| Rôle | Nom | Ticker Yahoo Finance |
|---|---|---|
| Benchmark | CAC 40 | `^FCHI` |
| Instrument A | BNP Paribas | `BNP.PA` |
| Instrument B | Société Générale | `GLE.PA` |

Cahier des charges complet : [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).

## État d'avancement

| Jalon | Contenu | Statut |
|---|---|---|
| M0 | Spécifications, backlog | en cours de validation |
| M1 | Fondations : arborescence, scripts, CI | en cours (Issue #1) |
| M2 | Données et analytics | à faire |
| M3 | Dashboard Dash | à faire |
| M4 | Intégration, release | à faire |

## Installation (Linux / Codespaces)

Prérequis : Python 3.12 ou plus récent, `git`, `bash`.

```bash
git clone https://github.com/kharishan/final-projet-git-linux-python-g03-t10.git
cd final-projet-git-linux-python-g03-t10
bash scripts/setup.sh
source .venv/bin/activate
```

## Vérifications

```bash
bash scripts/check.sh
```

Lance `ruff check .`, `ruff format --check .` et `pytest -q`. Aucun accès réseau n'est nécessaire : les tests utilisent des données locales.

## Architecture

```text
.
├── README.md
├── requirements.txt
├── pyproject.toml           configuration ruff et pytest
├── docs/PROJECT_SCOPE.md    cahier des charges initial
├── data/sample/             données exemples hors ligne (non LIVE)
├── src/
│   ├── config.py            univers : indice et deux instruments
│   ├── data/                acquisition et normalisation
│   ├── analytics/           rendements, base 100, comparaisons
│   └── app/                 dashboard Dash
├── tests/                   tests pytest déterministes
├── scripts/                 setup.sh, check.sh
└── .github/workflows/ci.yml lint + tests à chaque PR
```

## Workflow Git de l'équipe

Issue → branche `feature/issue-<n>-<sujet>` depuis `main` à jour → commits → Pull Request (`Closes #n`) → revue par un autre membre → CI verte → merge.

Aucun push direct sur `main`.

## Source des données et limites connues

- Données LIVE : Yahoo Finance via `yfinance`, sans credentials.
- Les fichiers de `data/sample/` sont des **données exemples pour les tests**, pas des données LIVE.
- Les actions sont comparées en cours ajusté (dividendes inclus) alors que le CAC 40 (`^FCHI`) est un indice de prix : la comparaison avantage légèrement les actions.
- Bloomberg n'est pas utilisé en LIVE.
