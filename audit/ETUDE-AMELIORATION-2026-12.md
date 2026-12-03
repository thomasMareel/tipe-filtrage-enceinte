# Étude — quoi modifier pour un meilleur TIPE

> Demandée par Thomas le 2 décembre 2026, après l'audit (`AUDIT-2026-12-02.md`).
> Cadre fixé par ses réponses du même jour : **l'angle peut bouger si c'est
> justifié** (même enceinte, mêmes mesures d'impédance) ; **50 à 90 h** d'ici
> mi-mars (2 h par semaine et les vacances) ; deux priorités : **fini à temps** et
> **vraiment le mien** ; projet **validé par les professeurs** le 18 novembre.
>
> **Tout chiffre de ce document est calculé sur une charge MODÉLISÉE.** Aucune
> mesure de l'enceinte n'existe. Chaque conclusion chiffrée est donc une
> *prédiction à vérifier*, et la section 5.6 dit quoi faire si la mesure la dément.

## Comment cette étude a été faite

Trois recherches indépendantes, puis un recoupement :

- **le jury** : Attendus pédagogiques 2026-2027, charte IA du SCEI, rapports de
  l'épreuve, programme officiel de la filière PT (section 1.2 et annexe A) ;
- **l'état de l'art** : ce que les ingénieurs font face à ce problème, avec les
  sources citables (section 3.5 et annexe B) ;
- **les chiffres** : onze stratégies de filtrage comparées sur la charge
  modélisée, avec tolérances et dérives (section 3).

Les nombres clés de la section 3 ont été obtenus **deux fois**, par deux
programmes écrits séparément, dont un de 40 lignes qui ne dépend pas du code du
dépôt. Ils concordent à la deuxième décimale.

---

## 0. L'essentiel en une page

**Le projet a un bon objet et une mauvaise taille.** L'enceinte, la mesure
d'impédance et le constat de départ (« le filtre de catalogue ne tient pas sur un
haut-parleur ») sont solides, et tes professeurs les ont validés. Ce qui pèche :
trop d'étapes, trop d'outillage qui n'est pas de toi, et une réponse — « optimiser
les valeurs du filtre » — dont l'étude montre qu'**elle ne résout pas le problème**.

**La découverte de l'étude** (sur le modèle) :

| Façon de faire tenir le filtre | Écart de forme à la cible | Bosse | Rendement électrique |
|---|---|---|---|
| Filtre de catalogue | 4,3 dB | +10,1 dB | 66 % |
| **Adapter le filtre** (meilleures valeurs normalisées) | **3,6 dB** | +4,6 dB | 82 % |
| **Corriger la charge** (un circuit bouchon), puis filtre recalculé | **0,7 dB** | +0,5 dB | **27 %** |
| Filtre actif, avant l'ampli | 0 | 0 | aucune perte passive |

Adapter le filtre ne suffit pas : quelles que soient ses valeurs, un filtre LC
d'ordre 2 reste à 3,6 dB de sa cible sur cette charge, et l'optimisation finit par
*retirer le condensateur*. Corriger la charge marche, mais **les trois quarts de
la puissance partent en chaleur** dans le réseau de correction. Entre les deux, il
existe un compromis réglable. C'est une vraie question de **sobriété** — le thème
de l'année — et elle n'était pas dans le projet.

**Les sept modifications proposées**

1. **Recentrer la question** : non plus « optimiser le filtre », mais « *tenir la
   cible : que coûte la fidélité ?* » — adapter le filtre ou corriger la charge,
   et à quel prix en puissance, en cuivre, en composants.
2. **Calculer directement sur l'impédance mesurée.** L'ajustement de Thiele-Small
   à huit paramètres sort du chemin critique : il dégrade la connaissance de Z(f).
3. **Garder la physique du bass-reflex, mais à la main** : trois fréquences lues
   sur la courbe, une mesure évents bouchés, une prédiction au mètre ruban.
4. **Tout mesurer à la maison, en petit signal, avec la carte son** : la réponse
   du filtre et son impédance d'entrée, sans amplificateur, sans tension
   dangereuse, sans dépendre du lycée.
5. **Écrire toi-même le calcul** : il tient en une quarantaine de lignes de
   Python. Le gros code du dépôt devient un outil de contrôle, déclaré comme tel.
6. **Couper** : le croisement énergétique au wattmètre, la robustesse au niveau
   fort, le filtre actif à construire, la campagne acoustique complète, les
   quatre selfs, les huit critères, les trente-six décisions à geler.
7. **Fabriquer peu, mais tout vérifier** : deux bobines (une à prise, une en fil
   fin), trois condensateurs, deux résistances.

**Un fait nouveau pèse sur tout cela** : le SCEI a publié fin novembre une
**charte d'usage de l'IA**. L'IA est autorisée, mais chaque requête utile doit
être consignée dans un carnet de bord, les éléments faits avec l'IA identifiés
dans la présentation, et rien ne doit être retenu que tu ne puisses expliquer et
tester (section 6.4). Les modifications 2 et 5 en deviennent presque obligatoires.

**Ce que cela donne** : environ **57 h avant mi-mars** et 20 h après les écrits,
**155 à 245 €** de composants, quatre expériences faites chez toi, un résultat
chiffré sur le thème de l'année, et un travail que tu peux refaire au tableau.

---

## 1. Le cadre

### 1.1 Ce que tu as fixé

| | Ta réponse | Conséquence |
|---|---|---|
| Marge | recentrer si justifié | même enceinte, même mesure ; la question et le périmètre peuvent changer |
| Professeurs | validé, peu de réserves | pas de rupture avec les quatre expériences présentées le 18/11 |
| Temps | 2 h par semaine + vacances | 50 à 90 h d'ici mi-mars : le plan actuel (130 à 150 h) ne tient pas |
| Priorités | fini à temps ; vraiment le mien | moins d'étapes, moins d'outillage opaque, plus de calcul à la main |

### 1.2 Ce que le jury évalue

Les *Attendus pédagogiques 2026-2027* (document officiel, lu le 02/12/2026)
donnent six critères en deux groupes :

- **potentiel scientifique** : pertinence et justesse ; **appropriation et capacité
  à apprendre** ; ouverture et curiosité ;
- **démarche scientifique** : questionnement et méthode ; résolution de
  problèmes ; communication et échange.

Et quelques phrases qui s'appliquent mot pour mot à ce projet :

- le sujet « n'est ni trop élémentaire, ni trop ambitieux », il est « maîtrisable » ;
- il comporte « des allers-retours entre théorie et expérience », et des échecs
  qu'il convient « de ne pas passer sous silence » ;
- il faut « souligner clairement sa propre plus-value et les apports personnels » ;
- « ne pas négliger les incertitudes expérimentales ni la connaissance des
  appareils de mesure employés » ;
- si le candidat « a développé des programmes informatiques », il apporte les
  listings — ce sont **ses** programmes qui sont interrogés ;
- l'encadrant atteste un « travail personnel constaté ».

Les compléments tirés des rapports de l'épreuve et du programme de PT sont en
annexe A.

### 1.3 Ce que « meilleur » veut dire ici

Avec tes deux priorités, un meilleur TIPE est un TIPE où **chaque heure produit
soit une mesure, soit une compréhension que tu peux restituer**. Le reste —
outillage, documents, décisions à geler, répétitions de calculs que tu ne ferais
pas seul — ne rapporte rien devant un jury et coûte du temps.

---

## 2. Les défauts du projet actuel

Classés par leur poids sur tes deux priorités. Les preuves sont dans l'audit.

| # | Défaut | Poids |
|---|---|---|
| 1 | **Aucune mesure après quatre mois** ; toute l'énergie est allée à l'outillage. | fini à temps |
| 2 | **Périmètre deux à trois fois trop grand** : 4 actes, 3 satellites, 23 manipulations, 8 critères, 130 à 150 h restantes. | fini à temps |
| 3 | **Le cœur du calcul n'est pas de toi** : 20 000 lignes écrites avec Claude ; le « noyau à réécrire seul » n'a ni durée ni date. | vraiment le mien |
| 4 | **La réponse ne résout pas le problème** : l'optimisation des valeurs gagne 0,7 dB et laisse 3,6 dB d'écart (section 3.2). | justesse |
| 5 | **L'acte 2 est un détour** : l'identification de Thiele-Small n'est pas nécessaire au calcul du filtre, et elle l'abîme (3 à 5 % d'erreur là où la mesure fait 1 %). | fini à temps, justesse |
| 6 | **Le banc électrique dépend du lycée, de l'ampli et de tensions élevées** : logistique lourde, risque matériel, groupes C et D du livret à réécrire. | fini à temps |
| 7 | **L'argument « sobriété » repose sur une physique contestable** et une mesure impossible (croisement énergétique au wattmètre). | justesse |
| 8 | **La validation acoustique est calculée, pas mesurée**, et très sensible à un point de sommation arbitraire. | justesse |
| 9 | **Le dispositif de décisions est disproportionné** : dix décisions, trente-six rubriques, aucune signée. | fini à temps |
| 10 | **Le sujet n'est pas original** : les logiciels du métier optimisent un filtre sur l'impédance mesurée depuis les années 1980. | ouverture |

Le défaut n° 10 n'est pas grave en soi — un TIPE n'a pas à être une première —
mais il devient gênant combiné au n° 4 : refaire en moins bien ce qu'un logiciel
gratuit fait, pour un gain de 0,7 dB.

---

## 3. Ce que disent les chiffres

Charge modélisée du caisson (bass-reflex, pics à 16,3 et 85,9 Hz, 22,4 Ω à −58° à
100 Hz) et du bloc médium avec ses pavillons (pic de 112 Ω à 76,7 Hz, 23,7 Ω à
−69° à 100 Hz). Bobines de filtre à 1,5 Ω. Cible : Butterworth d'ordre 2 à 100 Hz.

- **Écart de forme** : écart quadratique moyen, en dB, entre la réponse d'une voie
  et sa cible sur 40-250 Hz, niveau moyen retranché (seule la forme compte).
- **Rendement** : part de la puissance active fournie par l'ampli qui arrive au
  haut-parleur, moyennée sur 40-250 Hz.

### 3.1 Le filtre de catalogue échoue (confirmé)

Sur 8 Ω résistifs il est à 0,5 dB de sa cible. Sur la charge modélisée : bosse de
**+10,1 dB à 89 Hz**, écart de forme **4,3 dB** (grave) et 4,9 dB (médium),
impédance d'entrée **3,16 Ω et 3,56 Ω**, sous les 4 Ω admis par l'ampli. Les deux
voies se croisent **trois fois** (76, 89 et 96 Hz) au lieu d'une. La somme des
deux voies monte à +15,7 dB pour +3 dB visés.

### 3.2 Adapter le filtre ne suffit pas (nouveau)

On cherche, parmi toutes les valeurs normalisées, le couple (L, C) qui approche
le mieux la cible en gardant au moins 4 Ω à l'entrée.

- Côté grave, le meilleur est **18 mH / 10 µF** : écart de forme **3,63 dB**. Le
  condensateur est à la plus petite valeur de la grille. **Une bobine seule, sans
  condensateur, fait 3,56 dB** : aussi bien.
- 52 couples sur 576 sont à moins de 0,3 dB du meilleur : l'« optimum » est un
  plateau, pas un point.
- Côté médium : 180 µF / 6,8 mH, **3,46 dB**.
- On ne descend vers 1,5 dB qu'en acceptant **1,6 Ω** à l'entrée : c'est la
  contrainte de l'ampli, pas la finesse du réglage, qui fixe le résultat.
- Le design trouvé par la chaîne du dépôt (18 mH / 27 µF | 120 µF / 10 mH) est sur
  ce même plateau : 3,73 et 3,86 dB, croisement à 111 Hz, bosse de la somme à
  +10,5 dB. Il change dès qu'on met les pavillons dans la charge.

**Lecture physique.** Autour de 90 Hz le haut-parleur se comporte comme un circuit
résonant de fort facteur de qualité. Le condensateur du filtre et la bobine
forment avec lui une résonance que rien n'amortit : la charge, qui devait jouer
la résistance, n'en est pas une. Changer L et C déplace cette résonance, cela ne
l'amortit pas.

### 3.3 Corriger la charge marche, et coûte

On place en parallèle du haut-parleur un **circuit bouchon** — résistance, bobine
et condensateur en série, accordé sur le pic haut — qui absorbe le courant là où
le haut-parleur n'en prend plus. L'ensemble présente alors une impédance presque
constante, proche de la résistance de la bobine mobile (5,4 Ω), et le filtre se
recalcule pour cette valeur.

- Bouchon en valeurs normalisées : **5,6 Ω / 10 mH / 330 µF**. L'impédance de
  l'ensemble reste entre 4,6 et 5,7 Ω de 40 à 250 Hz (elle variait de 1 à 11,6).
- Filtre recalculé : **12 mH / 220 µF**.
- Résultat : écart de forme **0,66 dB**, bosse **+0,5 dB**, croisement à 104,6 Hz,
  5,06 Ω à l'entrée. Côté médium (bouchon 5,6 Ω / 5,6 mH / 680 µF, filtre
  180 µF / 15 mH) : 0,53 dB.
- **Le prix** :
  - **rendement de 27 %** (33 % côté médium) : pour 1 W au haut-parleur, 2,65 W
    partent en chaleur ailleurs, contre 0,24 W avec le filtre adapté ;
  - à tension égale, l'ampli fournit **2,2 fois plus de puissance** ;
  - la résistance du bouchon dissipe jusqu'à 8,7 W sous 10 V, 35 W sous 20 V ;
  - **1 410 µF** de condensateurs au lieu de 150 à 300 ;
  - dix composants au lieu de quatre. Le cuivre, lui, ne change presque pas
    (3,2 kg) : la bobine du bouchon se bobine en fil fin (0,5 mm, 140 g), sa
    résistance faisant partie de la valeur voulue, et la bobine du filtre passe de
    18 à 12 mH.
- La correction **exacte** (réseau conjugué complet, formules publiées en 2004)
  demanderait une bobine de 7 mH à 0,29 Ω (≈ 7 kg de cuivre) et 2 240 µF, plus un
  second étage de 28 mH et 746 µF : la littérature la dit « impraticable » sur un
  18 pouces. Le bouchon simple ci-dessus en est une version dégradée et réaliste.
- **Robustesse** : le bouchon est peu sélectif (facteur de qualité ≈ 1). Sous des
  tolérances de ±5 % sur les bobines et ±10 % sur les condensateurs, l'écart de
  forme reste entre 0,4 et 1,0 dB ; sous une dérive du haut-parleur (bobine
  chaude, suspension vieillie), sous 0,9 dB.

### 3.4 Entre les deux : un compromis réglable

Une simple résistance en parallèle du haut-parleur suffit déjà à amortir la
résonance. En la faisant varier, on se déplace continûment entre fidélité et
sobriété :

| Montage (côté grave) | Filtre retenu | Écart de forme | Rendement |
|---|---|---|---|
| Bobine seule | 18 mH | 3,6 dB | 83 % |
| 33 Ω en parallèle | 27 mH / 10 µF | 2,6 dB | 51 % |
| 15 Ω en parallèle | 33 mH / 10 µF | 1,8 dB | 36 % |
| 10 Ω en parallèle | 33 mH / 10 µF | 1,2 dB | 29 % |
| 6,8 Ω en parallèle | 27 mH / 10 µF | 0,8 dB | 23 % |
| Bouchon 5,6 Ω / 10 mH / 330 µF | 12 mH / 220 µF (recalculé) | 0,7 dB | 27 % |
| Bouchon 5,6 Ω / 10 mH / 330 µF | 12 mH / 270 µF (meilleur couple) | 0,2 dB | 26 % |

C'est une **courbe de compromis** : chaque décibel de fidélité se paie en
puissance perdue. Le bouchon accordé fait mieux qu'une résistance seule — plus
fidèle à rendement égal, avec une bobine de filtre deux à trois fois plus petite —
parce qu'il ne consomme que là où il faut. Le filtre actif, placé
avant l'ampli, échappe à la courbe : il ne voit jamais le haut-parleur.

### 3.5 Ce que dit la littérature

- **Le problème est énoncé tel quel, en français, dans un ouvrage en accès libre** :
  la théorie des filtres suppose « une impédance de charge réelle et indépendante
  de la fréquence », or celle d'un haut-parleur « est loin d'être réelle et
  constante », d'où des « réseaux de compensation » (M. Rossi, *Électroacoustique*,
  § 7.3.9).
- **Les formules du réseau de correction sont publiées** (W. M. Leach, 2004), avec
  un exemple sur un 18 pouces dont l'auteur conclut que les valeurs « would be
  impractical in a passive crossover network ».
- **Concevoir un filtre sur l'impédance mesurée est la pratique du métier** depuis
  les années 1980 ; les logiciels gratuits le font par moindres carrés avec une
  pénalité sur l'impédance minimale, exactement comme la chaîne du dépôt.
- **Le métier filtre en actif à ces fréquences** : « The only excuse for passive
  crossovers is their low cost » (S. Linkwitz).
- **L'argument énergétique a un modèle défendable** : pour un amplificateur à
  rails fixes, la puissance prélevée sur l'alimentation suit le **courant** de
  sortie. Une résistance en série le diminue ; un réseau en parallèle l'augmente.
  C'est donc bien la correction de la charge, et non la résistance des bobines,
  qui coûte.

Autrement dit : chaque morceau est connu. Ce qui ne l'est pas, c'est **le chiffrage
sur ton enceinte** — combien de fidélité pour combien de puissance — et sa
vérification expérimentale. C'est un périmètre honnête pour un TIPE.

---

## 4. Trois scénarios

| | A — Resserrer | **B — Recentrer** | C — Centrer sur la bobine |
|---|---|---|---|
| Question | « optimiser le filtre sur la charge réelle » (inchangée) | « tenir la cible : que coûte la fidélité ? » | « quelle bobine pour un filtre à 100 Hz ? » |
| Ce qu'on montre | le catalogue échoue ; l'optimisé fait un peu mieux | le catalogue échoue ; adapter ne suffit pas ; corriger marche et coûte ; le compromis se chiffre | une bobine optimale en cuivre, prédite puis mesurée |
| Résultat attendu | gain de 0,7 dB : mince | écarts de 3 dB et de 55 points de rendement : nets | bon accord modèle-mesure |
| Lien au thème | optimisation | **sobriété, efficacité et optimisation** | optimisation, matière |
| Heures avant mi-mars | ≈ 55 | ≈ 55 | ≈ 40 |
| Part personnelle | calcul court, deux bobines | calcul court, deux bobines, une démonstration de réseau | calcul et fabrication, très personnel |
| Rupture avec le 18/11 | aucune | faible (mêmes expériences, question plus nette) | forte (le filtre passe au second plan) |
| Risque principal | conclusion pauvre | dépend de la forme réelle de Z(f) (section 5.6) | paraît étroit ; l'enceinte devient un décor |

**Recommandation : B.** Il coûte le même temps que A, garde tout ce que les
professeurs ont validé, et remplace un résultat mince par un résultat net, placé
au centre du thème. C reste un bon repli si la mesure de l'impédance devait
décevoir : la bobine se fabrique et se mesure dans tous les cas.

---

## 5. Le projet recentré

### 5.1 La question

> **Un filtre passif calculé pour une résistance ne tient pas sa cible sur un
> haut-parleur, dont l'impédance varie fortement avec la fréquence. Peut-on la lui
> faire tenir en adaptant le filtre, ou faut-il corriger la charge — et que coûte
> chaque solution en puissance dissipée et en composants ?** (49 mots)

Titres possibles : « Filtre passif et haut-parleur réel : le prix de la fidélité » ;
« Tenir un filtre à 100 Hz sur un haut-parleur : fidélité ou sobriété ? ».

Ancrage au thème : *optimisation* (choisir les composants sous contrainte),
*efficacité* (part de la puissance qui atteint le haut-parleur), *sobriété*
(renoncer à une fidélité qui coûte les trois quarts de la puissance, ou filtrer
autrement).

### 5.2 Le récit en quatre temps

1. **Mesurer la charge.** Z(f) du caisson et du bloc médium, avec une chaîne
   vérifiée sur des composants connus. Lire la physique du bass-reflex sur la
   courbe : trois fréquences, une mesure évents bouchés, une prédiction faite au
   mètre ruban *avant* la mesure.
2. **Prédire l'échec.** À partir de la seule courbe mesurée, calculer la réponse
   du filtre de catalogue : bosse, croisements, impédance d'entrée.
3. **Deux remèdes.** Adapter le filtre (énumération des valeurs normalisées) ;
   corriger la charge (circuit bouchon, démontré puis dimensionné). Chiffrer pour
   chacun la fidélité et le rendement ; tracer la courbe de compromis.
4. **Vérifier.** Construire le filtre de catalogue, le filtre adapté et le filtre
   corrigé (côté grave) ; mesurer leur réponse et leur impédance d'entrée sur une
   résistance, puis sur le haut-parleur ; comparer aux prédictions.

### 5.3 Les expériences

Toutes se font **chez toi**, à quelques dizaines de millivolts, avec la carte son.

| | Expérience | Ce qu'elle prouve | Durée |
|---|---|---|---|
| E1 | **Étalonner la chaîne** sur une résistance et des condensateurs connus | que l'appareil dit vrai | ≈ 4 h |
| E2 | **Z(f) du caisson et du bloc médium** ; puis **caisson évents bouchés** | la charge réelle ; f_b par trois fréquences | ≈ 5 h |
| E3 | **Bobiner et mesurer** deux bobines (impédance au même montage : L et résistance) | le modèle de bobine | ≈ 9 h |
| E4 | **Réponse et impédance d'entrée de chaque filtre**, sur 8 Ω puis sur le haut-parleur | la prédiction ; le rendement, calculé à partir de trois impédances mesurées | ≈ 7 h |
| E5 | *Si le temps le permet* : micro contre la membrane, avec et sans filtre | que le micro entend ce que le voltmètre mesure | ≈ 2 h |

Trois précisions de méthode :

- **La réponse du filtre se mesure sans amplificateur.** Un filtre passif et un
  haut-parleur à petit signal forment un circuit linéaire : le rapport entre la
  tension aux bornes du haut-parleur et la tension à l'entrée du filtre ne dépend
  ni du niveau ni de la source. REW a une option pour cela (« Use loopback as cal
  and timing reference », a priori dans la version gratuite : à vérifier sur ton
  installation) ; ARTA, gratuit, a un mode à deux voies avec la phase. **À valider d'abord sur un diviseur résistance-condensateur
  dont la réponse se calcule à la main** — même logique que l'étalonnage E1.
- **Le rendement se déduit de mesures d'impédance**, pas d'un wattmètre :
  puissance fournie ∝ Re(1/Z_entrée), puissance reçue ∝ |H|²·Re(1/Z_haut-parleur).
  Trois courbes mesurées avec le même montage suffisent.
- **Point à vérifier avant de s'engager** : le filtre chargé demande jusqu'à
  ≈ 50 mA à la sortie casque, au-dessus des 13 mA du montage d'impédance. Sa tenue
  à ce débit n'est pas documentée : on mesurera à niveau réduit, ou derrière une
  résistance série plus forte.

Le lycée ne sert plus qu'à une chose : **recouper la chaîne une fois**, au GBF et
à l'oscilloscope, sur les composants étalons (une séance).

### 5.4 Les critères : quatre au lieu de huit

| Critère | Définition | Mesure |
|---|---|---|
| Fidélité | écart de forme de la réponse à la cible, 40-250 Hz | E4 |
| Charge de l'ampli | minimum de l'impédance d'entrée (≥ 4 Ω) | E4 |
| Rendement | part de la puissance active qui atteint le haut-parleur | E4, par le calcul sur trois impédances |
| Matière | masse de cuivre, capacité totale, nombre de composants | balance, relevé |

Avec, pour chacun, la **prédiction écrite avant la mesure**. Quatre lignes à
dater et signer, au lieu de dix décisions.

### 5.5 Ce qui sort du projet

| Élément | Sort | Pourquoi |
|---|---|---|
| Identification à 8 paramètres comme étape obligée | devient un outil de contrôle, en annexe | pas nécessaire, moins précise que la mesure |
| Croisement énergétique au wattmètre | supprimé | non mesurable ; remplacé par le rendement |
| Robustesse au niveau fort | supprimée | inaccessible ou non discriminante |
| Filtre actif à construire | supprimé | l'actif reste un point de repère ; le filtre actif que tu utilises déjà peut se mesurer en une heure |
| Campagne acoustique à trois configurations et deux niveaux | réduite à E5 | calculée, non mesurée, fragile |
| Banc électrique derrière l'ampli | supprimé | remplacé par E4 à petit signal |
| Quatre selfs dédiées | deux bobines | prise intermédiaire ; fil fin pour le bouchon |
| Contre-mesure du haut-parleur à l'oscilloscope | supprimée | une séance sur les étalons suffit |
| Dix décisions, trente-six rubriques | quatre critères et la cible | proportionné |

### 5.6 Si la mesure dément le modèle

Tout repose sur une forme de Z(f) qui n'est pas mesurée. **Dès que la courbe
existe**, le calcul de quarante lignes dit en une soirée quelle est la situation :

- **Bosse du catalogue supérieure à 5 dB** : le scénario B tel quel.
- **Bosse de 2 à 5 dB** : l'effet existe mais reste modéré. Le récit tient ; le
  côté médium, dont la résonance est plus marquée, peut devenir le cas principal.
- **Bosse inférieure à 2 dB** : le filtre de catalogue tient presque. C'est un
  résultat (« pourquoi il tient ici ») ; on bascule alors sur le scénario C, la
  bobine, en gardant la mesure comme mise en situation.

Cette vérification est la **porte du projet** : elle se place juste après E2, et
rien ne s'achète pour les filtres avant elle.

---

## 6. Un TIPE vraiment le tien

### 6.1 Le calcul : quarante lignes

Un prototype a été écrit pendant l'étude pour mesurer la taille réelle du calcul.
Il fait tout ce dont le projet recentré a besoin, avec `numpy` seul, et il redonne
les nombres du gros code **à zéro près** :

| Fonction | Rôle | Lignes |
|---|---|---|
| lire une courbe d'impédance | trois colonnes vers un tableau de complexes | 3 |
| passe-bas, passe-haut | deux diviseurs de tension ; rendent la réponse et l'impédance d'entrée | 12 |
| cible et écart | Butterworth d'ordre 2 ; écart de forme en dB | 6 |
| bobine | résistance d'une bobine de Brooks de masse donnée | 2 |
| énumération | deux boucles sur les valeurs normalisées, sous contrainte d'impédance | 14 |

**Ce prototype n'est pas à recopier.** La proposition est l'inverse : tu écris ta
version, à partir des formules que tu auras posées sur papier, et le gros code du
dépôt sert à vérifier que tes nombres sont justes — un contrôle indépendant, que
tu peux présenter comme tel. Compter 8 à 10 h.

### 6.2 Ce que tu peux démontrer au tableau

- **Le diviseur de tension chargé par une impédance complexe** : la réponse du
  passe-bas, son impédance d'entrée ; pourquoi une charge résistive donne le
  Butterworth et pourquoi une charge résonante donne une bosse.
- **Le circuit bouchon** : montrer qu'un circuit résonant parallèle, complété par
  un circuit résonant série bien choisi, présente une impédance constante. C'est
  un exercice d'impédances complexes, et le cœur du remède.
- **Le rendement** : puissance active à partir d'une impédance complexe.
- **La bobine** : inductance, longueur de fil, résistance ; pourquoi la masse de
  cuivre varie comme (L/r) à la puissance 3/2.
- **Le bass-reflex en trois fréquences** : avec f_L, f_H (les deux pics) et f_C
  (le pic évents bouchés), f_b = √(f_L² + f_H² − f_C²). Sur le modèle : 35,2 Hz
  pour 35,0 vrais (fréquences lues à 0,01 Hz près ; c'est une petite différence de
  grands nombres, 0,1 Hz sur f_H déplace f_b de 0,25 Hz). Et la prédiction par la formule du résonateur de Helmholtz, à
  partir des cotes des évents.
- **L'incertitude sur la fréquence d'un circuit LC**.

### 6.3 Ce que tu fabriques et mesures toi-même

Le montage de mesure et son étalonnage ; les cotes de la caisse et la prédiction
de f_b ; deux bobines ; trois filtres ; une douzaine de courbes. Tout se passe
chez toi, avec ton matériel.

### 6.4 Ce que fait Claude, et comment le déclarer : la charte IA du SCEI

Le SCEI a publié fin novembre 2026 une **charte d'usage de l'IA** (annexe A.1).
Elle autorise l'IA, et elle impose de la déclarer. Pour ce projet, où l'IA a
beaucoup servi, cela veut dire cinq choses concrètes :

1. **Signer la charte à l'étape 1** (14 janvier – 4 février), en sachant ce
   qu'elle engage.
2. **Tenir un carnet de bord des requêtes** : chaque requête dont le résultat est
   utilisé, avec l'outil, sa version, le type de licence et la fin poursuivie. Il
   se saisit à l'étape 2. Un brouillon est ouvert dans le dépôt (`CARNET-IA.md`) ;
   les textes exacts de tes requêtes de cette conversation t'ont été remis à part.
   **Les requêtes d'avant le 15 novembre sont à retrouver dans l'historique de tes
   autres comptes** : c'est le travail le plus ingrat, à faire tôt.
3. **Identifier dans les diapositives ce qui vient de l'IA**, et mettre en annexe
   les principaux prompts.
4. **Dans le MCOT**, signaler le rôle de l'IA à part de la bibliographie, et ne
   citer que des références que tu as retrouvées et lues toi-même — y compris
   celles de l'annexe B, qui sont des suggestions.
5. **Ne garder que ce que tu comprends et peux tester.** C'est la règle qui tranche
   le sort des 20 000 lignes du dépôt : tu ne peux pas en répondre ligne à ligne,
   donc elles ne peuvent pas être présentées comme ton programme.

Ce que cela donne dans le scénario B :

- Claude sert à **préparer** (protocoles, recherche documentaire) et à **contrôler**
  (un second calcul, indépendant du tien) — usages déclarés au carnet.
- **Le calcul présenté, les montages, les mesures et les conclusions sont de toi** :
  c'est « la valeur ajoutée exclusive du candidat », la seule chose notée.
- Les listings apportés à l'oral sont **les tiens**.
- **En parler à M. Chevalier maintenant** : la charte dit de demander conseil à
  l'encadrant en cas de doute, et c'est lui qui atteste le travail personnel.
- Désormais, **tu formules d'abord, l'IA vient ensuite** : la charte demande que le
  candidat « formule son besoin et engage une réflexion personnelle » avant de
  solliciter un outil.

### 6.5 Une bonne source de vérification : la précision de lecture de f_b

La consigne du dépôt (« lire f_b au passage par zéro de la phase ») est à
corriger. Sur le modèle, avec l'inductance de la bobine mobile :

| Lecture de f_b (vrai : 35,0 Hz) | Résultat | Remarque |
|---|---|---|
| Minimum du module | 34,2 Hz (−2,3 %) | très dispersé sous bruit (±3,7 %) |
| Phase nulle, brute | 33,5 Hz (−4,2 %) | peu dispersée, mais biaisée |
| Phase nulle après retrait de l'inductance | 34,9 Hz (−0,3 %) | demande L_e |
| **Trois fréquences, évents bouchés** | **35,3 à 35,5 Hz (+1 %)** | une mesure de plus, dix minutes |

La source primaire (R. H. Small, 1973) recommande les extrema du module et
signale la méthode des évents bouchés. Elle devient l'expérience E2.

---

## 7. Fini à temps

### 7.1 Les heures

| Bloc | Heures | Quand |
|---|---|---|
| Commande, inventaire, rendez-vous avec M. Chevalier | 3 | début décembre |
| E1 étalonnage (carte son) | 4 | vacances de Noël |
| Cotes, prédiction de f_b ; E2 (Z(f), évents bouchés) | 7 | vacances de Noël |
| **Porte du projet** : calcul du catalogue sur la courbe mesurée | 2 | début janvier |
| MCOT : lectures, rédaction, saisie | 14 | décembre – 28 janvier |
| Ton calcul (quarante lignes), prédictions, courbe de compromis | 9 | janvier |
| Recoupement au lycée sur les étalons | 2 | janvier |
| E3 : mandrin, deux bobines, mesures | 9 | vacances d'hiver |
| E4 : méthode validée, trois filtres sur 8 Ω et sur le haut-parleur | 7 | vacances d'hiver – mi-mars |
| **Total avant mi-mars** | **≈ 57** | |
| E5 (option) ; filtre actif existant (option) | 3 | mi-mars ou mai |
| Tableau, diapositives, DOT, listings, répétitions | 20 | mai – début juin |

Ces durées sont des **estimations** (celles de l'étalonnage et de Z(f) viennent
du livret, les autres sont à confirmer en faisant). 57 h tiennent dans ta
fourchette (50 à 90 h), avec une marge pour les imprévus.

### 7.2 Les jalons

| Date | Jalon |
|---|---|
| 6 décembre | commande passée ; M. Chevalier vu |
| 3 janvier | chaîne étalonnée ; Z(f) mesurée ; f_b prédit puis mesuré |
| **10 janvier** | **porte du projet** franchie : quel scénario |
| 28 janvier | étape 1 SCEI saisie (limite : 4 février 14 h) |
| fin janvier | ton calcul écrit ; composants des filtres commandés |
| fin des vacances d'hiver | bobines faites et mesurées |
| **14 mars** | trois filtres mesurés : **le TIPE a ses résultats** |
| 1er juin | présentation et DOT téléversés (limite : 8 juin 14 h) |

### 7.3 Si le temps manque

Ordre de sacrifice : E5 ; le côté médium (calcul seulement, sans construction) ;
la courbe de compromis complète (deux points suffisent : adapté et corrigé) ; le
recoupement au lycée. **Ne se sacrifient pas** : l'étalonnage, la prédiction de
f_b avant mesure, le filtre de catalogue mesuré sur 8 Ω puis sur le haut-parleur.

---

## 8. Matériel et budget

| Poste | Quoi | Estimation |
|---|---|---|
| Étape 1 | liste de la fiche (inchangée), multimètre si besoin | 55 à 85 € |
| Bobine du filtre | 18 mH à prise à 12 mH, fil de 1,5 mm, ≈ 2,3 kg | 60 à 95 € |
| Bobine du bouchon | 10 mH en fil de 0,5 mm, ≈ 150 g | 10 à 15 € |
| Condensateurs | 150, 220 et 330 µF, non polarisés, basse tension | 15 à 25 € |
| Résistances | 5,6 Ω de puissance, deux ou trois valeurs voisines | 5 à 10 € |
| Mandrin, bornier, visserie | | 10 à 15 € |
| **Total** | | **≈ 155 à 245 €** |

- Les mesures se faisant à petit signal, des **condensateurs non polarisés
  ordinaires** suffisent : la règle des 250 V ne concernait que le fonctionnement
  derrière l'ampli. Leur tolérance (souvent ±10 à ±20 %) impose de les **mesurer**
  — ce que le montage fait.
- Les prix du fil restent **sans devis** : à demander.
- Le diamètre du fil du filtre se fixe maintenant (18 mH à 1,5 Ω → 1,5 mm) ; seuls
  le nombre de spires et la position de la prise dépendent de la mesure.
- Une bobine à 2 Ω (fil de 1,25 mm, 1,5 kg) diviserait le cuivre par 1,5 : c'est
  un choix à faire au devis, et il se calcule avec ton programme.

---

## 9. Ce que cela change dans le dépôt

À faire **seulement si tu retiens le scénario B**, et dans cet ordre :

1. `DECISIONS-PHASE-0.md` : une page de tête « périmètre du 12/2026 » — la
   question, la cible, les quatre critères, à signer. Les dix décisions passent
   en historique.
2. `MCOT.md` : problématique, objectifs et bibliographie réécrits (annexe B pour
   les références). C'est le premier livrable, pour le 28 janvier.
3. `fiches/` : une fiche par expérience restante (E3, E4), deux pages chacune,
   écrites au moment où tu y arrives. Les groupes C et D du livret sont
   **abandonnés**, pas réécrits.
4. `CLAUDE.md`, `FEUILLE-DE-ROUTE.md`, `ETAT.md` : sujet et récit mis à jour.
5. `analyse/` : rien à ajouter. Le code reste l'outil de contrôle ; ton calcul vit
   dans un dossier à part, à ton nom.
6. Les deux maquettes de présentation : à refaire après le 14 mars, sur tes
   courbes, en 16 à 18 vues et dix lignes au plus par vue.

Trois faits du dépôt à corriger quel que soit le scénario : la lecture de f_b
(section 6.5) ; les caractéristiques de l'ampli (le manuel indique classe H,
2 × 360 W sous 8 Ω et 2 × 490 W sous 4 Ω) ; la charge médium du calcul, qui
ignore encore les pavillons.

---

## 10. Les risques qui restent

| Risque | Parade |
|---|---|
| La courbe mesurée ne ressemble pas au modèle | la porte du projet (section 5.6), avant tout achat pour les filtres |
| La sortie casque ne tient pas le courant du filtre chargé | mesurer à niveau réduit ; valider la méthode sur un diviseur connu |
| REW ne donne pas la réponse entre deux entrées aussi simplement que prévu | ARTA (gratuit, mode deux voies) ; ou l'oscilloscope du lycée sur quelques points |
| Le bobinage prend plus de temps que prévu | une seule bobine à prise au lieu de deux pour le filtre ; le bouchon en fil fin se bobine vite |
| Une question du jury sur le niveau réel (petit signal contre 10 W) | la littérature chiffre la dérive (f_s à ±3 % entre 0,1 et 1 V) ; le dire, et montrer que le bouchon y est peu sensible |
| Le sujet est jugé « connu » | le dire le premier ; la contribution est le chiffrage et sa vérification sur une enceinte réelle |
| Le temps | les jalons du 10 janvier et du 14 mars ; l'ordre de sacrifice |

---

## 11. Ce qui t'appartient

1. **Choisir le scénario** — A, B ou C. La recommandation est B.
2. **En parler à M. Chevalier** avant de changer le texte du MCOT : la question
   change de formulation, pas d'objet. Lui montrer aussi la charte IA et le carnet
   de bord (section 6.4).
3. **Retrouver tes requêtes d'avant le 15 novembre** dans l'historique de tes
   comptes, pour le carnet de bord.
4. **Choisir le premier positionnement thématique** : « Électronique » est
   recommandé (annexe A.3).
5. **Décider du côté médium** : calcul seul, ou construction aussi.
6. **Décider de la résistance des bobines** (1,5 ou 2 Ω), au vu du devis.

Rien de tout cela ne retarde l'étape 1 : la commande et la mesure de Z(f) sont
les mêmes dans les trois scénarios.

---

## Annexe A — Jury et programme

Recherche rendue le 02/12/2026 au soir. Documents **lus** : la charte IA du SCEI
(novembre 2026), le règlement de la session 2027 (page TIPE du SCEI), les rapports
annuels de l'épreuve 2017 et 2021, le bilan 2019, les exemples de MCOT de la filière
PT (session 2026), les programmes officiels de PTSI et de PT. **Aucun rapport annuel
de l'épreuve commune n'a été trouvé après 2021.** Deux autres jurys (Saint-Cyr 2024
et 2025, ENS 2024) ont été lus à titre d'éclairage : ils ne lient pas le jury de la
banque PT.

### A.1 La charte IA du SCEI — le fait nouveau le plus important

Publiée fin novembre 2026 (annexe 7 de la Notice commune 2026-2027,
<https://www.scei-concours.fr/tipe/Charte_IA_TIPE.pdf>), **vérifiée par relecture
directe du document**. Elle ne figure pas dans les Attendus, qui datent de juillet.

- **L'IA est autorisée** : elle « n'est ni ignorée ni proscrite ».
- **Elle se déclare systématiquement**, pour « générer du code, concevoir une
  expérience, synthétiser des documents, produire ou analyser des données, générer
  (totalement ou partiellement) les supports du TIPE ».
- **Carnet de bord** : « chaque requête (ou prompt) ayant mené à un résultat utilisé
  dans le projet doit être consignée », avec l'outil, « sa version et son type de
  licence », et la fin poursuivie. Il se saisit **à l'étape 2** ; « un carnet de
  bord vide est donc synonyme d'une non-utilisation des outils de l'IA ».
- **Présentation** : « une annexe en fin de présentation qui recense les principaux
  prompts », et dans le corps, « les éléments élaborés avec l'aide de l'IA doivent
  être identifiés explicitement ».
- **MCOT et bibliographie** : signaler le rôle de l'IA à part des références ; « les
  références suggérées doivent être retrouvées, consultées et vérifiées avant
  d'être citées ».
- **Fond** : « toute donnée, équation ou ligne de code fournie par une IA doit être
  vérifiée, comprise et, lorsque cela s'y prête, testée par le candidat. Il ne doit
  pas retenir un résultat dont il ne peut évaluer l'exactitude ou la pertinence. »
- **Ce qui est noté** : « la valeur ajoutée exclusive du candidat : l'originalité de
  l'expérimentation (réalisation concrète, modélisation, simulation…), la pertinence
  de l'analyse critique et la capacité à prendre du recul ».
- **Ni sanction automatique ni barème distinct**, mais « l'utilisation non déclarée
  d'une IA pour présenter comme exclusivement personnel un travail qu'elle a
  produit constitue un manquement à la transparence » et « peut relever d'une fraude ».
- **Signature** : à l'étape 1 (14 janvier – 4 février 2027), d'après la page TIPE
  du SCEI.
- **En cas de doute sur un usage**, le candidat « demande conseil à son enseignant
  encadrant ».

**Ce que cela change pour ce projet** : voir la section 6.4. En bref, la charte
rend obligatoire ce que tes deux priorités demandaient déjà, et elle donne raison
au scénario B : ce qui est noté, c'est l'expérience, l'analyse et un calcul que tu
maîtrises — pas 20 000 lignes produites avec une IA.

### A.2 Ce que les rapports récompensent et sanctionnent

- **Taille du sujet** — rapport 2021 : « il n'est ni trop élémentaire, ni trop
  ambitieux ». Saint-Cyr 2024 : gare aux « sujets trop ambitieux qui ne leur
  permettent pas d'apporter une conclusion à leur problématique ». ENS 2024 : une
  « question accessible et néanmoins intéressante » traitée avec rigueur « sera
  toujours favorisée dans la notation par rapport à l'utilisation de gros moyens ».
- **Modèle et mesure** — rapport 2021 : « des allers-retours entre théorie et
  expérience ». Saint-Cyr 2024 : « un montage qui fonctionne, même original et
  complexe, ne suffit pas. Il doit être analysé quantitativement ».
- **Incertitudes et appareils** — rapport 2021 : « ne pas négliger les incertitudes
  expérimentales et connaissance des appareils de mesure utilisés ». ENS 2024 : on
  peut demander « d'expliquer le fonctionnement des appareils de mesure utilisés ou
  de détailler l'algorithme utilisé par un programme ».
- **Programmes** — règlement 2027 : le listing des programmes développés est
  présenté sur papier et annexé ; rapport 2021 : « le candidat doit s'attendre à
  être interrogé sur certains points de ces programmes ». ENS 2024 : « l'usage de
  boîtes noires […] n'est pas recommandé ».
- **Entretien** — Saint-Cyr 2025 : « tout calcul présenté doit pouvoir être
  justifié. Ceux de niveau CPGE doivent pouvoir être retrouvés rapidement au
  tableau » ; « il n'est donc pas judicieux d'introduire des concepts non maîtrisés ».
- **Thème** — rapport 2021 : « le degré d'adéquation au thème […] a en général un
  impact sur la note finale ».
- **Authenticité** — Saint-Cyr 2025 : « des photos des expériences en présence des
  candidats ». Un travail « réalisé précipitamment en fin d'année a toutes les
  chances d'être rapidement détecté ».
- **Forme** — rapport 2017 (un examinateur) : « une phrase claire de dix mots au
  début de la présentation aurait suffi ». Saint-Cyr 2025 : police de 16 points au
  moins, éviter les fonds sombres.
- **Barème** : six critères, plus, d'après le rapport 2021, un septième de
  « valorisation » (originalité, prise de risques) laissé aux examinateurs. Aucune
  pondération officielle n'a été trouvée.

### A.3 Le premier positionnement thématique

Pour la filière PT, les binômes associent un spécialiste de génie électrique et un
de génie mécanique (rapport 2017). D'après le bilan 2019, **tous les examinateurs
de PT couvrent « Électronique »**, contre un tiers pour « Physique ondulatoire »
(où est rangée l'acoustique). Le libellé officiel d'« Électronique » (Sciences
industrielles) cite « électroacoustique » et « filtres ». **Recommandation :
Électronique en premier positionnement.** Ajouter « Informatique » attire un
examinateur informaticien sur le code : à ne faire que si le calcul est vraiment
le tien.

### A.4 Ce qui est au programme de PT, et ce qui n'y est pas

| Notion du projet | Statut |
|---|---|
| Impédances complexes, régime sinusoïdal forcé, résonance d'un circuit RLC, facteur de qualité | **au programme** (PTSI, physique) |
| Filtres d'ordre 1 et 2, diagrammes de Bode, fonction de transfert | **au programme**, avec des limites (le passe-haut d'ordre 2 n'est pas listé) |
| Effet de la charge sur un filtre (impédances d'entrée et de sortie) | **au programme** |
| Mesure d'une impédance sur un diviseur de tension ; carte d'acquisition | **au programme** (PTSI) |
| Puissance active en régime sinusoïdal | **au programme** en sciences industrielles |
| Inductance d'un solénoïde long, énergie d'une bobine, effet Joule | **au programme** |
| Oscillateur mécanique amorti, analogies électromécaniques | **au programme** (PTSI) |
| Incertitudes de type A et B, écart normalisé, simulation de Monte-Carlo | **au programme**, Monte-Carlo cité explicitement |
| Identification d'un modèle à partir d'une réponse fréquentielle | **au programme** en sciences industrielles |
| Dichotomie, méthode de Newton, régression linéaire | **au programme** |
| Haut-parleur électrodynamique | **à la marge** (cité une fois comme exemple d'induction) |
| Ondes sonores, acoustique | **à la marge** en PTSI, absentes en PT |
| Inductance d'une bobine courte à plusieurs couches | **hors programme** |
| Butterworth, gabarit | **hors programme** nommément |
| Paramètres de Thiele et Small, bass-reflex, résonateur de Helmholtz | **hors programme** |
| Moindres carrés non linéaires, algorithmes d'optimisation | **hors programme** |

**Lecture** : le cœur du scénario B — un diviseur de tension chargé par une
impédance complexe, une résonance, un circuit bouchon, une puissance active, des
incertitudes — est **dans le programme**. Ce qui en sort (Thiele et Small, le
bass-reflex, la bobine de Brooks) doit être soit redémontré avec les outils du
programme, soit présenté comme un résultat admis et cité, avec ses hypothèses.
L'ajustement à huit paramètres par moindres carrés non linéaires était à la fois
hors programme et inutile : une raison de plus de le sortir du chemin.

### A.5 TIPE voisins

Très peu de traces publiques, aucune sous l'angle « filtre sur charge réelle ».
Les exemples de MCOT publiés par le SCEI pour la filière PT portent sur des objets
construits et dimensionnés (un appareil à raclette, un viseur astronomique), avec
des DOT de cinq à huit jalons datés, échecs compris. Sur les forums, les projets
d'enceinte se voient reprocher leur légèreté scientifique et la faiblesse de leur
état de l'art : c'est ce que la mesure, le calcul et la bibliographie de l'annexe B
doivent éviter.

## Annexe B — Références pour le MCOT

Vérifiées en ligne pendant l'étude (« lu ») ou seulement repérées (« existence »).

| # | Référence | Apport | Accès | État |
|---|---|---|---|---|
| 1 | M. Rossi, *Électroacoustique*, Traité d'Électricité vol. XXI, Presses polytechniques romandes, 1986 | énonce le problème, réseaux de compensation, bass-reflex, en français | libre (EPFL Press) | lu |
| 2 | R. H. Small, « Vented-Box Loudspeaker Systems », parties I à IV, *J. Audio Eng. Soc.* 21, 1973 | modèle du bass-reflex, lecture de la courbe d'impédance | payant | lu sur réimpression |
| 3 | W. M. Leach, « Impedance Compensation Networks for the Lossy Voice-Coil Inductance of Loudspeaker Drivers », *J. Audio Eng. Soc.* 52 (4), 2004, p. 358-365 | réseau de correction, exemple sur un 18 pouces | libre (site de l'auteur) | lu |
| 4 | S. Cecchi et al., « Crossover Networks: A Review », *J. Audio Eng. Soc.* 71 (9), 2023, p. 526-551 | état de l'art des filtres de raccord | libre | lu |
| 5 | A. N. Thiele, « Loudspeakers in Vented Boxes », *J. Audio Eng. Soc.* 19, 1971 | origine du modèle | payant | existence |
| 6 | R. H. Small, « Direct-Radiator Loudspeaker System Analysis », *J. Audio Eng. Soc.* 20, 1972, p. 383-395 | paramètres, mesure des facteurs de qualité | payant | existence |
| 7 | D. B. Keele, « Low-Frequency Loudspeaker Assessment by Nearfield Sound-Pressure Measurement », *J. Audio Eng. Soc.* 22 (3), 1974, p. 154-162 | mesure en champ proche (E5) | payant | existence |
| 8 | J. D'Appolito, *Le haut-parleur : manipulations et mesures électroacoustiques*, Publitronic-Elektor, 1999 | mesures, en français | bibliothèque | existence |
| 9 | Klippel GmbH, note d'application AN 42, « Tolerances of Resonance Frequency f_s » | dérive des paramètres avec le niveau | libre | lu |
| 10 | J. Mulcahy, *Room EQ Wizard*, aide en ligne, « Impedance Measurement » | méthode de mesure employée | libre | lu |

Ne présenter comme « lues » que celles que tu auras lues. Les références 1, 3 et 4
suffisent à porter la bibliographie commentée ; 2 se lit pour son paragraphe sur
la mesure.

## Annexe C — D'où viennent les nombres

- Section 3 : scripts de la recherche chiffrée (onze stratégies, tolérances,
  dérives) et prototype de quarante lignes, écrits séparément. Concordance
  vérifiée sur le catalogue, le filtre adapté et le filtre corrigé : mêmes écarts
  de forme, mêmes bosses, mêmes impédances d'entrée, même rendement.
- Charges : `modele_hp.Z_bassreflex8` (R_e 5,4 Ω, L_e 1,9 mH, R_es 100 Ω, f_s 40 Hz,
  Q_ms 6,1, α 3, f_b 35 Hz, Q_l 7) ; bloc médium avec deux pavillons de 8 Ω
  derrière 6,8 µF.
- Bobines : loi de Brooks, m ≈ 1760·(L/r)^1,5, vérifiée à l'audit.
- Rien n'a été modifié dans `analyse/` pour cette étude.
