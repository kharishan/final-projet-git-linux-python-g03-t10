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

## Sources de données

- **Yahoo Finance**, via `yfinance` : un an de cotations journalières, récupérées au lancement du dashboard. Pas de clé d'API.
- **`data/sample/`** : jeu d'exemple versionné, utilisé uniquement par les tests. Ce ne sont pas des données live et le dashboard ne s'en sert pas.

## Limites connues

- **Dépendance à Yahoo Finance.** Aucune garantie de service : si Yahoo ne répond pas ou change son format, le dashboard affiche un message d'erreur à la place du graphique. Il n'y a pas de repli automatique sur les données d'exemple.
- **Le CAC 40 est un indice de prix**, sans dividendes réinvestis, alors qu'on utilise le cours ajusté des dividendes pour les deux banques. La comparaison avantage donc un peu BNP et Société Générale.
- **Les dates sont alignées sur les trois séries** : une journée où l'un des trois actifs n'a pas de cours est retirée, sans interpolation.
- Les versions des dépendances ne sont pas figées dans `requirements.txt`.
