---
name: project-audit-2026-12-02
description: Ce que l'audit du 02/12/2026 a établi sur le fond du projet (au-delà des corrections) et qui doit peser sur la suite
metadata:
  type: project
  modified: 2026-12-02
---

Rapport complet : `audit/AUDIT-2026-12-02.md`. Ce qui doit rester en tête d'une
session à l'autre (tout est **calculé sur modèle**, rien n'est mesuré) :

- **Le plan écrit ne tient pas dans le temps restant.** ≈ 130 à 150 h de travail
  de Thomas restent prévues ; avant les révisions des écrits (hypothèse :
  mi-mars) il en reste 50 à 130 selon le rythme. Il faut **resserrer**, pas
  « rattraper ».
- **Le modèle de Thiele-Small n'est pas nécessaire à l'optimisation du filtre.**
  Sur des charges plus riches que le modèle (bobine à pertes, fluage), l'ajustement
  converge, se dit faux lui-même (critères en échec), rend des paramètres faux de
  20 à 140 % avec des incertitudes annoncées de 0,2 à 1 %, et une Z(f) à 3-5 %
  dans la bande utile — alors que **l'interpolation directe des points mesurés
  fait 1 %**. L'acte 2 vaut pour la physique (f_b prédit contre f_b mesuré),
  pas comme entrée obligée de l'acte 3.
- **Le gain de l'optimisation est modeste et plat** sur la charge synthétique
  (terme de somme 4,60 → 3,74 dB, trente designs à moins de 1 %), et l'optimum
  pousse C1 vers le bas de la grille. La fonction de coût optimise la somme
  **électrique** : les réponses acoustiques des haut-parleurs (un médium dont la
  résonance est au raccord) n'y sont pas.
- **Le satellite énergie ne tient plus** : modèle physique contesté (ampli à
  rails fixes), écart non mesurable au wattmètre de prise, et le montage voie
  par voie supprime la différence de canaux qui le fondait.
- **Les groupes C et D du livret sont à réécrire** (montage voie par voie,
  matériel absent des listes, niveau fort borné par les condensateurs et le
  micro, pas par les selfs).
- **Étude d'amélioration du 02/12/2026** (`audit/ETUDE-AMELIORATION-2026-12.md`),
  cadrée par Thomas (angle modifiable si justifié ; 50 à 90 h d'ici mi-mars ;
  priorités « fini à temps » et « vraiment le mien »). Sur le modèle : **adapter
  les valeurs du filtre plafonne à 3,6 dB d'écart de forme** (l'optimum retire le
  condensateur) ; **corriger la charge par un circuit bouchon donne 0,7 dB mais
  27 % de rendement**. Recommandation : scénario B, « que coûte la fidélité ? »,
  mesures à petit signal à la carte son, calcul de quarante lignes écrit par
  Thomas, porte du projet après Z(f) (bosse du catalogue > 5 dB ?). **Ne pas
  appliquer avant que Thomas ait choisi** ; ne jamais lui faire recopier un code.
- **Part personnelle** : rien du « noyau réécrit seul » n'est commencé ni planifié.
  Les Attendus 2027 font de l'« appropriation » un critère et demandent les
  listings des programmes « développés par le candidat ».
