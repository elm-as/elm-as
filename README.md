<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" width="100%" alt="Elmas Tresor Oulobo, data scientist en risque bancaire, Abidjan, ouvert au remote. Graphique : 4 683 jours de gains et pertes d'un portefeuille simulé sur prix réels, de 2008 à 2025, avec la VaR 99 % et ses 61 dépassements.">
</picture>

Je construis des modèles de risque de crédit, de marché et de lutte contre le blanchiment. Je les teste comme le ferait une équipe de validation : données jamais vues, calibration, backtests réglementaires et limites écrites noir sur blanc.

**[Portfolio](https://elmas.solutions)** · **[LinkedIn](https://www.linkedin.com/in/elmas-dev)** · **[E-mail](mailto:elmastresoroulobo@gmail.com)**

## Études de risque

| Étude | Ce qu'elle montre |
|:--|:--|
| **[CRDPD](https://github.com/elm-as/CRDPD)**<br>Crédit, IFRS 9 | **Que coûte un score de crédit lisible ?**<br>4 points de Gini face à LightGBM (0,518 contre 0,558), sur 307 511 dossiers. |
| **[LGDIF](https://github.com/elm-as/LGDIF)**<br>Recouvrement | **Combien perd-on quand un client fait défaut ?**<br>Tout, dans un cas sur trois. Le modèle prévoit la part perdue à 0,065 près en moyenne, sur une année jamais vue. |
| **[MRVAR](https://github.com/elm-as/MRVAR)**<br>Marché, Bâle | **Peut-on réduire le capital sans perdre en sécurité ?**<br>Oui : 10 % de moins que la simulation historique, et aucun jour en zone rouge. |
| **[BSSTE](https://github.com/elm-as/BSSTE)**<br>Stress test | **Les comptes de SVB annonçaient-ils sa chute ?**<br>Oui : avec des taux à +300 pb, son ratio Tier 1 tombe à −0,81 %, un trimestre avant la faillite. |
| **[AMLGM](https://github.com/elm-as/AMLGM)**<br>Blanchiment | **Peut-on alerter sans noyer la conformité ?**<br>Oui : 88 % de fausses alertes en moins que des règles à seuil, en repérant 65 % des virements suspects (données simulées). |

Ces études font partie du **[DataScience Hub](https://github.com/elm-as/DataScience)** : 68 projets sur données publiques, de la banque à la santé et à l'énergie, chacun dans son dépôt.

## Logiciels

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/elm-as/OpenStats"><img src="./assets/openstats.png" width="100%" alt="Rapport d'analyse rédigé par OpenStats"></a>
      <p><b><a href="https://github.com/elm-as/OpenStats">OpenStats</a></b><br>Analyse statistique et économétrie sous Windows. Tout reste sur l'ordinateur, le rapport s'exporte en PDF ou Word.</p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/elm-as/lsfb-live"><img src="./assets/lsfb-live.png" width="100%" alt="Studio des signes : un personnage 3D signe le mot famille"></a>
      <p><b><a href="https://github.com/elm-as/lsfb-live">LSFB Live</a></b><br>Langue des signes reconnue par webcam, sans carte graphique : 81 % de réussite sur 30 signes, 52 % sur 250.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://play.google.com/store/apps/details?id=com.daloamarket.app"><img src="./assets/daloamarket.png" width="100%" alt="Trois écrans de l'application Daloa Market"></a>
      <p><b><a href="https://play.google.com/store/apps/details?id=com.daloamarket.app">Daloa Market</a></b><br>Achat et vente entre habitants de Daloa, avec paiement sous séquestre. En ligne sur Google Play.</p>
    </td>
    <td width="50%" valign="top">
      <a href="https://nerdsbattle.netlify.app"><img src="./assets/nerdsbattle.png" width="100%" alt="Trois écrans de NerdsBattle : cours, accueil et duel"></a>
      <p><b><a href="https://nerdsbattle.netlify.app">NerdsBattle</a></b><br>Révisions du BAC ivoirien en duels de cinq questions, avec les cours et la correction. Jouable en ligne.</p>
    </td>
  </tr>
</table>

Et pour comprendre la machine jusqu'au bout : **[Hydrogen](https://github.com/elm-as/Hydrogen)**, un système d'exploitation écrit à partir de zéro, avec son bureau, ses fenêtres et DOOM.

## Parcours

- **Formation :** licence Modélisation statistique (UJLoG, Daloa), puis master Data Science et IA (UFHB et Université Rennes 2).
- **Outils :** Python, SQL, DuckDB, dbt, scikit-learn, LightGBM, PyTorch, statsmodels, TypeScript, React, PostgreSQL.
