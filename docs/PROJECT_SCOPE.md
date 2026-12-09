# MarketPulse — Cahier des charges initial (PROJECT_SCOPE)

> Statut : **brouillon M0 — en attente de validation par l'intervenant**
> Dernière mise à jour : 09/12/2026

## 1. Équipe

| Membre | GitHub | Rôle principal |
|---|---|---|
| KONESWARAN Harishan | `kharishan` | Référent, fondations, analytics |
| GHARBI TORCHOUNA Neil | `Neilouuu` | Acquisition des données, gestion d'erreurs |
| BOLOMEY Timéo | `timeo-B` | Alignement des séries, release |
| LIOTIER Thomas | à compléter | Fixtures de test, dashboard Dash |

- Groupe : IF3 — Groupe 10 (équipe NHT)
- Dépôt : https://github.com/kharishan/final-projet-git-linux-python-g03-t10
- Le référent n'est pas le développeur unique : chaque Issue a un développeur et un reviewer distincts (voir section 7).

## 2. Question financière et public visé

**Question :** sur les douze derniers mois, les deux grandes banques françaises cotées ont-elles fait mieux ou moins bien que le marché actions français, et laquelle a été la plus exposée aux mouvements du marché ?

**Public :** étudiants et analystes junior qui veulent comparer rapidement deux actions bancaires à leur indice de référence.

**Pourquoi ces actifs :** BNP Paribas et Société Générale sont deux banques systémiques françaises, toutes deux membres du CAC 40. Elles partagent le même secteur et la même place de cotation, mais pas le même profil : BNP est plus diversifiée, Société Générale historiquement plus volatile. La comparaison face au CAC 40 isole donc l'effet « secteur bancaire » et l'effet « profil propre de chaque banque ».

## 3. Univers

| Rôle | Nom | Ticker canonique | Ticker Yahoo Finance | Identifiant Bloomberg (référence) | Place de cotation | Lien avec l'indice |
|---|---|---|---|---|---|---|
| Benchmark | CAC 40 | `CAC40` | `^FCHI` | `CAC Index` | Euronext Paris | Indice de référence |
| Instrument A | BNP Paribas | `BNP` | `BNP.PA` | `BNP FP Equity` | Euronext Paris | Membre du CAC 40 |
| Instrument B | Société Générale | `GLE` | `GLE.PA` | `GLE FP Equity` | Euronext Paris | Membre du CAC 40 |

- **Source principale :** Yahoo Finance via la bibliothèque `yfinance` (accès public, sans credentials).
- **Bloomberg :** non utilisé en LIVE ; les identifiants ne sont indiqués qu'à titre de correspondance.
- **Tests et CI :** jeux de données exemples hors ligne dans `data/sample/`, clairement identifiés comme **non LIVE**.
- APPLE/AAPL n'est pas utilisé (exclu par le cadrage).

## 4. Période, fréquence et données

- **Période :** un an glissant (cible : 252 séances environ), identique pour les trois séries.
- **Fréquence :** quotidienne (jours de bourse).
- **Champs retenus :** `date`, `ticker`, `open`, `high`, `low`, `close`, `adj_close`, `volume`.
- **Prix utilisé pour les calculs :** `adj_close` (cours ajusté des dividendes et opérations sur titres). Les deux banques versent des dividendes importants ; le cours brut sous-estimerait leur performance.
- **Hypothèse sur l'indice :** le CAC 40 (`^FCHI`) est un indice de prix, hors dividendes. La comparaison actions ajustées / indice de prix avantage légèrement les actions ; cette limite est affichée dans le dashboard et dans le README.
- **Volume de l'indice :** conservé s'il est fourni, mais jamais utilisé dans les analytics.

### Jours non cotés et valeurs manquantes

- Les trois séries cotent sur Euronext Paris et partagent donc le même calendrier (fériés Euronext inclus).
- Les séries sont tout de même **alignées sur l'intersection de leurs dates** (`align_series()`), pour ne jamais comparer des dates différentes.
- Une date absente d'une seule série est retirée des trois, et le nombre de dates retirées est affiché.
- Aucune interpolation des prix : on ne fabrique pas de données.
- Si une série est vide ou indisponible, l'application affiche un message explicite au lieu d'un graphique faux.

## 5. Indicateurs (KPI) et graphiques

**Obligatoires :**

- rendements quotidiens simples : `r_t = P_t / P_{t-1} - 1` ;
- performance cumulée sur la période : `P_fin / P_début - 1` ;
- courbes normalisées en base 100 (première date commune = 100) ;
- écart de performance de chaque instrument face au CAC 40 : `perf(instrument) - perf(CAC 40)`.

**Facultatifs (si le socle est terminé) :** volatilité annualisée, drawdown maximal, corrélation avec l'indice, bêta.

## 6. Dashboard Dash (description de la page)

```text
+--------------------------------------------------------------+
| MarketPulse — Banques françaises vs CAC 40                   |
| Source : Yahoo Finance | Période : JJ/MM/AAAA–JJ/MM/AAAA     |
| Fréquence : quotidienne | Unité : base 100                   |
+--------------------------------------------------------------+
| [Sélecteur de période : 1M | 3M | 6M | 1A]                   |
+--------------------------------------------------------------+
|  Graphique : 3 courbes base 100 (BNP, GLE, CAC 40)           |
+--------------------------------------------------------------+
| KPI BNP          | KPI GLE          | KPI CAC 40             |
| perf cumulée     | perf cumulée     | perf cumulée           |
| écart vs CAC 40  | écart vs CAC 40  | —                      |
+--------------------------------------------------------------+
| Messages : données incomplètes / dates retirées / limites    |
+--------------------------------------------------------------+
```

**Interaction minimale :** sélection de la période (le graphique et les KPI sont recalculés, base 100 repartant à 100 au début de la période choisie).

## 7. Backlog

Le backlog est suivi dans les [GitHub Issues](https://github.com/kharishan/final-projet-git-linux-python-g03-t10/issues). Chaque Issue précise objectif, critères d'acceptation, développeur et reviewer.

| Issue | Sujet | Jalon | Développeur | Reviewer |
|---|---|---|---|---|
| #1 | Fondations : arborescence, README, scope, CI | M0/M1 | Harishan | Neil |
| #2 | Fixtures hors ligne déterministes (3 séries) | M2 | Thomas | Harishan |
| #3 | Acquisition Yahoo Finance et normalisation | M2 | Neil | Timéo |
| #4 | Alignement des dates et valeurs manquantes | M2 | Timéo | Thomas |
| #5 | Analytics : rendements, base 100, écarts vs CAC 40 | M2 | Harishan | Neil |
| #6 | Dashboard Dash : courbes, KPI, sélecteur de période | M3 | Thomas | Timéo |
| #7 | Messages d'erreur et données indisponibles | M3 | Neil | Thomas |
| #8 | Release v1.0.0, tag et vérification sur clone propre | M4 | Timéo | Harishan |

Répartition proposée, à ajuster en équipe.

## 8. Lancement et tests

```bash
git clone https://github.com/kharishan/final-projet-git-linux-python-g03-t10.git
cd final-projet-git-linux-python-g03-t10
bash scripts/setup.sh        # crée .venv et installe les dépendances
source .venv/bin/activate
bash scripts/check.sh        # ruff + pytest, sans accès réseau
```

Le lancement du dashboard (`python -m src.app.dashboard`) sera documenté dans le README à la fin de l'Issue #6.

## 9. Risques, dépendances externes, exclusions

| Risque | Conséquence | Parade |
|---|---|---|
| Yahoo Finance indisponible ou modifié | Pas de données LIVE | Fixtures hors ligne, message explicite, tests sans réseau |
| Champs `yfinance` qui changent de nom | Normalisation cassée | Mapping centralisé dans `src/data`, test dédié |
| Indice de prix vs actions ajustées | Biais en faveur des actions | Hypothèse documentée et affichée |
| Dates manquantes sur une série | Comparaison faussée | Alignement sur dates communes, compteur de dates retirées |

**Exclusions explicites :** pas de Bloomberg LIVE, pas de déploiement en ligne, pas de Docker, pas de base de données, pas de conseil en investissement.
