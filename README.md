<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img src="./assets/hero-dark.svg" alt="Elmas Tresor Oulobo, Data Scientist risque bancaire" width="100%" />
</picture>

<a href="https://elmas.solutions">
  <img src="https://readme-typing-svg.demolab.com?font=IBM+Plex+Mono&weight=600&size=18&duration=3200&pause=1100&color=38BDF8&center=true&vCenter=true&width=820&lines=Data+Scientist+%3A+risque+de+cr%C3%A9dit%2C+march%C3%A9+et+LCB-FT;PD+%2F+LGD+%2F+ECL+IFRS+9+%E2%80%A2+VaR+%2F+ES+B%C3%A2le+%E2%80%A2+stress+tests;Mod%C3%A8les+valid%C3%A9s+hors-temps%2C+sans+fuite%2C+limites+%C3%A9crites" alt="Typing SVG" />
</a>

<p>
  <a href="https://elmas.solutions"><img src="https://img.shields.io/badge/Portfolio-elmas.solutions-0F1419?style=for-the-badge&logo=vercel&logoColor=white&labelColor=161B22" alt="Portfolio" /></a>&nbsp;
  <a href="https://www.linkedin.com/in/elmas-dev"><img src="https://img.shields.io/badge/LinkedIn-elmas--dev-0077B5?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=161B22" alt="LinkedIn" /></a>&nbsp;
  <a href="mailto:elmastresoroulobo@gmail.com"><img src="https://img.shields.io/badge/Email-me_contacter-0F5132?style=for-the-badge&logo=gmail&logoColor=white&labelColor=161B22" alt="Email" /></a>
</p>

</div>

---

## À propos

**Data Scientist spécialisé en risque bancaire.** Je construis des modèles de risque de crédit, de risque de marché et de lutte anti-blanchiment, avec le niveau de preuve qu'attend une équipe de validation : découpage hors-temps, calibration, backtests réglementaires et limites écrites.

Basé en Côte d'Ivoire (Abidjan / Daloa), ouvert au remote.

<table>
<tr>
<td width="50%" valign="top">

**Postes visés**
- Modélisation risque de crédit (PD, LGD, ECL IFRS 9)
- Validation de modèles / risque de modèle
- Risque de marché et stress tests
- Data science conformité (LCB-FT, fraude)

</td>
<td width="50%" valign="top">

**Ma méthode**
- Aucune donnée du futur dans l'entraînement, test dédié
- Challenger explicable face au modèle performant
- Tests réglementaires : Kupiec, Christoffersen, feux Bâle, PSI
- Pipeline relançable en une commande sur données publiques

</td>
</tr>
</table>

**Formation :** Licence Modélisation Statistique (UJLoG, Daloa) · Master Data Science & IA (UFHB & Université Rennes 2)

---

## Risque bancaire : trois études de référence

### [CRDPD](https://github.com/elm-as/CRDPD) · Risque de crédit, PD et IFRS 9
Chaîne complète d'un prêteur de détail sur **307 511 dossiers réels** (Home Credit, 17 M de lignes d'historique).
- Scorecard WoE lisible par un comité de crédit (**Gini 0,52**, PSI 0,0002) face à un challenger LightGBM calibré (**Gini 0,56**)
- Staging IFRS 9 : les prêts en Stage 2 font défaut **2,3 fois** plus souvent qu'en Stage 1
- ECL à maturité : le staging augmente les provisions de **+12,5 %**, puis capital IRB détail

`statsmodels` `LightGBM` `WoE / IV` `IFRS 9` `Bâle IRB`

### [MRVAR](https://github.com/elm-as/MRVAR) · Risque de marché, VaR / ES et backtesting Bâle
Cinq moteurs VaR 99 % / ES 97,5 % sur un portefeuille multi-actifs de 100 M$, **22 ans de prix**, prévision strictement hors-échantillon sur **4 683 jours** (2008 à 2025, crises comprises).
- Tests de couverture Kupiec et Christoffersen, feux tricolores Bâle 2.5, test Z2 d'Acerbi-Székely sur l'ES
- La simulation historique pondérée (BRW) est la seule à ne **jamais passer en zone rouge**
- Elle demande **10 % de capital en moins** qu'une simulation historique simple

`GARCH` `VaR / ES` `FRTB` `Bâle 2.5`

### [BSSTE](https://github.com/elm-as/BSSTE) · Stress test et alerte précoce de faillite
Supervision macro-prudentielle sur les **Call Reports FDIC** et **588 faillites bancaires** américaines.
- Alerte de faillite à 8 trimestres : **0,86 ROC-AUC** hors-temps (entraîné sur 2008 à 2014, testé sur 2015 à 2024)
- Choc de taux +300 pb sur le bilan (IRRBB) : **574 Md$** de pertes latentes pour le secteur fin 2022
- Le même choc ramène le Tier 1 de SVB à **-0,8 %** : la banque est insolvable, comme en mars 2023
- VAR(4) et fonctions de réponse pour relier hausse des Fed Funds et vague de faillites

`FDIC` `FRED` `VAR / IRF` `CAMELS` `IRRBB`

---

## Autres études du Hub

| Domaine | Étude | Résultat clé |
|---|---|---|
| LCB-FT | **[AMLGM](https://github.com/elm-as/AMLGM)** · circuits de blanchiment dans 5 M de virements | **-88 %** de fausses alertes à détection égale face aux règles à seuil |
| Crédit | **[LGDIF](https://github.com/elm-as/LGDIF)** · perte en cas de défaut (LGD), 5 627 prêts LendingClub | ZOIB **MAE 0,065** hors-temps · ECL **+77 %** en scénario sévère |
| Crédit | **[CCARP](https://github.com/elm-as/CCARP)** · octroi de carte de crédit, 438k dossiers | **0,9267 AUC** · seuil fixé sur le profit : **2,94 M€** |
| Fraude | **[PCCF](https://github.com/elm-as/PCCF)** · fraude carte, 1 M de transactions | **0,95331 ROC-AUC** · rang **#26** (top 2 %) Kaggle |
| Santé | **[HREOP](https://github.com/elm-as/HREOP)** · réadmissions à 30 jours, 130 hôpitaux | **+4,42 M$** de pénalités évitées en ciblant le top 15 % |
| Data Engineering | **[USGEQ](https://github.com/elm-as/USGEQ)** · ETL du catalogue mondial des séismes (DuckDB + dbt), 155 899 événements | Limite d'API contournée par fenêtres mensuelles · **3 716** non-séismes écartés |
| Validation | **[HARSM](https://github.com/elm-as/HARSM)** · reconnaissance d'activité, 30 personnes | **99,2 % → 95,4 %** : le score honnête est celui sur des personnes inédites |

<sub>Les 63 études sont réunies dans le **[DataScience Hub](https://github.com/elm-as/DataScience)**, rangées en neuf domaines (banque, marchés, assurance, santé, industrie, environnement, client, data engineering, data science sur entrepôts), chacune avec son protocole anti-fuite, ses tests et son notebook.</sub>

---

## Je sais aussi livrer

Un modèle n'a de valeur que s'il tourne. Ces projets montrent que je peux aller jusqu'à la production.

| Projet | Ce que c'est | Stack |
|---|---|---|
| **[OpenStats](https://github.com/elm-as/OpenStats)** | Logiciel d'analyse statistique et économétrique 100 % local, exécutable Windows | `Python` `DuckDB` `SciPy` |
| **[Daloa Market](https://play.google.com/store/apps/details?id=com.daloamarket.app)** | Marketplace mobile en production sur Google Play, paiement sous séquestre | `TypeScript` `React` `PostgreSQL` |
| **[LSFB Live](https://github.com/elm-as/lsfb-live)** | Langue des signes en temps réel, 81,1 % Top-1 sur des signeurs jamais vus | `PyTorch` `MediaPipe` |

<sub>Aussi : [elmas.solutions](https://elmas.solutions), mon portfolio (React, Three.js).</sub>

---

## Outils

<div align="center">

<img src="https://skillicons.dev/icons?i=py,sklearn,pytorch,postgres,ts,react,docker,linux,git&perline=9" alt="Outils" />

<sub>Python · pandas · statsmodels · scikit-learn · LightGBM · PyTorch · SciPy · DuckDB · SQL · TypeScript</sub>

</div>

---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img src="./assets/footer-dark.svg" alt="Elmas Tresor Oulobo" width="100%" />
</picture>

</div>
