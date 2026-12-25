# MarketPulse : BNP Paribas et Société Générale vs CAC 40

Projet final Python / Git / Linux, ESILV IF3 groupe 10 (NHT).

L'appli récupère un an de cours de BNP Paribas, Société Générale et du CAC 40, les compare (rendements, base 100, écart à l'indice) et affiche le tout dans un dashboard Dash.

| Rôle | Actif | Ticker Yahoo |
|---|---|---|
| Indice | CAC 40 | `^FCHI` |
| Instrument A | BNP Paribas | `BNP.PA` |
| Instrument B | Société Générale | `GLE.PA` |

Le cahier des charges est dans [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).

## Installation

```bash
git clone https://github.com/kharishan/final-projet-git-linux-python-g03-t10.git
cd final-projet-git-linux-python-g03-t10
bash scripts/setup.sh
source .venv/bin/activate
```

## Lancer le dashboard

```bash
python -m src.app.dashboard
```

Puis ouvrir http://127.0.0.1:8050. Si Yahoo Finance ne répond pas ou si une série est vide, l'appli affiche un message à la place du graphique.

## Tests

```bash
bash scripts/check.sh
```

Lance ruff et pytest. Les tests n'ont pas besoin d'internet.

## Organisation du code

- `src/config.py` : les trois actifs suivis
- `src/data` : récupération et nettoyage des données
- `src/analytics` : calculs
- `src/app` : dashboard
- `tests/` : tests pytest
- `data/sample/` : données d'exemple pour les tests (pas des données live)

## Workflow

Une Issue, une branche `feature/issue-<n>-...`, une PR relue par quelqu'un d'autre, puis merge quand la CI est verte.

## Données et limites

Les données viennent de Yahoo Finance via `yfinance`. On utilise le cours ajusté des dividendes pour les actions, alors que le CAC 40 est un indice de prix (sans dividendes), ce qui avantage un peu les deux banques dans la comparaison.
