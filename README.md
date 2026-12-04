<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img src="./assets/hero-dark.svg" alt="Elmas Tresor Oulobo, From Data to Systems" width="100%" />
</picture>

<a href="https://elmas.solutions">
  <img src="https://readme-typing-svg.demolab.com?font=IBM+Plex+Mono&weight=600&size=18&duration=3200&pause=1100&color=38BDF8&center=true&vCenter=true&width=820&lines=From+Data+to+Systems+-+Rigueur+architecturale+%26+logiciels+souverains;25+syst%C3%A8mes+Data+Science+valid%C3%A9s+hors-temps+et+sans+fuite;Risque+bancaire+%3A+B%C3%A2le%2C+IFRS+9%2C+stress+tests%2C+LCB-FT;Daloa+Market+(Google+Play)+%E2%80%A2+OpenStats+%E2%80%A2+LSFB+Live" alt="Typing SVG" />
</a>

<p>
  <a href="https://elmas.solutions"><img src="https://img.shields.io/badge/Portfolio-elmas.solutions-0F1419?style=for-the-badge&logo=vercel&logoColor=white&labelColor=161B22" alt="Portfolio" /></a>&nbsp;
  <a href="https://www.linkedin.com/in/elmas-dev"><img src="https://img.shields.io/badge/LinkedIn-elmas--dev-0077B5?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=161B22" alt="LinkedIn" /></a>&nbsp;
  <a href="mailto:elmastresoroulobo@gmail.com"><img src="https://img.shields.io/badge/Email-me_contacter-0F5132?style=for-the-badge&logo=gmail&logoColor=white&labelColor=161B22" alt="Email" /></a>
</p>

</div>

---

## À propos

Data scientist et développeur, basé en Côte d'Ivoire (Abidjan / Daloa), ouvert au remote. Je construis deux types de choses : des **études de données reproductibles**, surtout en risque bancaire et réglementaire, et des **produits logiciels utilisés en production**.

<table>
<tr>
<td width="50%" valign="top">

**Ce que je fais**
- Modèles de risque : faillites bancaires, VaR / ES, PD et IFRS 9, LGD, blanchiment
- Applications web et mobile, de la base de données au store
- Outils d'analyse statistique en local

</td>
<td width="50%" valign="top">

**Comment je travaille**
- Validation hors-temps et sans fuite avant de publier un chiffre
- Données publiques et pipeline relançable en une commande
- Limites écrites noir sur blanc dans chaque README

</td>
</tr>
</table>

**Formation :** Licence Modélisation Statistique (UJLoG, Daloa) · Master Data Science & IA (Université Rennes 2)

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pipeline-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/pipeline-light.svg" />
  <img src="./assets/pipeline-dark.svg" alt="Data Science, risque bancaire, produits en production" width="100%" />
</picture>

</div>

---

## Projets phares

<table>
<tr>
<td width="50%" valign="top">

### [DataScience Hub](https://github.com/elm-as/DataScience)
**25 études reproductibles** sur données publiques réelles : risque bancaire, fraude, santé, supply chain. Chaque dépôt a son protocole anti-fuite, ses tests et son dashboard.

`Python` `LightGBM` `PyTorch` `statsmodels`

</td>
<td width="50%" valign="top">

### [Daloa Market](https://play.google.com/store/apps/details?id=com.daloamarket.app)
Marketplace mobile **en production sur Google Play** : annonces, livraison au dernier kilomètre et paiement sous séquestre.

`TypeScript` `React` `PostgreSQL RLS` `Express`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [OpenStats](https://github.com/elm-as/OpenStats)
Logiciel d'analyse statistique et économétrique **100 % local**, livré en exécutable Windows. Aucune donnée ne quitte la machine.

`Python` `DuckDB` `SciPy` `PyInstaller`

</td>
<td width="50%" valign="top">

### [LSFB Live](https://github.com/elm-as/lsfb-live)
Reconnaissance de la langue des signes en temps réel : **81,1 % Top-1 / 95,8 % Top-5** sur 40 signeurs jamais vus pendant l'entraînement.

`PyTorch` `MediaPipe` `Python 3.12`

</td>
</tr>
</table>

<sub>Aussi : [Kova](https://github.com/elm-as/Kova), ATS et radar d'offres d'emploi · [elmas.solutions](https://elmas.solutions), mon portfolio (React, Three.js).</sub>

---

## Data Science : sélection

Les études les plus abouties du Hub. Chiffres mesurés hors-échantillon, sur une période postérieure à l'entraînement quand les données sont datées.

| Domaine | Étude | Question | Résultat clé |
|---|---|---|---|
| Banque | **[BSSTE](https://github.com/elm-as/BSSTE)** | Repérer les banques américaines qui vont faire faillite (FDIC, 588 faillites) | Z-Score **0,86 ROC-AUC** hors-temps 2015-2024 · un choc de +300 pb ramène le Tier 1 de SVB à **-0,8 %** |
| Banque | **[MRVAR](https://github.com/elm-as/MRVAR)** | Quel modèle de VaR / ES tient 18 ans de marché, crises comprises ? | Seule la HS pondérée (BRW) évite la zone rouge de Bâle, avec **-10 %** de capital |
| Banque | **[CRDPD](https://github.com/elm-as/CRDPD)** | Combien coûte un score crédit explicable, et que change IFRS 9 ? (307k dossiers) | Scorecard **Gini 0,52** vs LightGBM 0,56 · provisions **+12,5 %** avec le staging |
| Fraude | **[AMLGM](https://github.com/elm-as/AMLGM)** | Détecter des circuits de blanchiment dans 5 millions de virements | **-88 %** de fausses alertes à détection égale face aux règles à seuil |
| Fraude | **[PCCF](https://github.com/elm-as/PCCF)** | Fraude carte bancaire, 1 million de transactions (Kaggle S6E11) | **0,95331 ROC-AUC** · rang **#26** (top 2 %) |
| Crédit | **[CCARP](https://github.com/elm-as/CCARP)** | Accorder une carte de crédit en maximisant le profit (438k dossiers) | **0,9267 AUC** · seuil fixé sur le profit : **2,94 M€** |
| Santé | **[HREOP](https://github.com/elm-as/HREOP)** | Prévoir les réadmissions à 30 jours (130 hôpitaux US) | **+4,42 M$** de pénalités évitées en ciblant le top 15 % |

<sub>Les 18 autres études (dépôts, courbe des taux, LGD, distributeurs, énergie, climat...) sont dans le [Hub](https://github.com/elm-as/DataScience).</sub>

---

## Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=py,ts,rust,cpp,go,react,flutter,nodejs,postgres,supabase,pytorch,docker,linux,tailwind,vite,git&perline=8" alt="Tech Stack Icons" />

</div>

---

## Activité GitHub

<p align="center">
  <a href="https://streak-stats.demolab.com/">
    <img
      src="https://streak-stats.demolab.com/?user=elm-as&theme=dark&background=0D1117&border=30363D&ring=38BDF8&fire=10B981&currStreakNum=F8FAFC&sideNums=F8FAFC&currStreakLabel=38BDF8&sideLabels=94A3B8&dates=64748B&mode=daily&locale=fr&card_width=495"
      alt="GitHub Streak"
      width="49%"
    />
  </a>
  <img
    src="https://github-stats-extended.vercel.app/api/top-langs/?username=elm-as&layout=compact&card_width=420&theme=dark&hide_border=false&border_color=30363D&title_color=F8FAFC&text_color=C9D1D9&bg_color=0D1117&custom_title=Langages%20principaux"
    alt="Langages principaux"
    width="49%"
  />
</p>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img src="./assets/footer-dark.svg" alt="ElmasCore, From Data to Systems" width="100%" />
</picture>

</div>
