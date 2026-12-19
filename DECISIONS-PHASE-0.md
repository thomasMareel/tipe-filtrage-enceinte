# Décisions de phase 0 — registre des choix gelés

> **Registre ouvert le 2026-09-13.** Ce fichier est le seul endroit du dépôt où
> une décision de cadrage est *gelée*. Il est destiné à être rempli, daté et
> signé par Thomas. Tant qu'une décision y porte `[[à remplir]]`, elle n'est pas
> prise — et la porte de validation de la phase 0 reste fermée.

> **Note de l'audit du 02/12/2026.** (1) **Aucune décision de ce registre n'est
> signée** : D2, l'option E de D5, D6 et D9 sont *tranchées* ou *provisoires*, pas
> *gelées* au sens de la règle ci-dessous ; les signer coûte quelques minutes.
> (2) Les dates SCEI sont désormais **officielles** : étape 1 du **14 janvier 9 h au
> 4 février 2027 14 h** (là où ce document écrit « mi-janvier »). (3) **Deux
> contradictions internes restent à arbitrer par Thomas** : la borne de niveau fort
> « ≈ 41 V eff » issue de D6 dépasse le plafond de 20 V eff du livret (à 41 V, un
> condensateur en dérivation verrait jusqu'à ≈ 320 V crête, au-dessus des 250 V DC
> exigés) ; et le repli « condensateurs électrolytiques bipolaires » (≈ 32 V AC) est
> incompatible avec cette même règle des 250 V, sauf au niveau faible. (4) Le
> critère n° 6 « coût système », le critère n° 8 « robustesse » et le satellite
> énergie sont **à reprendre** depuis le montage voie par voie. Détail et calculs :
> `audit/AUDIT-2026-12-02.md`.

> **Décisions du 09/12/2026 (Thomas) — voir D11 et D12 en fin de registre.** Le
> sujet reste le raccord des deux voies ; l'exposé détaille la voie grave, la voie
> médium n'apparaît qu'en conclusion. Le calcul se fait sur MATLAB, par des scripts
> écrits par Thomas : là où ce registre renvoie à la chaîne Python (`optim.py`,
> `verif_sommation.py`…), lire « calcul de contrôle fait par Claude ».

## La règle du jeu

1. **Une décision inscrite ici est gelée.** À partir de sa date de signature,
   elle ne se rediscute plus dans les autres fichiers : `FEUILLE-DE-ROUTE.md`,
   `REFERENCE-TECHNIQUE.md`, `NOTES-TIPE.md`, `MCOT.md` et les supports la
   *citent*, ils ne la *redéfinissent* pas.
2. **Toutes les décisions doivent être gelées avant la première mesure
   comparative** (phase 4, comparaison catalogue / optimisé / actif). Les
   décisions D1, D2, D4, D5 doivent l'être plus tôt encore : elles entrent dans
   la fonction de coût de la phase 3. D7 et D8 doivent l'être avant la première
   figure et avant le premier ajustement.
3. **Une décision peut être changée** — la science n'est pas une promesse. Mais
   tout changement doit être : (a) inscrit dans le *Journal des modifications*
   en fin de fichier, (b) **daté**, (c) **justifié par un argument qui ne soit
   pas le résultat obtenu**, et (d) **mentionné à l'oral**. Un jury valorise un
   candidat qui dit « j'ai changé de critère en novembre parce que j'ai compris
   que le premier ne mesurait pas l'effet étudié » ; c'est de l'esprit critique.
4. **Ce qui ruine la comparaison, c'est de changer une décision après avoir vu
   les mesures.** Déplacer une bande, une pondération ou un critère une fois les
   courbes tracées revient à choisir le vainqueur puis à écrire le règlement.
   C'est la seule faute réellement disqualifiante de ce projet, et elle est
   invisible dans un rapport : d'où ce registre daté.
5. **Aucun chiffre non mesuré n'entre ici sans étiquette.** Les conséquences
   chiffrées ci-dessous proviennent de `REFERENCE-TECHNIQUE.md` (section citée à
   chaque fois) et sont **calculées**, sur 8 Ω résistif ou sur un modèle de
   haut-parleur *typique* jamais mesuré. Rien n'a encore été mesuré sur
   l'enceinte de Thomas.

### Comment remplir

Pour chaque décision : lire l'énoncé, comparer les options, puis écrire la
réponse dans le champ `DÉCISION`, la date du jour dans `date`, et les initiales
dans `signé`. Une décision peut être prise *contre* la recommandation : c'est
même l'intérêt du format, à condition d'écrire pourquoi dans le champ `motif`.

### Tableau de bord

| # | Décision | Ce qu'elle commande | À geler avant | Statut |
|---|---|---|---|---|
| D1 | Définition de $f_c$ | Le critère « précision de $f_c$ », la porte ±5 % de la phase 4 | Phase 3 | **Recommandation appliquée** dans les documents et le code depuis le 13/09/2026 (croisement des deux voies) — **gel non signé** `[[à signer]]` |
| D2 | Cible de sommation (Butterworth 2 / LR2) | **La fonction de coût entière**, le câblage, les valeurs de composants | 1ᵉʳ achat de composants du filtre, et MCOT | **TRANCHÉE le 15/11/2026 (Thomas) : Butterworth 2**, voie médium inversée ; le report du 13/09/2026 est levé ; motif : près de moitié moins de cuivre, budget cohérent pour comparer actif (ALI) et passifs — signature `[[à signer]]` |
| D3 | Les deux niveaux d'écoute | Le critère « robustesse », la tenue en tension, la sécurité | Phase 4 | `[[ouvert]]` |
| D4 | Les 8 critères de comparaison | Toute la conclusion du TIPE | 1ʳᵉ mesure comparative | `[[ouvert]]` |
| D5 | Bande et pondérations de la fonction de coût | Le design optimisé lui-même | Phase 3 | `[[ouvert]]`, sauf l'**option E** (montage de la contrainte $\min\lvert Z_{in}\rvert \ge 4\ \Omega$) : **voie par voie**, un canal du E-800 par filtre — Thomas, 15/11/2026 ; et le **terme par voie** : écart à une cible de Butterworth qui porte son niveau, 40 – 250 Hz — Thomas, 19/12/2026, non signé |
| D6 | $r_{max}$ de la self | Le budget cuivre, les pertes, le critère « robustesse » | Achats phase 4 | **Provisoire, 15/11/2026 (Thomas)** : $r_{max} = 1{,}5\ \Omega$, $J_{max} = 3$ A/mm², **2 selfs à prise intermédiaire** ; $J_{max}$ s'applique au niveau fort de D3, borné à ≈ 211 W permanents par canal ; à confirmer au devis de fil |
| D7 | Gabarit 4/3 des figures et des slides | Toutes les figures des phases 2 à 4 | 1ʳᵉ figure | **Recommandation appliquée** de fait (decks et figures en 1024 × 768 depuis la refonte v2 ; le 4/3 est imposé par le SCEI) — **gel non signé** `[[à signer]]` ; `criteres_geles.json` ne porte pas encore D7 |
| D8 | Type de caisse du sub (**constat**) | Le modèle à ajuster en phase 2, la sécurité au niveau fort, la sommation acoustique | Phase 1 | **RÉPONDUE le 16/09/2026 — bass-reflex, deux évents** |
| D9 | Filière et positionnements thématiques | Le binôme d'examinateurs | Étape 1 SCEI | **Filière PT et TIPE individuel : répondu le 15/11/2026 (Thomas)** ; positionnements et titre `[[ouvert]]` |
| D10 | Professeur encadrant | **La note elle-même** | Rentrée sept. 2026 | **M. Chevalier, 16/09/2026** |
| D11 | Plan de l'étude | Ce que l'exposé détaille, ce qu'il ne montre qu'en conclusion | MCOT (étape 1 SCEI) | **DÉCIDÉE le 09/12/2026 (Thomas)** : sujet = le raccord ; exposé = la voie grave ; voie médium en conclusion — signature `[[à signer]]` |
| D12 | Outil de calcul | Qui écrit le programme, ce qui pourra être présenté comme personnel | 1ᵉʳ calcul sur une mesure | **DÉCIDÉE le 09/12/2026 (Thomas) : MATLAB seul**, scripts écrits par lui — signature `[[à signer]]` |

---

## D1 — Définition de $f_c$

### Énoncé

Le même filtre admet **quatre** « fréquences de coupure » qui ne coïncident pas
dès que la self a une DCR ou que la charge n'est pas résistive
(REFERENCE-TECHNIQUE.md § 04.1). Tant qu'une seule n'est pas gelée, le critère
« précision de $f_c$ » de `FEUILLE-DE-ROUTE.md` et la porte de validation de la
phase 4 (±5 %) sont inutilisables. Il faut en outre geler la **convention de
seuil** utilisée pour les repères à $-3$ dB.

### Options et conséquences chiffrées

Filtre de référence pour toute cette comparaison : catalogue E12
$L_1 = 18$ mH, $C_1 = 150$ µF, d'où $f_0 = 96{,}86$ Hz et $Q = 0{,}7303$ sur
8 Ω (§ 04.1).

| Option | $f_c$ désigne | Valeur sur 8 Ω, $r=0$ | Quand la DCR passe de 0 à 2 Ω (§ 04.1) | Sur la charge typique (§ 04.2, § 01.8) |
|---|---|---|---|---|
| **A** | le pôle $f_0 = 1/(2\pi\sqrt{L_1C_1})$ | 96,86 Hz | 96,9 → 108,3 Hz (**+11,8 %**) | non défini : la charge n'est pas résistive |
| **B** | le $-3$ dB du passe-bas, rapporté au **0 dB absolu** | 99,93 Hz | 99,9 → 81,5 Hz (**−18 %**) | 104,1 Hz (+4,2 %, § 01.8) |
| **C** | le $-3$ dB du passe-bas, rapporté au **gain de bande** $K$ | 99,93 Hz | 99,9 → 110,3 Hz (**+10 %**) | — |
| **D** | le **croisement des deux voies** : l'unique $f\in[40;250]$ Hz telle que $\lvert H_{PB}G_{sub}\rvert = \lvert H_{PH}G_{med}\rvert$ | 96,86 Hz | 96,86 → 96,05 Hz (**−0,8 %**) | 96,66 → 102,95 Hz (**+6,5 %**) |

Lecture (§ 04.1) : pour une **même réalité physique** — une DCR de 2 Ω —, les
options B et C annoncent $-18\ \%$ et $+10\ \%$. L'écart n'est pas une erreur de
calcul, c'est la convention. L'option D, elle, ne bouge que de 0,8 % : elle
sépare proprement ce que la DCR fait réellement (une **perte d'insertion** $K$
et un déplacement du pôle) d'un déplacement du raccord qui n'a pas lieu.

**Convention de seuil** — les deux couples de valeurs qui circulent dans le
projet ne diffèrent **pas** par un arrondi mais par la convention (revérifié le
2026-09-13 sur une grille de $1{,}5\cdot10^{7}$ points ; contrôle croisé
$f_{PB}\times f_{PH} = f_0^2 = 9381{,}6$ dans les deux cas) :

| Convention de seuil | $-3$ dB passe-bas | $-3$ dB passe-haut |
|---|---|---|
| **Demi-puissance**, $-3{,}0103$ dB (convention de REW et des logiciels de mesure) | **99,93 Hz** | **93,88 Hz** |
| Seuil littéral $-3{,}000$ dB | 99,82 Hz | 93,99 Hz |

> Note de cohérence documentaire **[soldé le 2026-09-13]** : § 04.1 présentait le
> couple 99,8 / 94,0 comme un « arrondi fautif ». C'était inexact — c'est l'autre
> convention de seuil ; `REFERENCE-TECHNIQUE.md` a été corrigé et porte désormais
> les deux conventions. La conclusion de § 04.1 (geler le croisement) est inchangée.

### Recommandation

**Option D (croisement des deux voies), avec la convention de demi-puissance
$-3{,}0103$ dB pour tous les repères $-3$ dB rapportés.** Quatre raisons, toutes
de § 04.1 : (i) c'est la seule définition **insensible à la perte d'insertion**,
une atténuation commune aux deux voies déplaçant les deux « $-3$ dB absolus »
sans rien changer au raccord ; (ii) c'est la seule qui **reste interprétable sur
la charge réelle**, où $\lvert H\rvert$ culmine à $+10{,}8$ dB et où un seuil à
$-3{,}01$ dB tombe 14 dB sous le pic sans plus rien désigner de physique ;
(iii) c'est **la grandeur qui gouverne la somme acoustique**, donc le critère
« fidélité du raccord » ; (iv) elle **se mesure directement** : deux balayages
de Bode, on lit l'intersection.

Le pôle $f_0$, le $-3$ dB/0 dB et le $-3$ dB/$K$ restent **cités comme repères**
— ils sont utiles, en particulier $f_0$ pour la propagation d'incertitude — mais
aucun n'est « la définition retenue ».

### Ce que la décision déclenche (une fois signée)

- ~~Aligner la convention **C1** de `REFERENCE-TECHNIQUE.md § 07.0`~~ —
  **fait le 2026-09-13** : § 07.0, § 07.7, § 08.5 et le bloc « retenir » de la
  section 07 désignent désormais le croisement, les autres fréquences étant des
  repères nommés. Il reste à **dater et signer** la décision ci-dessous.
- Aligner `FEUILLE-DE-ROUTE.md` (lignes « Définition de $f_c$ » de la phase 0 et
  de la phase 4).
- Reformuler la porte de validation de la phase 4 : ±5 % **sur le croisement**,
  prédit avec les valeurs **mesurées** de $L$ et $C$ (voir D6 et l'incertitude
  ci-dessous).

**Rappel d'incertitude à écrire par couple, jamais en nombre seul** (§ 04.9) :
$u(f_0)/f_0 = \tfrac12\sqrt{(u_L/L)^2 + (u_C/C)^2}$, soit pour $L$ et $C$ à
±10 % : **4,1 % en incertitude-type** (loi rectangulaire, convention GUM — c'est
celle qui se compare au Monte-Carlo) et **+11,1 % / −9,1 % en borne au pire cas**
(≈ ±10 % au premier ordre). *Corrigé le 02/12/2026 : le « 7,1 % en borne au pire
cas » écrit ici était la somme quadratique des demi-largeurs, pas une borne.*

> **État au 30/09/2026** : la recommandation (option D, demi-puissance) est **déjà
> appliquée** dans `REFERENCE-TECHNIQUE.md` § 04.1, § 07.0 et § 08.5, dans
> `NOTES-TIPE.md`, dans les diapositives et dans le code ; elle n'est **pas gelée**
> pour autant. Si Thomas retient une autre option, ce sont ces documents qui se
> réalignent sur la décision, pas l'inverse.
>
> **DÉCISION : [[à remplir]]** — date : `[[JJ/MM/AAAA]]` — signé : `[[TM]]`
> — motif si l'option retenue diffère de la recommandation : `[[...]]`

---

## D2 — Cible de sommation : Butterworth 2 ou somme plate (Linkwitz-Riley 2) ?

### Énoncé

**C'est la décision la plus structurante du registre : elle commande la fonction
de coût, donc le design optimisé lui-même, donc les composants achetés.** Il
existe aujourd'hui une **incohérence à lever** dans le dépôt (§ 04.3) :
`FEUILLE-DE-ROUTE.md` écrit « écart RMS de la somme des deux voies **à la cible
plate** » (critère « fidélité du raccord ») et « cible : somme des deux voies
**plate** » (phase 3) — ce qui désigne LR2. Mais le *sanity check* de la phase 3
et toutes les illustrations de `REFERENCE-TECHNIQUE.md` utilisent la cible
**Butterworth**, héritée de la v1. Les deux ne peuvent pas être gelées ensemble.

### Options et conséquences chiffrées (§ 04.3, `verif_sommation.py`)

| | **Butterworth 2** ($Q = 1/\sqrt2$) | **Linkwitz-Riley 2** ($Q = 1/2$) |
|---|---|---|
| $\lvert H\rvert$ de chaque voie à $f_c$ | $-3{,}01$ dB | $-6{,}02$ dB |
| Somme, même polarité | $\lvert S\rvert = 0$ : **trou** | trou |
| Somme, **une voie inversée** | $\sqrt2$ → **+3,01 dB** à $f_c$, +1,68 dB à 50 et 200 Hz | $S = \dfrac{1+x^2}{(1+jx)^2}$ → **0,000 dB partout** |
| Écart de phase entre voies | 0° **à $f_c$ seulement** | 0° **partout** ($H_{PB}$ et $-H_{PH}$ colinéaires) |
| Écart RMS de la somme inversée à une cible **plate**, 40–250 Hz | **2,29 dB** — ce n'est pas un défaut, c'est sa signature | 0 dB par construction |
| Valeurs sur 8 Ω | $L = \sqrt2R/\omega_0 = 18{,}01$ mH, $C = 140{,}7$ µF → E12 **18 mH / 150 µF** | $L = R/(Q\omega_0) = 25{,}5$ mH, $C = Q/(\omega_0R) = 99{,}5$ µF → E12 **27 mH / 100 µF** |
| Inversion de polarité | **obligatoire** | **obligatoire** |

Deux remarques qui pèsent dans le choix :

- Les deux couples E12 ont **le même produit $LC$** (18 × 150 = 27 × 100), donc
  le **même pôle** $f_0 = 96{,}9$ Hz : passer de l'un à l'autre ne déplace pas
  le raccord, cela change le **$Q$**, c'est-à-dire la forme.
- Une cible LR2 vaut aussi **plus de cuivre** : 27 mH au lieu de 18 mH sur la
  voie grave, dans un régime où la masse de cuivre suit
  $m^\star = K_{Cu}(L/r_{max})^{3/2}$ (§ 05.8). Le lien avec D6 est direct.
- **Perspective écartée** : LR4 (= B2²) somme à plat **sans** inversion, mais
  demande 4 gros composants par voie en passif — trivial en actif par cascade.
  C'est un argument d'oral, pas un design à construire (§ 04.3).

**Mise en œuvre de l'inversion**, pour l'expérimentateur : permuter les deux
fils d'un des deux haut-parleurs. Obligatoire au 2ᵉ ordre, **interdite** en LR4.
À re-vérifier au micro après câblage : à $f_c$, le bon sens donne une bosse, le
mauvais un trou profond — c'est le test le plus rapide et le plus lisible de
toute la phase 4 (§ 04.3, § 07.5).

### Recommandation

**Option LR2 (somme plate), et amender `REFERENCE-TECHNIQUE.md` et le squelette
Python en conséquence.** Motifs : (a) c'est déjà ce qu'écrivent les deux lignes
de `FEUILLE-DE-ROUTE.md` qui portent le critère n° 1, donc le moins de fichiers
à corriger ; (b) une cible **plate** rend le critère « fidélité du raccord »
directement lisible — un écart RMS à une cible plate se compare à zéro, sans
avoir à retrancher une bosse de +3 dB théorique ; (c) l'écart de phase nul
**partout** (et pas seulement à $f_c$) rend le résultat beaucoup plus robuste au
retard $\tau$ entre haut-parleurs non colocalisés, qui est une inconnue du
projet ([[à mesurer]] au mètre ruban, § 04.2).

**Réserve à assumer si LR2 est retenu** : le *sanity check* de la phase 3 (« sur
8 Ω résistif, l'optimiseur doit retomber sur le filtre catalogue ») change de
cible. Il devra vérifier le retour sur **27 mH / 100 µF**, et non sur
18 mH / 150 µF. C'est une ligne de code et une ligne de feuille de route, mais
l'oublier ferait échouer la porte de validation pour une mauvaise raison.

Si au contraire **Butterworth** est retenu (continuité avec la v1, filtre déjà
décrit dans tous les supports), alors il faut *amender* les deux lignes de
`FEUILLE-DE-ROUTE.md` citées plus haut **avant** le gel, et écrire partout que
la cible de la somme est « Butterworth inversé, +3,01 dB à $f_c$ », dont l'écart
RMS à plat de 2,29 dB est la **signature attendue**, pas une erreur.

> **DÉCISION : REPORTÉE APRÈS LA PHASE 1** — date : `13/09/2026` — décidée par : Thomas
> — motif : la cible sera choisie au vu de la $Z(f)$ réellement mesurée plutôt que sur le
> modèle typique. Ce report est lui-même une décision datée, et il est recevable devant le
> jury : on ne fige pas un cahier des charges sur une charge supposée.
>
> **Conséquence technique, à respecter dès maintenant.** Le report ne doit pas bloquer la
> phase 3 : la cible est donc un **paramètre** du code, pas une constante. `analyse/optim.py`
> expose `cible_nom={'butterworth'|'lr2'|'plate'}` (nom retenu dans le code ; un garde-fou
> refuse explicitement `cible=` avec le bon nom en message) et la fonction de coût est
> évaluable sur chacune ; le *sanity check* sur charge $8\ \Omega$ résistive est exécuté pour les deux cibles
> (retour attendu : 18 mH / 141 µF en Butterworth, 25,5 mH / 99,5 µF en LR2).
>
> **Échéance ferme.** La décision doit être prise et datée ici **avant le premier achat de
> composants** (le choix change la self : 18 mH contre 27 mH, donc la masse de cuivre et le
> prix) et **avant la rédaction du MCOT** (nov.-déc. 2026), qui décrit la démarche.
>
> **À vérifier au passage** : l'incohérence de `FEUILLE-DE-ROUTE.md` (critère « fidélité »
> et phase 3 écrivent « cible plate ») reste ouverte tant que D2 n'est pas tranchée — les
> deux occurrences portent désormais un renvoi explicite vers cette décision.

> **DÉCISION : BUTTERWORTH 2 ($Q = 1/\sqrt2$), voie médium inversée** — date :
> `15/11/2026` — décidée par : Thomas — signé : `[[TM]]`
> — motif (Thomas, 15/11/2026) : **près de moitié moins de cuivre qu'en LR2, pour que le
> budget reste cohérent et permette de comparer la référence active (ALI) et les filtres
> passifs.**
>
> **Le report du 13/09/2026 est levé avant la phase 1.** L'échéance qu'il s'était donnée
> (« avant le premier achat de composants du filtre et avant le MCOT », soit début
> décembre 2026) arrive avant les premières mesures : la cible est donc choisie sur ses
> propriétés, pas sur la $Z(f)$ mesurée. Ce qui en découle, et qui est appliqué partout
> depuis le 15/11/2026 :
>
> - **cible de la somme** : « Butterworth inversé », **+3,01 dB à $f_c$** et +1,68 dB à 50
>   et 200 Hz. Son écart RMS de **2,29 dB** à une cible plate (40–250 Hz) est sa
>   **signature attendue**, pas un défaut : le critère « Fidélité du raccord » mesure
>   l'écart à **cette** cible, plus à une cible plate (`FEUILLE-DE-ROUTE.md` amendé) ;
> - **filtre de référence et *sanity check*** : 18 mH / 150 µF sur 8 Ω, c'est-à-dire le
>   filtre catalogue lui-même — catalogue et design optimisé visent **la même cible**, ce
>   qui rend leur comparaison directe ;
> - **inversion de polarité obligatoire** (2ᵉ ordre) : par convention, la **voie médium**
>   (permuter les deux fils du bloc médiums), à vérifier au micro — à $f_c$, le bon sens
>   donne une bosse, le mauvais un trou profond ;
> - **côté cuivre** : la self de grave reste à 18 mH (et non 27 mH en LR2), soit environ
>   46 % de cuivre en moins à $r_{max}$ égal, car $(18/27)^{3/2} = 0{,}54$ (D6).

---

## D3 — Les deux niveaux d'écoute de référence

### Énoncé

Fixer un niveau « faible » et un niveau « fort », qui serviront au critère
« robustesse » (dérive thermique entre les deux) et à toutes les mesures des
phases 1 et 4. Il faut fixer **où** se définit un niveau, **sa valeur en
tension**, et **la puissance moyenne correspondante**.

### Où se définit un niveau (convention C5, § 07.0 et § 07.8)

**Tension efficace mesurée au multimètre, sur une sinusoïde à 100 Hz,
directement aux bornes du haut-parleur** — *pas* à la sortie de l'ampli. Ce
point n'est pas cosmétique : en passif, la tension de sortie de l'ampli est **en
amont du filtre** et le haut-parleur en voit moins ($-3$ dB au raccord, plus les
pertes DCR) ; en bi-amplification, la sortie de l'ampli **est** la tension aux
bornes du haut-parleur. Définir le niveau à la sortie de l'ampli donnerait donc
moins de puissance au passif qu'à l'actif — biais direct sur un critère qui
mesure précisément un effet thermique. La tension de commande de l'ampli
devient une **conséquence**, différente pour chaque filtre, et on la consigne.

*Alternative acceptable si elle est écrite ici* : égaliser sur le niveau
acoustique en champ proche à 100 Hz.

### Options et conséquences chiffrées (§ 07.8, § 07.11, § 04.2, § 04.5)

| Niveau | Tension aux bornes du HP | $P$ sur 8 Ω | SPL en champ proche¹ | Énergie d'un balayage de 5,46 s | Remarque |
|---|---|---|---|---|---|
| **faible** | 2 V eff | 0,5 W | **112 dB** | 2,7 J → **< 1 K** : la bobine ne chauffe pas | Bouchons **déjà obligatoires** |
| **fort (a)** | 9 V eff | 10 W | 125 dB | ~55 J | = le $P_{ref}$ de la fonction de coût (§ 04.5) |
| **fort (b)** | 20 V eff | 50 W | 132 dB | **273 J** → +11 K (bobine 60 g) à +68 K (bobine 10 g) | Plafonné par le SPL max du micro [[à vérifier]] |

¹ Sensibilité supposée 95 dB/2,83 V/m — **ordre de grandeur typique, non mesuré**.

**Ce que le niveau fort décide.** Le cuivre suit
$R_e(T) = R_e(T_0)[1 + \alpha(T-T_0)]$ avec $\alpha = 3{,}93\cdot10^{-3}$ K⁻¹ :
+4 % pour +11 K, +8 % pour +20 K, +20 % pour +50 K (§ 07.8). Un niveau fort trop
bas rend le critère « robustesse » **non discriminant** ; un niveau fort trop
haut fait que **le balayage lui-même fait dériver $Z(f)$** pendant qu'on le
mesure. D'où le protocole obligatoire : $R_e$ relevée en **quatre fils** avant
et après chaque balayage fort, chronomètre déclenché à l'arrêt du signal, trois
lectures extrapolées à $t = 0$ ; l'écart fait partie du résultat.

### Contraintes de sécurité — non négociables (§ 07.11, § 04.2)

- **Surtension du LC sur la charge réelle.** Le composant shunt voit
  $\lvert V\rvert/V_{in}$ croissant avec $\lvert Z\rvert$ : ×1,00 sur 8 Ω, ×1,39
  sur 14 Ω, ×2,79 sur 30 Ω, ×4,59 sur 50 Ω, **×5,50 sur 60 Ω** (maximum sur
  20–300 Hz, calculé sur 18 mH / 150 µF). Au niveau fort de **20 V eff sur
  $\lvert Z\rvert = 50$ Ω, cela fait 92 V eff, soit 130 V crête** aux bornes
  d'un composant. À pleine puissance ampli, le majorant monte à **218 V crête**
  sur $C_1$ (§ 04.2). Règle : tant que $Z(f)$ n'est pas mesurée, marge ×6 →
  condensateurs **250 V DC / 160 V AC minimum**, et vérifier que la
  spécification lue est bien la tension **alternative permanente** (sur un MKP,
  un « 100 V » est presque toujours du continu ; la tenue en alternatif
  permanent est typiquement 60 à 65 V eff). **Les « 100 V » de la v1 sont
  insuffisants.**
- **Borne basse de balayage — la caisse EST bass-reflex** (D8, constat du
  16/09/2026, deux évents) : au niveau fort, **aucun contenu sous l'accord** —
  `Start` REW $\ge 2f_b$, **sans exception**, avec le $f_b$ **mesuré** en
  phase 1 — au passage par zéro de la phase entre les deux pics (et non à
  l'argmin du creux), ou pris de l'ajustement — et non un chiffre de catalogue (un 18″ est typiquement
  accordé vers 30–40 Hz, mais ce n'est pas une mesure). Sous $f_b$ la membrane
  n'est plus chargée par les évents et l'excursion devient maximale : c'est le
  seul geste du projet qui puisse **détruire mécaniquement** le haut-parleur.
  Corollaire : l'exploration sous $f_b$, **nécessaire** en phase 1 pour relever
  le premier pic d'impédance, se fait **au niveau faible uniquement**.
  Vérification visuelle du débattement avant chaque balayage fort, et avant
  chaque balayage descendant sous $f_b$ quel que soit le niveau.
- **Oreilles** : bouchons obligatoires **y compris au niveau faible** (112 dB
  SPL en champ proche dès 0,5 W), personne dans l'axe pendant les balayages
  forts, pas de tête à moins de 1 m du 18″.
- **Limiteur du E-800** : il reste enclenché comme filet de sécurité, **mais un
  limiteur qui agit rend la chaîne non linéaire et invalide la mesure de
  fonction de transfert**. Toute mesure pendant laquelle la LED limit/clip
  s'allume est écartée et refaite plus bas ; l'état de la LED est consigné pour
  chaque balayage. Idéalement, régler le niveau « fort » 3 dB sous le seuil
  d'action constaté.
- **Ordre des amplitudes** : toujours du faible vers le fort, et toujours le
  test sur résistance 8 Ω avant le haut-parleur.

### Recommandation

**Faible = 2 V eff (0,5 W/8 Ω) ; fort = 9 V eff (10 W/8 Ω)**, aux bornes du
haut-parleur, sinus 100 Hz. Motif : 9 V aligne le niveau fort sur le
$P_{ref} = 10$ W déjà utilisé par le terme de pertes de la fonction de coût
(§ 04.5), ce qui évite d'avoir deux puissances de référence dans le mémoire ;
et 125 dB en champ proche reste sous le SPL maximal d'un micro de mesure
courant, là où 132 dB ne l'est probablement pas.

**Conditionnement thermique associé, à geler avec** : bruit rose au niveau fort
pendant une durée fixée — proposition **5 min** — avant les balayages « bobine
chaude », $R_e$ relevée avant et après (§ 07.8, étapes 2b/2c).

**Honnêteté à préparer dès maintenant** (§ 07.8) : 10 W sur un 18″ professionnel
est une fraction faible de sa puissance admissible, et la dérive attendue peut
produire sur le critère un écart **plus petit que le seuil de répétabilité**. On
simule donc **avant la session**, avec le modèle T-S de la phase 2, l'écart RMS
prédit pour $R_e$, $1{,}08\,R_e$ et $1{,}20\,R_e$ ; si l'écart prédit est sous le
seuil de départage, on l'annonce **avant** de mesurer et la mesure servira à
poser une **borne supérieure**, pas à trancher. Dire cela à l'oral vaut mieux
que de monter le niveau après coup pour « faire sortir » un effet.

> **DÉCISION — niveau faible : [[à remplir]] V eff ([[...]] W)**
> **niveau fort : [[à remplir]] V eff ([[...]] W)** — **borne venue de D6 (15/11/2026)** :
> au plus ≈ 41 V eff, soit ≈ 211 W permanents par canal, pour que les selfs de 1,5 Ω
> restent sous $J_{max} = 3$ A/mm²
> **conditionnement : [[...]] min de bruit rose**
> date : `[[JJ/MM/AAAA]]` — signé : `[[TM]]`

---

## D4 — Les huit critères de comparaison

### Énoncé

Geler la liste des critères, leur définition et leur poids relatif. **Aucun
critère ne doit être ajouté ou retiré après les premières mesures
comparatives** : c'est ce qui rend la conclusion honnête. Le bon moment pour
amender la liste, c'est **maintenant**.

### La liste à geler (reprise de `FEUILLE-DE-ROUTE.md`)

| # | Critère | Définition | Moyen de mesure | Statut proposé |
|---|---|---|---|---|
| 1 | **Fidélité du raccord** | Écart RMS (dB) de la somme des deux voies à la cible (D2), bande 40–250 Hz, protocole § 07.9 | Micro + REW, champ proche | **Principal** |
| 2 | Précision de $f_c$ | $\lvert f_c$ réalisée $- 100$ Hz$\rvert$, $f_c$ au sens de D1 | Bode électrique puis acoustique | **Déclassé** (voir ci-dessous) |
| 3 | Pertes d'insertion | dB et W perdus en bande passante à puissance donnée | $V$/$I$ au banc, DCR | Principal |
| 4 | Consommation au repos | W de la chaîne complète sans signal | Wattmètre de prise | Principal |
| 5 | Coût marginal | € de composants, ampli existant considéré acquis | Factures | Principal |
| 6 | Coût système | € du système complet équivalent (scénario stéréo) | Devis | Principal |
| 7 | Encombrement / matière | Masse (kg) et volume (L) du filtre, cuivre utilisé | Balance, mètre | Principal |
| 8 | Robustesse | Dérive de $f_c$ et de l'écart RMS entre les deux niveaux gelés (D3) | Mesures aux 2 niveaux | Principal |

### Le point établi par l'audit : le critère n° 2 ne mesure presque pas l'effet étudié

Sur la charge réelle, la grandeur sensible **n'est pas $f_c$, c'est la forme de
la réponse**. Chiffres (§ 01.8, filtre catalogue E12, charge en caisse close
$\alpha = 1$, pic d'impédance dans la bande) :

| Grandeur | Sur 8 Ω résistifs | Sur la charge réelle |
|---|---|---|
| $-3$ dB du passe-bas | 99,9 Hz | 104,1 Hz (**+4,2 %**) |
| $f_c$ au sens du croisement (§ 04.2, charge typique, $r = 1$ Ω) | 96,66 Hz | 102,95 Hz (**+6,5 %**) |
| Gain maximal en bande | 0 dB | **+14,4 dB à 73 Hz** |
| Écart RMS sur 40–250 Hz | — | **4,7 dB** |

Autrement dit : le critère n° 2 bouge de **quelques pour cent** là où le critère
n° 1 bouge de **plusieurs décibels**. **L'effet étudié vit dans le critère
n° 1.** Et le résultat est encore plus net en incertitude (§ 04.9) : sur $f_c$,
la charge (+6,5 %) et les tolérances de composants (4,1 % en incertitude-type, ±10 % en borne) pèsent **du même
ordre** — il est donc **faux** de dire que $Z(f)$ domine sur ce critère-là. Sur
la forme, en revanche, l'écart RMS passe de 0,46 dB (8 Ω) à 4,29 dB (charge
typique), soit +3,8 dB, quand *toutes* les sources d'incertitude réunies ne le
dispersent que de ±0,26 dB : un facteur 15. La formulation qui résiste à un jury
est celle-là : **$Z(f)$ est un biais, les tolérances sont une dispersion** — un
biais ne s'annule pas en moyenne et ne se corrige qu'en le mesurant puis en
optimisant dessus.

**Mais le critère n° 2 ne doit pas être supprimé** : § 01.8 établit qu'il garde
tout son sens **comme révélateur de la DCR**, et non de $Z(f)$. Sur 8 Ω, une DCR
de 1 Ω déplace le $-3$ dB rapporté à la bande passante de $+5{,}5$ %, pour une
perte d'insertion de $-1{,}02$ dB.

### Recommandation

Geler les **huit** critères, avec **trois amendements**, tous inscrits
maintenant :

1. **Déclasser le critère n° 2** en indicateur secondaire, et le renommer pour
   dire ce qu'il mesure vraiment : « précision de $f_c$ — **révélateur de la
   résistance série**, non de $Z(f)$ ».
2. **Ajouter au critère n° 1 l'écart maximal à la cible (dB)** :
   $\max_k \lvert \tilde L(f_k) - \bar{\tilde L}\rvert$. Coût nul — § 07.9
   prescrit déjà de le rapporter — et il capte ce qu'un RMS dilue : *« un trou
   étroit au raccord pèse peu dans un RMS »*. C'est la grandeur qui, sur charge
   réelle, passe à +14,4 dB.
3. **Geler la définition complète du critère n° 1** telle que § 07.9 l'écrit,
   sans y revenir ensuite :

| Élément du critère n° 1 | Valeur gelée (§ 07.9, § 07.0) |
|---|---|
| Bande | **40–250 Hz** (C3) |
| Grille | logarithmique, **24 points/octave**, soit $N = 64$ |
| Niveau de référence | $L_0$ = moyenne sur la bande (le niveau absolu est libre, **la forme seule est jugée**) |
| **Plancher** $\Lambda$ | **20 dB** sous le maximum de bande, appliqué **avant** tout calcul |
| Arrondi | **0,1 dB** (C4) |
| Répétitions | **3** par configuration |
| Seuil de départage | $t_{0{,}975;4}\,s\sqrt{2/n} \approx 2{,}3\,s$ ; en deçà, on écrit « non départagés » **et on le dit à l'oral** |

Le plancher $\Lambda$ n'est pas un détail : sans lui, un zéro de transmission
dans la bande rend l'estimateur discret erratique — la même courbe analytique
donne **1027 dB** à 12 pts/octave, 7,3 dB à 24 pts/octave et **375 dB** à
96 pts/octave, contre 6,0 / 5,9 / 5,9 dB avec le plancher. Le choix de $\Lambda$
n'est pas neutre non plus (15 dB → 5,0 dB ; 20 dB → 5,9 dB ; 30 dB → 7,0 dB),
d'où le gel. **À vérifier en phase 0** : que le plancher de bruit effectif de la
mesure soit bien à plus de 20 dB sous le niveau de bande ; sinon le critère est
déclaré « saturé » et on le dit.

**Règle de câblage attachée au critère** (§ 07.8, la plus importante de la
section) : dans un filtre passif parallèle du 2ᵉ ordre, les deux branches se
chargent mutuellement et forment ensemble la charge réelle. **Toutes les
branches et tous les haut-parleurs restent connectés en permanence ; entre deux
mesures, on ne déplace que le micro.** Débrancher la voie médium pour mesurer le
sub introduirait une erreur systématique, silencieuse, et portant exactement sur
l'objet du TIPE.

> **DÉCISION : [[à remplir]]** (liste des 8 critères gelée telle quelle / avec
> les amendements 1-2-3 / autre : préciser)
> date : `[[JJ/MM/AAAA]]` — signé : `[[TM]]`

---

## D5 — Bande et pondérations de la fonction de coût

> **Note du 16/12/2026 (Claude) — rien n'est gelé par cette note.** Depuis D11 et
> D12, le calcul se fait voie par voie sur MATLAB ; les énoncés
> (`matlab/LISEZMOI.md` § 6 et 7) n'utilisent qu'**un terme** de la fonction
> ci-dessous, l'écart de chaque voie à sa cible, avec une définition **provisoire** :
> moyenne quadratique, sur 40 – 250 Hz, de la différence en dB entre la réponse et
> la cible de Butterworth à 100 Hz, la cible du passe-bas étant abaissée de la perte
> en continu $R_e/(R_e + r)$. Ni plancher de 20 dB, ni pondération.
> **Défaut constaté ce jour** : la variante « niveau libre » (moyenne de l'écart
> retirée), utilisée dans la présentation du 03/12/2026, est mal posée pour un
> passe-haut — sur une courbe fabriquée elle retient 1 mH / 10 µF, une pente pure
> située 10 dB sous la cible (test `analyse/tests/test_controle.py`, classe
> `TestCritere`). Juger la seule somme des deux voies est mal posé aussi : un fil à
> la place du passe-bas la satisfait. **À trancher par Thomas** (`ETAT.md` § 4,
> point 7), avant la première courbe mesurée. — **Tranché le 19/12/2026 : voir
> la décision ci-dessous.**

> **DÉCISION (terme par voie) : l'écart à une cible qui porte son niveau** — date :
> `19/12/2026` — décidée par : Thomas (« On garde ta définition provisoire pour le
> critère ») — signé : `[[à signer]]` — motif : `[[à écrire par Thomas]]`
>
> **Avant toute mesure** : aucune courbe de l'enceinte n'existe à cette date. La
> définition a été **proposée par Claude** le 16/12/2026 ; Thomas la retient.
>
> **Ce qui est retenu, mot pour mot** (c'est ce que font les énoncés
> `matlab/LISEZMOI.md` § 6 et 7) :
>
> - **bande** : 40 – 250 Hz, sur les points de la courbe mesurée (pas de
>   rééchantillonnage) ;
> - **cible** : Butterworth d'ordre 2 à 100 Hz (D2). Pour le **passe-bas**,
>   $1/(1 + \sqrt2\,jx - x^2)$ avec $x = f/100$, **abaissé de la perte en continu**
>   $R_e/(R_e + r)$ ; pour le **passe-haut**, $-x^2/(1 + \sqrt2\,jx - x^2)$, **sans
>   perte** (un condensateur en série ne dissipe rien en continu) ;
> - **écart** : moyenne quadratique, sur ces points, de la différence en dB entre
>   le module de la réponse et celui de la cible. La moyenne de l'écart **n'est pas
>   retirée** ; ni plancher, ni pondération.
>
> **Ce que la décision ne tranche pas** : les cinq pondérations et les autres termes
> de la fonction ci-dessous (l'écart de la **somme** des deux voies, calculé dans les
> énoncés à niveau global libre, n'est pas couvert) ; la valeur de $r$ (1,5 Ω,
> provisoire, D6) ; la façon de lire $R_e$ sur la courbe mesurée — $R_e$ identifié,
> ou minimum de $|Z|$. Sur la courbe fabriquée les deux coïncident (0,001 dB sur la
> cible) ; sur une vraie courbe, un minimum de $|Z|$ supérieur à $R_e$ de 0,2 à
> 0,4 Ω déplacerait la cible de 0,07 à 0,13 dB (calcul pour $R_e = 5{,}4\ \Omega$) :
> c'est peu, mais à écrire avant la première courbe.
>
> **Non reporté** dans `analyse/criteres_geles.json` : ce fichier décrit l'ancienne
> fonction à cinq termes de la chaîne Python, et la décision n'est pas signée.

### Énoncé

La fonction de coût de la phase 3 (§ 04.5) s'écrit

$$
J(\mathbf{x}) = w_s\,\mathrm{RMS}_{dB}(S, S^c) + w_v\,\big[\mathrm{RMS}_{dB}(H_{PB},H^c_{PB}) + \mathrm{RMS}_{dB}(H_{PH},H^c_{PH})\big] + w_\varphi\,\mathrm{RMS}_{deg}(\Delta\varphi,\Delta\varphi^c) + w_€\,\text{Prix} + w_W\,P_{Joule}
$$

Il faut geler : la **bande** d'évaluation, la **grille**, l'**hypothèse
implicite de pondération**, les **cinq pondérations** — et, depuis la relecture
du 16/09/2026, le **montage de référence de la contrainte d'amplificateur**.

### Option E — le montage de référence pour la contrainte $\min\lvert Z_{in}\rvert \ge 4\ \Omega$

`analyse/optim.py` sait lire cette contrainte de **trois** façons, et le choix
n'était pas gelé (`montage=` dans le code, marqué `[[à trancher en phase 3]]`) :

| Lecture | Ce qu'elle regarde | Catalogue | Design candidat |
|---|---|---|---|
| `grave` (défaut actuel du code) | la cellule passe-bas seule | **3,29 Ω** | **7,08 Ω** |
| `voie` **(gelée le 15/11/2026)** | le plus petit des deux minimums de voie : chaque canal doit tenir | **3,29 Ω** | **5,27 Ω** (atteint côté médium) |
| `parallele` | les **deux cellules sur un seul ampli** — le cas d'un filtre passif ordinaire | **1,77 Ω** | **3,48 Ω** |

**Pourquoi il fallait le geler.** Tant que le montage n'était pas fixé, rien
n'empêchait d'enfoncer le filtre catalogue avec le chiffre parallèle (1,77 Ω) et
de déclarer le design candidat conforme avec le chiffre voie par voie (5,27 Ω).
C'est exactement la **comparaison à deux étalons** que ce projet s'interdit : la
même règle doit s'appliquer aux deux designs, ou la conclusion ne vaut rien.

**Décision proposée** : geler le montage **voie par voie** (bi-amplification),
parce que c'est le montage dans lequel la référence active est évaluée et parce
que le E-800 a deux canaux. **Et dire, dans le même souffle** : dans le montage
parallèle — qui est le montage physique d'un filtre passif sur un seul ampli —
**aucun des deux designs ne satisfait la contrainte** (1,77 et 3,48 Ω). Ce n'est
pas un détail à taire, c'est une **limite ouverte du design candidat**, et elle
se dit à l'oral. `[[à geler : Thomas tranche, et la date est consignée ici]]`

> **DÉCISION (option E) : montage VOIE PAR VOIE** — date : `15/11/2026` — décidée par :
> Thomas — signé : `[[TM]]`
>
> **C'est le montage physique retenu, pas une convention de calcul** : les deux sorties
> du pré-ampli SX-801 attaquent les **deux entrées distinctes** du E-800 ; un canal
> alimente le filtre passe-bas et le sub, l'autre le filtre passe-haut et le bloc
> médiums (pavillons compris). Chaque canal ne voit donc qu'**une** cellule, et la
> contrainte se lit `voie` : les **deux** minimums doivent dépasser 4 Ω. Sur la charge
> modélisée, le catalogue reste disqualifié (3,29 Ω côté grave), le design candidat passe
> (7,08 Ω côté grave, 5,27 Ω côté médium).
>
> **Conséquences à reporter :**
>
> - le défaut du code est `montage='grave'` (`analyse/optim.py`, fonction `cout`), qui ne
>   regarde que le passe-bas : il doit devenir `'voie'`, la lecture gelée (sans effet sur
>   les résultats actuels, que la chaîne vérifie déjà voie par voie) ;
> - la lecture `parallele` (1,77 et 3,48 Ω) décrit un montage **qui ne sera pas construit**.
>   Elle reste un argument d'oral : un filtre passif ordinaire, sur un seul canal, ne
>   tiendrait pas les 4 Ω du E-800 sur cette charge ;
> - les **deux architectures** (passive et active) utilisent désormais **les deux mêmes
>   canaux** : le satellite énergétique et la réponse « coût système » de `NOTES-TIPE.md`,
>   qui supposaient le passif sur un seul canal, sont **à reprendre** `[[à recalculer]]` ;
> - **égalisation des niveaux** : chaque voie ayant son canal, elle peut se faire au gain
>   du E-800, sans atténuateur résistif (donc sans pertes), à condition de **relever,
>   consigner et bloquer** les deux réglages pour chaque configuration mesurée ; la règle
>   de réglage entre configurations reste à fixer avec D4 `[[à geler]]`.

### Option A — la bande

La bande proposée est 40–250 Hz, grille log-espacée de 64 points (≈ 1/24
d'octave), sous-bande 70–140 Hz pour le terme de phase. **§ 04.8 montre que
l'optimum dépend directement de cette borne haute** :

| Bande de coût | Optimum trouvé | $J$ |
|---|---|---|
| **40–250 Hz** | 27 mH / 10 µF \| 120 µF / 12 mH | 11,04 |
| 40–400 Hz | 33 mH / 10 µF \| 120 µF / 12 mH | 10,43 |
| 40–800 Hz | 33 mH / 10 µF \| 120 µF / 12 mH | 11,59 |
| 40–1600 Hz | **22 mH / 82 µF** \| 120 µF / 15 mH | 11,49 |

Sur 40–250 Hz, $C_1$ **tombe sur la borne basse de la grille** (10 µF ≈ absence
de condensateur) : l'optimiseur signale que sur cette charge la cellule sub tend
vers un **1ᵉʳ ordre**, et viole donc la contrainte « ordre 2 ». L'enjeu n'est pas
cosmétique : 27 mH + 10 µF donne $-15{,}3$ dB à 250 Hz (contre $-15{,}1$ dB pour
27 mH seul) mais **$-22{,}6$ dB à 1 kHz contre $-39{,}8$ dB pour le catalogue**.
Un 18″ qui rayonne encore à $-23$ dB dans sa zone de rupture est un défaut
acoustique réel, **invisible** pour une bande de coût arrêtée à 250 Hz. $C_1$ ne
quitte la butée qu'à partir d'une bande étendue à 1,6 kHz.

Trois remèdes possibles, à trancher :

| Option | Conséquence |
|---|---|
| **A1** — garder 40–250 Hz et **imposer un plancher dur sur $C_1$** (contrainte « ordre 2 » explicite) | Le plus simple ; la bande de coût reste identique à la bande du critère mesuré (C3, § 07.0), qui est elle-même bornée par la validité du champ proche ($\le 280$ Hz pour le 18″) |
| **A2** — élargir la bande de coût à **40–1600 Hz** | L'optimiseur trouve tout seul un vrai 2ᵉ ordre ; mais on **optimise sur une bande plus large que celle où l'on juge**, ce qui doit être déclaré à l'oral |
| **A3** — A1 **et** A2 | Ceinture et bretelles ; l'optimum ne dépend plus d'un choix implicite |

### Option B — les cinq pondérations (§ 04.5)

| Poids | Valeur proposée | Équivalence lisible | Réserve documentée |
|---|---|---|---|
| $w_s$ | **1 dB/dB** | fidélité de la somme (critère n° 1) | — |
| $w_v$ | **1 dB/dB** | forme de chaque voie (protection des médiums, pente du sub) | **Indispensable** : sans lui ($w_v = 0$), la somme seule est dégénérée — une somme plate s'obtient par un LR2 à *n'importe quelle* fréquence, et sur charge réelle par « tout au sub » |
| $w_\varphi$ | 0,05 dB/° (20° ≡ 1 dB) | robustesse hors axe / HP non colocalisés | **Sur-pénalisant d'un facteur ≈ 8** : sur l'axe, 20° entre deux voies d'amplitude égale ne coûtent que 0,13 dB (45° → 0,69 dB ; 90° → 3,01 dB). Le bon calibrage se dérive du décalage acoustique **mesuré** : 0,50 m entre centres → 52° à 100 Hz → 0,93 dB → $w_\varphi \approx 0{,}018$ dB/° |
| $w_€$ | **0,04 dB/€** (25 € ≡ 1 dB) | critère « coût marginal » | — |
| $w_W$ | **1 dB/W** à $P_{ref} = 10$ W | critère « pertes d'insertion » | $P_{ref} = 10$ W est une **puissance conventionnelle sur 8 Ω** ($V_{ref} = 8{,}94$ V), pas la puissance réellement délivrée. Sur la charge réelle, le filtre catalogue dissipe 2,20 W pour ce $P_{ref}$, soit 22 % — cohérent avec l'ordre de grandeur du phénomène |

### Option C — l'hypothèse implicite à énoncer (§ 04.5)

La grille $f_k$ est **log-espacée** : moyenner dessus revient à supposer une
excitation à **énergie constante par fraction d'octave** (bruit rose), et non
par hertz (bruit blanc). Ce choix pondère lourdement le grave et **change le
classement des designs**. Il est défendable — le contenu musical réel est plus
proche du rose que du blanc — mais il doit être **énoncé**, ici et à l'oral.

### Recommandation

- **Bande : option A3.** Plancher dur sur $C_1$ (contrainte « ordre 2 »
  explicite, qui est de toute façon une contrainte du cahier des charges et pas
  une préférence) **et** bande de coût élargie à **40–1600 Hz pour le seul terme
  de forme de la voie sub** $w_v$, en gardant 40–250 Hz pour le terme de somme
  $w_s$ (qui est la bande du critère mesuré). Coût : trois lignes de code.
  Bénéfice : l'optimum ne dépend plus d'un choix de bande non justifié, et le
  défaut acoustique à 1 kHz devient visible pour l'optimiseur.
- **Pondérations** : $w_s = 1$, $w_v = 1$, $w_€ = 0{,}04$ dB/€, $w_W = 1$ dB/W à
  $P_{ref} = 10$ W ; **$w_\varphi$ recalibré sur le $\tau$ mesuré** — à mesurer
  au mètre ruban entre le centre du 18″ et celui du bloc médiums
  ([[à mesurer — cinq minutes, à faire dès maintenant]]), valeur par défaut
  0,018 dB/° si $\tau$ correspond à 0,50 m.
- **Énoncer l'hypothèse « bruit rose »** dans le mémoire et dans les notes de
  l'oral.
- **Protection des médiums : rendre le terme unilatéral sous $f_s$ des
  médiums** (§ 04.5). Le $\mathrm{RMS}_{dB}$ est une métrique à deux côtés qui
  pénalise autant « protège trop » que « protège pas assez » : l'optimum
  120 µF / 12 mH est **pénalisé de 5,4 dB pour mieux protéger les médiums que la
  cible** ($-21{,}4$ dB à 40 Hz contre $-16{,}0$ visés), tandis que le catalogue
  est pénalisé de 4,4 dB pour les sous-protéger. Une métrique qui met ces deux
  cas sur le même plan ne peut pas porter la raison d'être du raccord. Correction
  (trois lignes) : contrainte dure $\lvert H_{PH}\rvert \le \lvert H^c_{PH}\rvert$
  sous $f_s$, RMS à deux côtés conservé en bande passante.

> **DÉCISION — bande : [[à remplir]]** · **pondérations : [[à remplir]]**
> · **hypothèse bruit rose énoncée : [[oui/non]]** · **protection unilatérale :
> [[oui/non]]** — date : `[[JJ/MM/AAAA]]` — signé : `[[TM]]`

---

## D6 — $r_{max}$ de la self

### Énoncé

Choisir la résistance série maximale admissible d'une self de grave. Ce seul
nombre commande **la masse de cuivre, le prix, les pertes, l'échauffement et le
critère « robustesse »** — et, comme le montre § 05.10, une « enveloppe
budgétaire » est en réalité un choix de DCR déguisé.

### Conséquences chiffrées (§ 05.8, § 05.10)

À $L$ fixé, l'optimum sature toujours la contrainte de pertes ($r^\star = r_{max}$)
et la masse minimale vaut $m^\star = K_{Cu}(L/r_{max})^{3/2}$. Pour une self de
**18 mH**, forme de Brooks, cuivre à **25 €/kg** — *ordre de grandeur non sourcé*,
les distributeurs français consultés ne publiant aucun prix au kg
([[à remplacer par un devis avant l'achat de la phase 4]] ; tous les montants en
€ lui sont **strictement proportionnels**) :

| $r_{max}$ (Ω) | $d$ fil (mm) | masse (kg) | prix/self (€) | prix d'un **couple** (€) | insertion /8 Ω | $J$ (A/mm²) | $\Delta T$ 1 min à 350 W | dérive de DCR |
|---|---|---|---|---|---|---|---|---|
| 0,50 | 2,92 | 11,63 | 291 | — ¹ | $-0{,}53$ dB | 0,99 | +0,3 K | +0,1 % |
| 0,75 | 2,27 | 6,38 | 160 | — ¹ | $-0{,}78$ dB | 1,64 | +0,8 K | +0,3 % |
| 1,00 | 1,90 | 4,17 | 104 | **212** | $-1{,}02$ dB | 2,34 | +1,6 K | +0,6 % |
| **1,50** | 1,48 | 2,30 | 57 | **116** | $-1{,}49$ dB | 3,86 | +4,5 K | +1,7 % |
| **2,00** | 1,24 | 1,51 | 38 | **75** | $-1{,}94$ dB | 5,50 | +9,1 K | +3,6 % |
| 3,00 | 0,96 | 0,83 | 21 | **41** | $-2{,}77$ dB | 9,05 | **+24,5 K** | **+9,6 %** |

¹ La colonne « couple » reprend les quatre montants que § 05.10 donne
explicitement pour **deux** selfs de 18 mH ($r_{max}$ = 1 ; 1,5 ; 2 et 3 Ω) ;
les lignes 0,50 et 0,75 Ω n'y figurent pas et ne sont pas extrapolées ici.
Échauffement **adiabatique** sur 1 min
($\Delta T = P_Jt/(mc_p)$, $c_p = 385$ J/kg/K) : c'est un **majorant**, il
néglige toute évacuation vers l'air.

**Attention au nombre de selfs.** La feuille de route demande d'assembler
**deux** filtres (catalogue et optimisé) : c'est **4 selfs**, pas 2. Scénarios
complets à diamètre de fil fixé (§ 05.10) : **92 €** tout en 1,0 mm (3,69 kg,
DCR 2,83 Ω à 18 mH), **205 €** tout en 1,4 mm (8,20 kg, 1,64 Ω), **480 €** tout
en 2,0 mm (19,18 kg, 0,92 Ω) — ce dernier consomme à lui seul la quasi-totalité
du budget de 500 €, avant condensateurs, $R_{ref}$, wattmètre et carte son.

### Les deux contraintes qui bornent la fenêtre (§ 05.8)

- **En haut** (pertes faibles), c'est l'**approvisionnement** qui bloque :
  $d = 1{,}9$ à 2,9 mm de fil émaillé n'est ni bobinable à la main, ni couramment
  vendu au détail [[à vérifier par devis]]. Ces lignes ne sont pas des designs,
  ce sont des bornes théoriques.
- **En bas** (cuivre économe), c'est la **thermique** qui bloque : à
  $r_{max} = 3$ Ω on est à 9 A/mm², la self encaisse 131 W et dérive de **+9,6 %
  de DCR en une minute** au niveau fort. Le filtre « pas cher » **échoue par
  construction au critère de robustesse** : $f_0$ et l'amortissement du grave ne
  sont plus les mêmes à faible et à fort niveau. C'est le seul endroit du projet
  où la dérive thermique se **prédit** avant de se mesurer.
- Densité de courant admissible pour un conducteur enterré sous ~20 couches :
  **2 à 3 A/mm²** en régime permanent — [[ordre de grandeur à geler ici]].

**Le piège budgétaire, à ne pas reproduire** : la ligne « selfs bobinées maison
≈ 25 €/pièce » de `FEUILLE-DE-ROUTE.md` correspond à 1 kg de cuivre, soit
$r = 2{,}6$ Ω et $-2{,}5$ dB — c'est-à-dire **exactement la self que § 05.8
disqualifie sur la thermique**. Et l'enveloppe « 60 à 150 € » correspond à
$r_{max} \approx 1{,}5$–2,5 Ω. Ce ne sont pas des choix de budget, ce sont des
choix de DCR.

### Recommandation

**$r_{max} = 2{,}0$ Ω**, avec $J \le 3$ A/mm² comme contrainte compagne.
Motifs : c'est la borne haute de la fenêtre praticable établie par § 05.8
($r_{max} \approx 1{,}5$ à 2 Ω), elle tient dans le budget (75 € le couple, ou
~150 € les quatre selfs à 18 mH), le fil de 1,24 mm est bobinable à la main, et
la dérive de DCR de +3,6 % en une minute reste **sous** l'effet thermique du
haut-parleur lui-même (+8 % sur $R_e$ pour +20 K, § 07.8), donc n'écrase pas le
critère de robustesse. Passer à 1,5 Ω coûte 41 € de plus par couple pour gagner
0,45 dB d'insertion — arbitrage défendable si le budget le permet après les
achats de la phase 1.

**Loi d'échelle à retenir et à citer à l'oral** : passer de $-2{,}8$ dB à
$-0{,}5$ dB d'insertion coûte **14 fois plus de cuivre** (0,83 → 11,6 kg).
L'exposant $3/2$ est **ce qui rend le passif structurellement coûteux en matière
dans le grave** — c'est l'argument « sobriété » le plus direct du sujet.

**Thèse à assumer** (§ 05.10) : on bobine à air non pas pour économiser — face à
une self à **noyau** à 18 mH, le DIY à air est plus cher *et* plus résistif —
mais pour (a) la **linéarité** (pas de $L(I)$, pas de dérive de $f_0$ avec le
niveau : c'est précisément le critère « robustesse »), (b) la **maîtrise
métrologique** ($N$, $\ell$, $m$, $r$ tous connus et mesurables), (c) la
**liberté de valeur**. Ne pas prétendre que l'argument est économique.

> **DÉCISION PROVISOIRE — $r_{max}$ = 1,5 Ω** · **$J_{max}$ = 3 A/mm²** · **nombre de
> selfs à bobiner : 2** (une par voie, **à prise intermédiaire**) — date : `15/11/2026` —
> décidée par : Thomas — signé : `[[TM]]`
>
> **Provisoire, et pourquoi.** Thomas retient 1,5 Ω « pour l'instant » : la valeur se
> confirme **au devis de fil émaillé**, avant la commande du 15/12/2026 (`PARCOURS.md`
> 2-I3). D'ici là, les montants restent calculés sur l'ordre de grandeur non sourcé de
> 25 €/kg (décision du 15/11/2026 : pas de devis pour l'instant).
>
> **Ce que donne ce choix** (cible Butterworth, D2 : self de grave de 18 mH ; tableau
> ci-dessus) : fil de **1,48 mm**, 2,30 kg et **≈ 57 €** par self, **−1,49 dB**
> d'insertion sur 8 Ω, +4,5 K et +1,7 % de DCR en une minute à 350 W ; environ **116 €**
> de cuivre pour les deux selfs si les deux font 18 mH. Le fil est **à la limite** de ce
> que le § 05.8 juge approvisionnable et bobinable à la main (1,5 mm).
>
> **Où s'applique $J_{max}$ : au niveau fort de D3** — tranché par Thomas le
> `15/11/2026`. Le tableau calcule $J$ à 350 W permanents (6,61 A efficaces) : à
> 1,5 Ω, $J = 3{,}86$ A/mm², au-dessus des 3 A/mm² retenus. Deux sorties étaient
> possibles : lire $J_{max}$ au niveau fort de D3 en gardant 1,5 Ω, ou descendre à
> $r_{max} \approx 1{,}22$ Ω pour tenir 3 A/mm² à 350 W permanents (fil de 1,68 mm,
> 3,1 kg et ≈ 77 € par self, calcul `self_bobine.brooks` du 15/11/2026, au-delà du
> diamètre bobinable à la main). **Thomas retient la première.** Conséquence, qui
> devient une **borne de D3** : avec 1,5 Ω, le **niveau fort** doit rester sous
> $350 \times (3/3{,}86)^2 \approx$ **211 W permanents par canal** (≈ 41 V efficaces
> sur 8 Ω). La borne porte sur la valeur **efficace** du signal, celle qui échauffe le
> fil, et non sur ses crêtes.
>
> **La prise intermédiaire, en pratique** (§ 05.12). Une seule bobine par voie fournit
> à la fois la valeur du filtre catalogue et celle du filtre optimisé : moitié moins
> de cuivre et de bobinage, et une comparaison faite **sur le même objet physique**.
> Trois conséquences :
>
> - chaque bobine se dimensionne sur la **plus grande** des deux valeurs de sa voie, et
>   la prise se place sur l'autre ;
> - la valeur optimisée n'est connue qu'après l'optimisation sur la $Z(f)$ **mesurée**
>   (phase 3). Sur la charge synthétique actuelle, l'optimum est 18 mH au grave et
>   10 mH au médium (contre 18 mH et 18 mH pour le catalogue), mais ce n'est **pas** une
>   valeur de bobinage. Le diamètre de fil, lui, se fixe dès maintenant par $r_{max}$ ;
> - **deux des huit critères de D4 deviennent calculés au lieu d'être mesurés**
>   (`PARCOURS.md` 2-F2). Le n° 7 « encombrement / matière » se mesure à la balance,
>   et le n° 5 « coût marginal » sur facture : ni l'une ni l'autre ne sépare deux
>   filtres qui partagent une bobine. Il faut **calculer** la masse et le prix de la
>   fraction de bobine utilisée par chaque design, avec une méthode écrite **avant**
>   le bobinage, et le dire à l'oral. **Accepté par Thomas le 15/11/2026** ; la
>   méthode reste à écrire avec D4 `[[à écrire]]`.
>
> **Reste ouvert dans D6** : le **modèle de DCR / prix** utilisé par l'optimiseur
> (A : masse fixée ; B : DCR fixée ; C : fil fixé — `PARCOURS.md` 2-F2), à choisir
> avant la phase 3 `[[à geler]]`.

---

## D7 — Gabarit 4/3 des figures et des slides

### Énoncé

Trancher le format de sortie **avant de produire la moindre figure des phases 2
à 4**, sinon elles seront toutes à refaire.

### Ce qui est imposé, et ce qui reste à décider (§ 08.2)

Le SCEI **impose** : diapositives « projetées en **format 4/3 paysage** », PDF
de **5 Mo maximum**, ni vidéo ni audio ni animation, **numérotation de toutes
les diapositives requise**. Aucune marge de manœuvre sur ces points.

| Conséquence | Chiffre |
|---|---|
| Un PDF 16:9 ajusté en largeur sur un écran 4/3 occupe $(9/16)/(3/4)$ de la hauteur | **25 % de hauteur utile perdue** |
| Gabarit de remplacement | **1024 × 768** |
| Emplacements à corriger dans le dépôt | `pre-soutenance.html` l. 784 et `presentation-finale.html` l. 1206 (`width: 1280, height: 720`), `EXPORT-PDF.md` l. 22, 23 et 37 |
| Poids des PDF v1 actuels | 1,88 à 3,01 Mo ; marge restante en lecture conservatrice (5 Mo $= 5\cdot10^6$ o) : **1,99 Mo** |
| Listings Python annexés | ≈ 42 lignes × 131 colonnes en 12 px, ≈ 36 × 112 en 14 px, ≈ 31 × 98 en 16 px ; à ~33 lignes utiles/vue, **250 lignes = 8 vues d'annexe** (hors chronomètre) |

Ce qui **reste à décider ici** : le format de sortie matplotlib du squelette
`analyse/` — § 08.2 demande de « figer dès le squelette le format de sortie
matplotlib (taille en pouces et dpi cohérents avec une zone utile 4/3) » mais ne
fixe pas les valeurs.

### Recommandation

- **Slides : 1024 × 768**, numérotées, export PDF vectoriel via
  `css/blueprint-light.css`, contrôle de la taille du fichier **à chaque
  export** et non seulement au dernier ; figures en vectoriel (PDF/SVG) et non
  en PNG ; photos ré-encodées en JPEG à ≤ 200 ko l'unité.
- **Figures matplotlib : `figsize = (8.53, 6.40)` à `dpi = 120`** pour une
  figure pleine page ($8{,}53 \times 120 = 1024$ ; $6{,}40 \times 120 = 768$),
  et `figsize = (8.53, 3.20)` pour une demi-page. Ce sont des valeurs
  **proposées**, pas des valeurs de référence tirées d'une source : l'exigence
  documentée est seulement « zone utile 4/3 » ; l'essentiel est de figer un
  couple et de ne plus en changer.
- **Couleurs : variables CSS avec repli dans chaque `var()`**, par exemple
  `var(--accent, #5fd0e0)`, faute de quoi un SVG appelé par `<img>` ou
  `background-image` perd toutes ses couleurs (les propriétés personnalisées CSS
  sont propres à un **document**). Injection par marqueur unique et non ambigu
  (`<!--FIG:fig-z-sub-mesure-->`), **jamais** par une regex sur un `aria-label`
  — c'est la panne silencieuse diagnostiquée sur `_gen.py` (§ 09.7).

**Conséquence de terrain à ne pas oublier** (§ 08.2) : l'enceinte, le filtre
bobiné et la self sont des **objets interdits en salle**. Photographier le jig
d'impédance, le bobinage en cours et le filtre monté **avant tout démontage**,
et tenir le cahier de laboratoire daté dès la première mesure — il est à la fois
la matière première du DOT et le seul document papier réellement admis.

> **État au 30/09/2026** : le gabarit **1024 × 768** est **déjà appliqué** — les deux
> decks (`Reveal.initialize({width: 1024, height: 768})`), `EXPORT-PDF.md`
> (`-s 1024x768`) et les figures de `analyse/figures.py` ; les emplacements 16:9
> listés dans le tableau ci-dessus sont donc corrigés. Ce qui manque est la
> **signature**, et l'inscription de D7 dans `analyse/criteres_geles.json` : tant
> qu'elle n'y est pas, `figures.py` annonce « D7 non gelée » et prend la taille par
> défaut de `blueprint_mpl`.
>
> **DÉCISION — gabarit slides : [[à remplir]]** · **figsize/dpi matplotlib :
> [[à remplir]]** — date : `[[JJ/MM/AAAA]]` — signé : `[[TM]]`

---

## D8 — Type de caisse du sub : **un constat, pas un choix** — **RÉPONDUE le 16/09/2026**

> **CONSTAT — 16/09/2026, par Thomas : la caisse du sub est BASS-REFLEX, avec
> DEUX ÉVENTS.** Le point est tranché ; la phase 2 peut être dimensionnée. Ce
> qui suit reste écrit parce que c'est le raisonnement qui rendait ce constat
> bloquant, et parce que la colonne « Bass-reflex » du tableau ci-dessous est
> désormais **la situation réelle du projet**, pas une hypothèse parmi deux.

### Énoncé (tel qu'il était posé avant le constat)

**Ce n'est pas une décision de conception : c'est une observation à faire.**
Ouvrir, regarder si l'enceinte a un **évent**, et l'écrire. Trente secondes.
Tant que ce n'est pas fait, la phase 2 ne peut pas démarrer.

### Pourquoi c'est bloquant (§ 01.6, § 01.10, § 04.2, § 07.11)

| | Caisse **close** | **Bass-reflex** |
|---|---|---|
| Allure de $\lvert Z\rvert$ | **un** pic | **deux** pics $f_L < f_b < f_H$, et un **creux à $f \approx f_b$** où $\lvert Z\rvert$ retombe près de $R_e$ |
| Paramètres libres du fit (phase 2) | **5** | **8** (9 si l'on sépare les pertes de caisse) |
| Ce que voit le filtre sur 40–250 Hz | un pic | le **second** pic $f_H$, plus le creux : la charge est **encore moins « 8 Ω »** qu'en clos |
| Sécurité au niveau fort | seuil usuel | **aucun contenu sous l'accord** : `Start` REW $\ge 2f_b$, sous $f_b$ la membrane n'est plus chargée et le débattement explose |

**Le danger précis, et c'est pour cela que le constat passe avant tout le
reste** : un modèle à 5 paramètres ajusté sur des données bass-reflex
**converge en silence** et rend des paramètres faux. Il n'émet aucun message
d'erreur ; le résidu est simplement un peu moins bon. Toute la phase 3 serait
alors optimisée sur une charge qui n'existe pas.

Bonne nouvelle côté code : un **seul** modèle suffit. Le contrôle « évent
inerte » (faire tendre l'impédance de la branche d'évent vers l'infini) redonne
**exactement** la caisse close de même volume — écart maximal
$2{,}5\cdot10^{-7}$ Ω. C'est la bonne façon de coder le fit : un modèle, des
paramètres en plus. *Nuance à ne pas se faire prendre* : un évent
**physiquement bouché** ajoute en outre son propre volume à $V_b$.

Sur les pertes : une courbe engendrée avec deux pertes ($Q_p = 20$, $Q_l = 7$)
est ajustée au mieux par une **perte d'évent seule** $Q_p = 7{,}1$, avec un
résidu de **0,62 dB RMS (2,9 dB au pire)**. Donc : commencer avec **une seule
perte globale**, et n'en ajouter une seconde que si le résidu structuré dépasse
ce seuil.

### À constater et à écrire ici

| Point | Réponse |
|---|---|
| Le sub a-t-il un évent ? | **OUI — bass-reflex** (constaté le 16/09/2026) |
| Si oui : nombre d'évents | **DEUX** (constaté le 16/09/2026) |
| Diamètre et longueur de chaque évent | `[[à mesurer]]` |
| Volume interne estimé $V_b$ | `[[à mesurer]]` |
| Fréquence d'accord $f_b$ | `[[à mesurer]]` — lue au **passage par zéro de la phase** entre les deux pics, dont la pente est raide (et non à l'argmin du creux, plat et indiscernable sous 1 % de bruit ; les deux lectures sont biaisées de quelques % par les pertes, § 02.6), ou prise de l'ajustement (phases 1-2) |
| Aires à relever pour la sommation de Keele : $S_d$ (membrane) et $S_p$ (un évent) | `[[à mesurer — mètre ruban]]` |
| Câblage exact des deux médiums (série confirmée ?) | `[[à vérifier]]` |
| **2 pavillons d'ultra-aigu en parallèle des médiums** | **CONSTATÉ le 16/09/2026** — hors périmètre *acoustique*, mais **dans la charge électrique** du passe-haut |
| Condensateur en série avec les pavillons | **PRÉSENT** (constat du 16/09/2026) ; **valeur** `[[à mesurer]]` au bornier. Contrôle de câblage : lecture DC du bloc d'environ 6 à 7 Ω (livret, B1 bis) |
| Écart entre le centre du 18″ et celui du bloc médiums (pour $\tau$, D5) | `[[à mesurer — mètre ruban]]` |
| Carte son | **Documentée le 16/09/2026** : Focusrite Scarlett Solo 3ᵉ génération (câblage du jig arrêté le 23/09/2026, `CLAUDE.md` § Matériel) |
| Modèle du micro de mesure ; SPL max du micro | `[[à documenter]]` |
| Sensibilités des deux voies (dB/W/m) | `[[à mesurer en phase 1]]` |

### Ce que le constat déclenche (quatre conséquences, toutes actées)

1. **Modèle de la phase 2 : 7-8 paramètres, pas 5.** Le modèle bass-reflex
   (`analyse/modele_hp.py` : `Z_bassreflex`, `Z_bassreflex8`,
   `Z_bassreflex_semi`) devient le modèle du projet ; le modèle à 5 paramètres
   n'est plus qu'un **contre-exemple pédagogique** — ajusté sur des données
   bass-reflex il converge en silence sur des paramètres faux, ce qui est une
   excellente planche d'oral. Le garde-fou
   `analyse/io_mesures.py::diagnostiquer_caisse()` détecte les deux pics et le
   refuse avec un avertissement explicite. **Ce code existait déjà** : il avait
   été écrit précisément parce que le type de caisse n'était pas connu. Ce n'est
   pas une reprise, c'est une hypothèse qui se lève.
2. **Grille de mesure de la phase 1** : elle doit résoudre **deux pics ET le
   creux** intermédiaire — 1/24 d'octave au minimum sur 10–200 Hz, resserré à
   1/48 autour de chaque accident. Descendre **sous 20 Hz** pour voir le premier
   pic, mais **au niveau faible uniquement** (voir point 3).
3. **Sécurité** : au **niveau fort**, borne basse de balayage **$\ge 2f_b$**,
   $f_b$ étant celui **mesuré**, pas un chiffre de catalogue. Sous l'accord, la
   membrane n'est plus chargée par les évents, l'excursion devient maximale et le
   18″ peut être détruit mécaniquement. Contrôle visuel du débattement avant
   chaque balayage fort. C'est le seul geste irréversible du projet.
4. **Sommation acoustique en champ proche (phase 4)** : trois relevés — la
   membrane **et chacun des deux évents** — sommés en pression complexe avec
   pondération par $\sqrt{S_i/S_d}$ (méthode de Keele). Un relevé unique au
   centre du cône, valable en caisse close, **sous-estimerait le grave** ici.
   Compter ~45 min de manip par configuration, à inscrire au planning.

**Ordres de grandeur modélisés, à étiqueter comme tels** (calcul du 16/09/2026
avec le code du dépôt, sur un jeu de paramètres *plausible* pour un 18″ de sono —
$R_e$ 5,4 Ω, $f_s$ 40 Hz, $Q_{ms}$ 6,1, $f_b$ 35 Hz, $Q_l$ 7, et $\alpha$ 3,
c'est-à-dire $V_{as} = 330$ L pour $V_b = 110$ L —
**aucune mesure sur l'enceinte de Thomas**) : pics à **16,3 Hz (54 Ω)** et
**85,9 Hz (64 Ω)**, creux à **34,2 Hz (6,1 Ω)**,
$\lvert Z\rvert(100\ \mathrm{Hz}) = 22{,}4$ Ω à $-57{,}6°$.
**Le second pic tombe en pleine zone de raccord** : à 100 Hz l'hypothèse
« 8 Ω résistifs » est **encore plus fausse** qu'en caisse close, et l'argument
central du TIPE en sort **renforcé**. *Ce qui met le pic haut là, c'est $\alpha$
— donc le volume de caisse — et non l'accord $f_b$* : à $f_b$ fixé, $\alpha$ de
0,5 à 6 promène $f_H$ de 55 à 111 Hz, tandis qu'à $\alpha$ fixé descendre $f_b$
abaisse les deux pics ensemble. C'est donc **$\alpha$ qu'il faut mesurer** pour
savoir si ce paragraphe décrit l'enceinte de Thomas `[[à mesurer]]`.
Filtre catalogue 18 mH / 150 µF (DCR 1 Ω) **modélisé** : sur 8 Ω résistif,
réponse plate et $\min\lvert Z_{in}\rvert = 8{,}52$ Ω ; sur une **seconde charge
modélisée, en caisse close** (jeu de paramètres distinct — *pas* le même
haut-parleur supposé clos), bosse de $+12{,}2$ dB et $2{,}49$ Ω ; sur la charge
bass-reflex, bosse de $+12{,}6$ dB et $2{,}66$ Ω — **sous le minimum de 4 Ω du
t.amp E-800** dans les deux cas de charge réelle, ce qui disqualifie le filtre
catalogue avant même la comparaison de fidélité. *La « bosse » est ici le maximum
de $\lvert H\rvert$ du passe-bas sur 10–1000 Hz rapporté à la perte d'insertion
de 1,02 dB obtenue sur 8 Ω résistifs* — sans cette définition, le nombre serait
invérifiable.

**Ce que le constat ne change PAS** : la problématique, le récit en quatre
actes, les critères, la chaîne de mesure, l'optimisation E12, les portes de
validation. Aucune autre décision du registre n'est rouverte.

### Sur « du simple au sextuple »

La problématique du dépôt avançait, jusqu'au 2026-09-13, que l'impédance
« varie du simple au sextuple ». **Ce chiffre n'était pas mesuré et il était
probablement bas** ; il a été retiré au profit de « varie fortement avec la
fréquence » dans CLAUDE.md, FEUILLE-DE-ROUTE.md, MCOT.md et README.md. En effet :
$\lvert Z\rvert_{max}/R_e = 1 + Q_{ms}/Q_{es}$, ce qui donne 21,6 à 23,2 sur les
18″ de datasheet du § 01.13, et le modèle typique donne un rapport max/min de
**19,9** sur 40–250 Hz (§ 01.8). Tant que la phase 1 n'a pas mesuré, écrire
partout « **varie fortement avec la fréquence** », sans chiffre.

**Mise à jour du 16/09/2026 — ces deux chiffres sont ceux de la CAISSE CLOSE.**
La formule $\lvert Z\rvert_{max} = R_e(1+Q_{ms}/Q_{es})$ vaut en champ libre et
en caisse close ; **en bass-reflex la résonance se dédouble** et elle ne décrit
aucun des deux pics — sur le modèle ci-dessus elle prédirait 105 Ω là où le
calcul donne 54 et 64 Ω. De même, le rapport max/min de 19,9 est celui du § 01.8
(caisse close) ; sur la charge bass-reflex modélisée il tombe à **11,6** sur
40–250 Hz — et encore ce nombre dépend-il de la borne haute choisie, puisque son
minimum tombe au bord de bande. On garde la borne « 60 à 200 Ω » comme
**majorant** pour dimensionner $R_{ref}$ (l'erreur est conservative au banc), et
on continue d'écrire « varie fortement avec la fréquence » dans les documents.

> **CONSTAT : la caisse du sub est BASS-REFLEX, à DEUX ÉVENTS.**
> — date : `16/09/2026` — constaté et communiqué par : **Thomas Mareel**
> — conséquences actées : modèle à **7-8 paramètres** en phase 2 (le 5
> paramètres devient un contre-exemple) ; grille de phase 1 résolvant **deux
> pics et le creux** ; **borne basse $\ge 2f_b$ au niveau fort**, descente sous
> $f_b$ au niveau faible seulement ; **sommation champ proche membrane + deux
> évents pondérée par les aires (Keele)** en phase 4.
> — reste `[[à mesurer]]` : diamètre et longueur des évents, volume interne
> $V_b$, $f_b$ (passage par zéro de la phase entre les deux pics, ou
> ajustement) ; condensateur en série avec les pavillons d'ultra-aigu :
> **présent** (constat du même jour), **valeur** `[[à mesurer]]`.

---

## D9 — Filière et positionnements thématiques SCEI

### Énoncé

Déclarer la filière exacte (Thomas vient de PTSI : la 2ᵉ année est **PT** ou
**PSI**) et arrêter un premier positionnement thématique. **Le choix est
verrouillé à l'étape 1 SCEI, mi-janvier 2027 — c'est-à-dire en pleine phase 4,
avant les mesures acoustiques. Il doit donc être fait sur le récit prévu, pas
sur les résultats obtenus** (§ 08.3).

### Ce que la règle impose (§ 08.3)

- 1 à 3 positionnements parmi **24 thèmes officiels**, par ordre d'importance
  décroissante, plus **5 mots-clés français + 5 anglais**.
- « Le premier positionnement thématique doit impérativement se situer dans un
  des domaines de rattachement disciplinaire de la filière » : **Physique et
  Sciences industrielles pour PSI et PT**. Le premier positionnement « a une
  importance majeure » : **il détermine le binôme d'examinateurs**.
- Ne pas déclarer « Informatique » en 3ᵉ position « pour avoir utilisé un
  programme de tracé de courbes ».
- L'étape 2 n'autorise que des « ajustements éventuels ».

### Positionnements proposés (§ 08.3)

| Rang | Thème officiel (domaine) | Pourquoi | Remarque |
|---|---|---|---|
| 1 | **Électronique** (Sciences industrielles) | « Électronique analogique (instrumentation, électroacoustique...) [...] filtres, amplificateurs » | Domaine de rattachement PT/PSI : satisfait la règle du premier positionnement |
| 2 | **Mathématiques Appliquées** (Mathématiques) | « Mathématiques de l'optimisation, méthodes locales, heuristiques, globales » | Amène un examinateur compétent sur moindres carrés et optimisation discrète. Alternative : **Autres** (« statistiques [...] erreurs en physique, méthodes monte carlo ») si le Monte-Carlo d'incertitudes prend du poids |
| 3 | **Physique Ondulatoire** — « Acoustique » — **ou Automatique** (SI) — « Identification, Estimation » | Validation au micro / problème inverse | Facultatif : « deux d'entre eux suffisent bien souvent » |

**Attention au piège de classement** : « Électronique » et « Automatique » sont
classés en **Sciences industrielles**, pas en Physique. Le brouillon `MCOT.md`
écrit « Physique — électronique/électrocinétique » : à réaligner sur les
libellés officiels **avant** la saisie.

**Risque à écrire noir sur blanc** : choisir « Électronique » en rang 1 et se
retrouver en juin avec un travail devenu majoritairement acoustique, devant un
binôme d'électroniciens. C'est un argument pour que le récit d'oral garde son
centre de gravité sur le **filtre et sa charge**, l'acoustique n'étant que la
validation.

**Titre** — livrable à part entière, « choisi avec soin et permettant de définir
sans ambiguïté le travail effectué ». Le brouillon `MCOT.md` propose
« Optimisation sous contraintes du filtre de raccord d'une enceinte deux voies
sur sa charge réelle » (15 mots) ; § 08.3 suggère d'y faire entrer les deux
éléments qui font le sujet — la fréquence (100 Hz) et le fait que la charge est
**mesurée** : « Optimisation sous contraintes d'un filtre de raccord à 100 Hz
sur l'impédance mesurée d'une enceinte deux voies ».

**Budgets de mots** (§ 08.3) : MCOT $= 50 + 50 + 50 + 100 + 650 = \mathbf{900}$
mots au total, hors mots-clés et références ; DOT $= 4$ à 8 jalons de 50 mots,
soit **200 à 400** mots.

> **DÉCISION — filière : PT** · **TIPE individuel** — répondu par Thomas le
> `15/11/2026` (PTSI puis PT). En PT, le premier positionnement doit être en
> **Physique** ou en **Sciences industrielles** : « Électronique (SI) », proposé en
> rang 1 ci-dessus, satisfait la règle. Un TIPE individuel n'a pas de part
> personnelle à délimiter entre candidats : tout le travail déclaré est celui de
> Thomas, avec l'aide de Claude déclarée comme telle (`CLAUDE.md` § Conventions).
>
> **Reste ouvert** : **positionnement 1 : [[à remplir]]** · **2 : [[à remplir]]** ·
> **3 : [[à remplir]]** · **titre retenu : [[à remplir]]** — avant l'étape 1 SCEI
> (du 14 janvier au 4 février 2027 14 h) — signé : `[[TM]]`

---

## D10 — Professeur encadrant — **RÉPONDUE le 16/09/2026**

> **DÉCISION : M. Chevalier**, accord obtenu — date : `16/09/2026` — rapportée
> par Thomas.
>
> **Ce qui reste à faire, et qui n'est pas acquis pour autant :**
>
> 1. Vérifier qu'il dispose d'un compte sur `lycees.scei-concours.fr`
>    `[[à vérifier]]`. Sans ce compte, il ne peut pas valider à l'étape 3.
> 2. Relever son **prénom (ou initiale) et sa discipline**, tels qu'ils devront
>    être saisis au formulaire de mi-janvier `[[à compléter]]`.
> 3. **L'avertir dès maintenant** de la fenêtre de validation de **8 jours** à la
>    mi-juin 2027 : c'est le moment où un encadrant en vacances, en jury ou
>    simplement non prévenu coûte la note. Le lui rappeler à la saisie de janvier,
>    puis à l'ouverture de la fenêtre.

### Énoncé (tel qu'il était posé avant la désignation)

Désigner un enseignant encadrant, obtenir son **accord explicite**, et vérifier
qu'il dispose d'un compte sur `lycees.scei-concours.fr`.

### Pourquoi c'est la ligne la plus urgente du registre (§ 08.3, `FEUILLE-DE-ROUTE.md`)

C'est **le seul point du cadre SCEI qui peut coûter la note entière**. Le
professeur encadrant est déclaré à l'**étape 1** (mi-janvier 2027) et doit
valider le travail à l'**étape 3** (~mi-juin 2027, **fenêtre de 8 jours
seulement**), sur son propre compte. Sa validation atteste « un travail
personnel constaté ». En cas de refus ou d'absence de validation : « Le candidat
aura alors un entretien avant son passage en loge » — **note zéro possible**.

*Historique (audit du 13/09/2026)* : au moment de l'audit, le mot
« encadrant » n'apparaissait **dans aucun document v2 du dépôt** hors
`archive-v1/`, et la feuille de route fixait l'échéance à la **rentrée de
septembre 2026**. Échéance tenue : M. Chevalier a donné son accord le
16/09/2026.

### Les quatre actions, dans l'ordre

| # | Action | État |
|---|---|---|
| 1 | Identifier un enseignant encadrant et obtenir son **accord explicite** | **FAIT — M. Chevalier, 16/09/2026** |
| 2 | Vérifier qu'il dispose d'un compte sur `lycees.scei-concours.fr` | `[[à faire]]` |
| 3 | Noter son nom pour la saisie de l'étape 1 (mi-janvier 2027) | `[[à faire]]` |
| 4 | Lui rappeler la fenêtre de validation de l'étape 3 (~mi-juin 2027, 8 jours) | `[[à faire]]` |

**Note de discrétion** (§ 08.2) : les Attendus recommandent de ne pas mentionner
le **nom du lycée** ; rien n'y concerne le nom d'un enseignant, et l'encadrant
est de toute façon déclaré au SCEI. Neutraliser le nom d'un enseignant cité en
source est une **interprétation prudente**, pas une exigence.

> **DÉCISION — encadrant : M. Chevalier** · **accord obtenu le : 16/09/2026**
> · **compte SCEI vérifié : `[[oui/non]]`** (action 1-A3 de `PARCOURS.md`)
> — date : `16/09/2026` — signé : `[[TM]]`

---

## Porte de validation de la phase 0

> **Règle** : la première mesure **comparative** (phase 4 : catalogue vs optimisé
> vs actif) ne peut pas commencer tant qu'une case reste décochée. Les mesures
> d'**étalonnage** de la phase 1, elles, peuvent et doivent commencer dès que D8
> et D10 sont faits — elles ne comparent rien, elles qualifient la chaîne.

### Cases à cocher

- [ ] **D1** — Définition de $f_c$ gelée, avec sa convention de seuil ; répercutée
      dans `FEUILLE-DE-ROUTE.md` et dans la convention C1 de
      `REFERENCE-TECHNIQUE.md § 07.0`.
- [x] **D2** — Cible de sommation gelée ; l'incohérence entre
      `FEUILLE-DE-ROUTE.md` (cible plate) et `REFERENCE-TECHNIQUE.md`
      (illustrations Butterworth) est **levée**, dans un sens ou dans l'autre ;
      le *sanity check* de la phase 3 vise la bonne cible. — **Butterworth 2,
      15/11/2026** : la feuille de route est amendée, le *sanity check* vise
      18 mH / 150 µF ; le motif est écrit (15/11/2026), reste la signature de Thomas.
- [ ] **D3** — Deux niveaux d'écoute gelés (tension aux bornes du HP, puissance
      correspondante, durée de conditionnement) ; tenue en tension des
      condensateurs vérifiée pour ces niveaux ; protections auditives présentes.
- [ ] **D4** — Les huit critères gelés, avec la définition complète du critère
      n° 1 (bande, grille, plancher $\Lambda$, arrondi, répétitions, seuil de
      départage).
- [ ] **D5** — Bande, grille, hypothèse « bruit rose » et cinq pondérations
      gelées ; $\tau$ mesuré au mètre ruban et $w_\varphi$ recalibré dessus.
- [ ] **D6** — $r_{max}$ et $J_{max}$ gelés ; nombre de selfs arrêté ; devis de
      fil demandé (le 25 €/kg n'est **pas** une source). — **Provisoire au
      15/11/2026** : 1,5 Ω, 3 A/mm² au niveau fort de D3 (≤ 211 W permanents
      par canal), 2 selfs à prise intermédiaire ; restent le devis de fil, le
      modèle DCR/prix et la méthode de calcul des critères n° 5 et 7.
- [ ] **D7** — Gabarit 1024 × 768 acté ; `figsize`/`dpi` matplotlib figés dans le
      squelette `analyse/` **avant** la première figure.
- [x] **D8** — Type de caisse **constaté le 16/09/2026 : bass-reflex, deux
      évents**. Le modèle de la phase 2 est dimensionné en conséquence :
      **7-8 paramètres**. Restent attachés à ce constat, et à faire avant la
      phase 2 : dimensions des évents et $V_b$ `[[à mesurer]]`, $f_b$ lu au
      passage par zéro de la phase entre les deux pics `[[à mesurer]]`,
      valeur du condensateur des pavillons (présent, 16/09/2026)
      `[[à mesurer]]`, borne basse $\ge 2f_b$ au niveau fort inscrite au
      protocole, sommation de Keele (membrane + deux évents) inscrite au
      planning de la phase 4.
- [ ] **D9** — Filière déclarée ; positionnements et titre arrêtés sur le récit
      prévu. — **Filière PT et TIPE individuel : 15/11/2026** ; restent les
      positionnements et le titre.
- [x] **D10** — Encadrant désigné (**M. Chevalier**, 16/09/2026), accord explicite obtenu ; reste à vérifier son compte
      `lycees.scei-concours.fr` et à l'avertir de la fenêtre de 8 jours de
      mi-juin 2027 (`PARCOURS.md` 1-A3).
- [ ] Porte de la **phase 1** connue et acceptée : la résistance étalon est
      retrouvée à ±3 % et le condensateur suit $1/\omega C$ sur deux décades,
      sinon on diagnostique avant d'avancer.
- [ ] Achats de la phase 1 passés (liste révisée le 23/09/2026, après
      l'arbitrage sur le jig d'impédance) : **deux 100 Ω à 0,1 %** ($R_{sense}$
      du jig carte son et référence d'étalonnage de REW), **une 100 Ω à 1 %,
      ≥ 1 W, film métallique** ($R_{ref}$ de la chaîne GBF + oscilloscope,
      **distincte des deux 0,1 %**, sans quoi le recoupement A7 perd son
      indépendance), **une 33 Ω ≥ 0,25 W** (protection de la sortie casque),
      **une 10 Ω, à 0,1 % si possible** — dipôle de validation, résistance
      connue de A5 et configuration B du recoupement, **pas** résistance de
      mesure —, *facultatif* une 33 Ω à 1 % (repli du livret, A1), fiches du
      jig (XLR mâle, deux jacks 6,35 TRS), **condensateurs étalons 100 µF
      (électrolytique) et 10 µF (film MKP)**, pinces et câbles. Détail, qui fait
      foi : `PARCOURS.md`, action `1-B4`.
      **Au 15/11/2026** : le wattmètre est déjà en possession de Thomas, le lycée
      prête la résistance de puissance 8 Ω et le ballast 10 Ω / 5 W ; rien
      d'autre n'est commandé.
- [ ] Cahier de laboratoire ouvert et daté ; appareil photo prêt (les objets
      sont interdits en salle d'oral).

### Phrase de clôture — à dater et signer

> Je soussigné **[[Thomas Mareel]]** atteste que les décisions D1 à D10 du
> présent registre sont arrêtées à la date ci-dessous, **avant toute mesure
> comparative**, et que toute modification ultérieure sera inscrite, datée et
> justifiée dans le journal ci-après, puis mentionnée à l'oral.
>
> Fait le `[[JJ/MM/AAAA]]` — signature : `[[..............]]`
>
> Visa du professeur encadrant (facultatif mais recommandé) :
> `[[..............]]`

---

## D11 — Plan de l'étude : le raccord pour sujet, le caisson pour exposé — **DÉCIDÉE le 09/12/2026**

### Énoncé

Le TIPE étudie-t-il les deux voies de l'enceinte, ou une seule ? Et que montre
l'exposé ?

### Décision (Thomas, 09/12/2026)

**Le sujet reste le raccord à 100 Hz des deux voies. L'exposé détaille la voie
grave** — le caisson, son circuit équivalent, son filtre passe-bas — et le dit dès
l'introduction. **La voie médium est traitée par la même méthode mais n'apparaît
qu'en conclusion**, pour montrer le raccord. Signature : `[[à signer]]`.

*Trace.* Première formulation, le même jour vers 15 h 17 (UTC) : « on se limite au
caisson, pour alléger le TIPE ». Amendée vers 15 h 45 : dit ainsi, le sujet lui a
paru « un peu triste », le raccord étant ce qui est intéressant. Motif de
l'amendement : l'intérêt du sujet, aucun résultat (rien n'est mesuré).

### Ce que la décision déclenche

- **D1 et D2 restent valables telles quelles** (croisement des deux voies,
  Butterworth 2, médium inversé) : elles servent à la conclusion.
- **Mesures** : le caisson d'abord (B1, B2), le bloc médiums ensuite (B3).
- **Calcul** : identification du circuit équivalent pour le caisson seulement ; pour
  la voie médium, le filtre se calcule directement sur la courbe mesurée.
- **Ouvert** : la voie médium de la conclusion est-elle seulement calculée, ou aussi
  construite et mesurée ? (`ETAT.md` § 4.) À dire tel quel à l'oral.

---

## D12 — Outil de calcul : MATLAB seul — **DÉCIDÉE le 09/12/2026**

### Décision (Thomas, 09/12/2026)

Tout le calcul du TIPE se fait **sur MATLAB** (R2025, licence du lycée et clé pour
chez lui), « et sur rien d'autre », REW servant aux mesures. Les scripts sont
**écrits par Thomas** (`matlab/`). Signature : `[[à signer]]`.

### Ce que la décision déclenche

- La chaîne Python `analyse/`, faite avec Claude, **n'est plus l'outil du TIPE** et
  ne sera pas présentée ; Claude s'en sert pour contrôler les résultats de Thomas.
  Cet usage se déclare dans le carnet de bord (`CARNET-IA.md`).
- Méthode d'identification retenue : ajustement par moindres carrés (`fminsearch`)
  du circuit équivalent à huit composants sur Z(f) mesurée, validé d'abord par un
  essai à l'aveugle (`matlab/LISEZMOI.md`).

---

## Journal des modifications après gel

Toute décision changée après signature s'inscrit ici, **sans jamais effacer la
ligne d'origine**. C'est ce tableau qui alimentera le DOT (4 à 8 jalons de
50 mots, « y compris les difficultés rencontrées, réalisations infructueuses,
surmontées ou non ») et qui permettra de répondre sereinement à la question
« avez-vous changé quelque chose en cours de route ? ».

| Date | Décision | Ancienne valeur | Nouvelle valeur | Justification (qui ne peut pas être « le résultat obtenu ») | Mentionné à l'oral |
|---|---|---|---|---|---|
| `[[...]]` | `[[Dn]]` | `[[...]]` | `[[...]]` | `[[...]]` | `[[oui/non]]` |

---

### Provenance des chiffres cités

Toutes les valeurs numériques de ce registre proviennent de
`REFERENCE-TECHNIQUE.md`, section indiquée à chaque fois : § 01.6, § 01.8,
§ 01.10, § 01.13, § 04.1, § 04.2, § 04.3, § 04.5, § 04.8, § 04.9, § 05.8,
§ 05.10, § 07.0, § 07.8, § 07.9, § 07.11, § 08.2, § 08.3, § 09.7. Elles sont
**calculées**, sur 8 Ω résistif ou sur un modèle de haut-parleur *typique* issu
de datasheets publiques. **Aucune n'est une mesure sur l'enceinte de Thomas.**
Les valeurs des $-3$ dB sous les deux conventions de seuil (D1) ont été
revérifiées le 2026-09-13 par calcul direct. Tout ce qui reste à établir porte
la marque `[[à mesurer]]` ou `[[à vérifier]]`.
