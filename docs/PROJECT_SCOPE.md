# Cahier des charges MarketPulse

Statut : en attente de validation par l'intervenant (09/12/2026)

## Équipe

- Dépôt : https://github.com/kharishan/final-projet-git-linux-python-g03-t10
- Groupe : IF3 groupe 10 (NHT)
- Référent : Harishan KONESWARAN (`kharishan`)
- Membres : Neil GHARBI TORCHOUNA (`Neilouuu`), Timéo BOLOMEY (`timeo-B`), Thomas LIOTIER (pseudo à ajouter)

## Question financière

Sur la dernière année, est-ce que BNP Paribas et Société Générale ont fait mieux ou moins bien que le CAC 40 ?

Les deux sont des grandes banques françaises du CAC 40, donc même secteur et même marché. BNP est plus diversifiée, la Société Générale a souvent été plus volatile, donc c'est intéressant de voir comment elles se comportent face à l'indice. Le projet s'adresse à quelqu'un qui veut comparer rapidement les deux banques au marché français.

## Actifs

| Rôle | Actif | Ticker Yahoo | Cotation | Lien avec l'indice |
|---|---|---|---|---|
| Indice | CAC 40 | `^FCHI` | Euronext Paris | indice de référence |
| Instrument A | BNP Paribas | `BNP.PA` | Euronext Paris | membre du CAC 40 |
| Instrument B | Société Générale | `GLE.PA` | Euronext Paris | membre du CAC 40 |

Source : Yahoo Finance avec la librairie `yfinance`, accessible sans compte. Pour les tests on utilise des fichiers d'exemple dans `data/sample/`, qui ne sont pas présentés comme des données live.

## Données

- Période : 1 an, la même pour les trois séries
- Fréquence : journalière
- Champs gardés : date, ticker, open, high, low, close, adj_close, volume
- Prix utilisé pour les calculs : `adj_close`, parce que les banques versent de gros dividendes. Le CAC 40 n'existe qu'en indice de prix, on le signale comme limite.
- Jours non cotés : les trois actifs sont sur Euronext Paris donc ont le même calendrier. On aligne quand même les séries sur leurs dates communes et on enlève une date si elle manque dans une des séries, sans interpoler.
- Si une série est vide ou si Yahoo ne répond pas, l'appli affiche un message au lieu du graphique.

## Indicateurs et graphiques

- rendements journaliers
- performance cumulée sur la période
- courbes en base 100
- écart de performance BNP vs CAC 40 et GLE vs CAC 40

Volatilité ou drawdown seulement s'il reste du temps.

## Dashboard

Une seule page :

- en haut : titre, source, période, fréquence
- un sélecteur de période (1M, 3M, 6M, 1A)
- le graphique des trois courbes en base 100
- en dessous, la performance de chaque actif et l'écart à l'indice
- un message si des données manquent

## Backlog

Suivi dans les [Issues GitHub](https://github.com/kharishan/final-projet-git-linux-python-g03-t10/issues).

| Issue | Sujet | Dev | Review |
|---|---|---|---|
| #1 | Fondations du repo et CI | Harishan | Neil |
| #2 | Données d'exemple pour les tests | Thomas | Harishan |
| #3 | Récupération Yahoo Finance | Neil | Timéo |
| #4 | Alignement des dates | Timéo | Thomas |
| #5 | Calculs (rendements, base 100, écarts) | Harishan | Neil |
| #6 | Dashboard Dash | Thomas | Timéo |
| #7 | Gestion des erreurs dans le dashboard | Neil | Thomas |
| #8 | Version finale et tag v1.0.0 | Timéo | Harishan |

## Lancement et tests

Voir le README : `bash scripts/setup.sh` puis `bash scripts/check.sh`. La commande pour lancer le dashboard sera ajoutée avec l'Issue #6.

## Risques et exclusions

- Yahoo Finance peut être indisponible ou changer son format : on garde les données d'exemple et des tests sans réseau.
- Pas de Bloomberg live, pas de déploiement, pas de Docker.
