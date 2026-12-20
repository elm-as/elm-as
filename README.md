<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img src="./assets/hero-dark.svg" alt="Elmas Tresor Oulobo, Data Scientist risque bancaire" width="100%" />
</picture>

<p>
  <a href="https://elmas.solutions"><img src="https://img.shields.io/badge/Portfolio-elmas.solutions-0B1220?style=flat-square&logo=vercel&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/elmas-dev"><img src="https://img.shields.io/badge/LinkedIn-elmas--dev-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:elmastresoroulobo@gmail.com"><img src="https://img.shields.io/badge/Email-me_contacter-1C1B19?style=flat-square&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://github.com/elm-as/DataScience"><img src="https://img.shields.io/badge/Hub-68_%C3%A9tudes-B4441F?style=flat-square&logo=github&logoColor=white" alt="DataScience Hub" /></a>
</p>

</div>

Je construis des modèles de **risque de crédit, de risque de marché et de lutte anti-blanchiment** avec le niveau de preuve qu'attend une équipe de validation : découpage hors-temps, calibration, backtests réglementaires et limites écrites. Basé à Abidjan, ouvert au remote.

**Postes visés :** modélisation PD / LGD / ECL IFRS 9 · validation de modèles · risque de marché et stress tests · data science conformité (LCB-FT, fraude).

## Trois études de référence

<table>
<tr>
<td width="33%" valign="top">
<a href="https://github.com/elm-as/CRDPD"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/card-crdpd-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/card-crdpd-light.svg" />
  <img src="./assets/card-crdpd-dark.svg" alt="CRDPD risque de crédit" width="100%" />
</picture></a>
</td>
<td width="33%" valign="top">
<a href="https://github.com/elm-as/MRVAR"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/card-mrvar-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/card-mrvar-light.svg" />
  <img src="./assets/card-mrvar-dark.svg" alt="MRVAR risque de marché" width="100%" />
</picture></a>
</td>
<td width="33%" valign="top">
<a href="https://github.com/elm-as/BSSTE"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/card-bsste-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/card-bsste-light.svg" />
  <img src="./assets/card-bsste-dark.svg" alt="BSSTE stress test" width="100%" />
</picture></a>
</td>
</tr>
</table>

## Comment je travaille

1. **Auditer les données** avant tout modèle : doublons, codes manquants, colonnes qui trahissent la cible.
2. **Valider comme en production** : hors-temps, par client, par groupe. Le test doit ressembler à l'usage.
3. **Opposer un modèle lisible au modèle performant** et chiffrer l'écart, pour que le choix se discute.
4. **Écrire les limites** : ce que le modèle ne sait pas faire est dans le README, pas caché.

Chaque étude vient avec son protocole anti-fuite, ses tests `pytest`, un notebook exécuté et une commande unique pour tout relancer sur données publiques.

## Le DataScience Hub

<a href="https://github.com/elm-as/DataScience">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hub-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hub-light.svg" />
  <img src="./assets/hub-dark.svg" alt="DataScience Hub : 68 systèmes en 9 domaines" width="100%" />
</picture>
</a>

<a href="https://github.com/elm-as/DataScience#catalogue-par-domaine">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/latest-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/latest-light.svg" />
  <img src="./assets/latest-dark.svg" alt="Cinq nouvelles études : OBSYN, CRVAN, HHPWR, NWSPP, EUSTX" width="100%" />
</picture>
</a>

<details>
<summary><b>Une sélection hors banque</b></summary>
<br>

| Domaine | Étude | Ce qu'elle montre |
|---|---|---|
| LCB-FT | **[AMLGM](https://github.com/elm-as/AMLGM)** · 5 M de virements | **−88 %** de fausses alertes à détection égale face aux règles à seuil |
| Crédit | **[LGDIF](https://github.com/elm-as/LGDIF)** · LGD, 5 627 prêts | ZOIB **MAE 0,065** hors-temps · ECL **+77 %** en scénario sévère |
| Fraude | **[PCCF](https://github.com/elm-as/PCCF)** · 1 M de transactions | **0,953 ROC-AUC** · rang **#26** (top 2 %) Kaggle |
| Santé | **[HREOP](https://github.com/elm-as/HREOP)** · réadmissions, 130 hôpitaux | **+4,42 M$** de pénalités évitées sur le top 15 % |
| Validation | **[HARSM](https://github.com/elm-as/HARSM)** · activité, 30 personnes | **99,2 % → 95,4 %** dès qu'on teste sur des personnes inédites |
| Data Eng. | **[USGEQ](https://github.com/elm-as/USGEQ)** · séismes 2024, DuckDB + dbt | 155 899 événements · **3 716** non-séismes écartés |
| Assurance | **[CRVAN](https://github.com/elm-as/CRVAN)** · ciblage caravane, CoIL 2000 | **119** assurés sur 800, au niveau du gagnant (121), intervalles bootstrap |
| Stat. publique | **[EUSTX](https://github.com/elm-as/EUSTX)** · chômage Eurostat, DuckDB + dbt | UE27 reconstruite à **0,028 pt** près depuis les 27 pays |

</details>

## Aussi en production

| | | |
|---|---|---|
| **[OpenStats](https://github.com/elm-as/OpenStats)** | Logiciel d'analyse statistique et économétrique 100 % local, exécutable Windows | `Python` `DuckDB` `SciPy` |
| **[Daloa Market](https://play.google.com/store/apps/details?id=com.daloamarket.app)** | Marketplace mobile sur Google Play, paiement sous séquestre | `TypeScript` `React` `PostgreSQL` |
| **[LSFB Live](https://github.com/elm-as/lsfb-live)** | Langue des signes en temps réel, sur des signeurs jamais vus : 81 % sur 30 signes, 52 % sur 250, confiance calibrée | `PyTorch` `MediaPipe` |

**Outils :** Python · pandas · statsmodels · scikit-learn · LightGBM · PyTorch · SciPy · DuckDB · dbt · SQL · TypeScript  
**Formation :** Licence Modélisation Statistique (UJLoG, Daloa) · Master Data Science & IA (UFHB & Université Rennes 2)
