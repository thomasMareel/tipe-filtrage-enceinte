# ÉTAT DU PROJET — où on en est, ce qui vient

> **Source unique** pour l'état, le calendrier et les prochaines actions. Mis à jour
> à chaque session (dernière mise à jour : **19 décembre 2026** ; audit complet puis
> étude d'amélioration le 2, présentation de la version recentrée le 3 ; le 9 :
> exposé centré sur le caisson, sujet inchangé, MATLAB comme outil de calcul). Les autres documents y renvoient ; ce qui a été *fait* se
> consigne dans `JOURNAL.md`. Rapport d'audit : `audit/AUDIT-2026-12-02.md` ; étude :
> `audit/ETUDE-AMELIORATION-2026-12.md` (synthèse en deux pages :
> `audit/ETUDE-SYNTHESE.pdf`).

## 1. En cinq lignes

- **Aucune mesure n'a encore été faite, rien n'est commandé.** Le plan d'origine
  plaçait la mesure de Z(f) en septembre-octobre : le retard est d'environ dix
  semaines.
- **Ce qui existe et tient** : le sujet et son récit, le livret pour l'étape 1
  (groupes A et B), la fiche de route de l'étape 1, la chaîne de calcul (214 tests
  au vert, formules recoupées de façon indépendante), la présentation du projet
  faite le 18/11/2026 ; depuis le 16/12, les trois énoncés MATLAB et le calcul de
  contrôle de Claude, répétés de bout en bout sur des courbes fabriquées.
- **Ce qui ne tient pas en l'état** : le plan complet dans le temps restant ; les
  groupes C et D du livret (antérieurs au montage voie par voie) ; le satellite
  « croisement énergétique » ; le critère de robustesse au niveau fort.
- **Prochaine échéance officielle** : étape 1 SCEI (titre, MCOT, encadrant), **du
  jeudi 14 janvier 2027 9 h au jeudi 4 février 2027 14 h**.
- **Décidé par Thomas le 9 décembre 2026.** (1) Le sujet reste **le raccord à
  100 Hz** ; l'exposé détaille **la voie grave** (annoncé dès l'introduction) et la
  voie médium, traitée par la même méthode, n'apparaît qu'en conclusion. (2) Le
  calcul se fait **sur MATLAB et rien d'autre** (R2025, licence du lycée), par des
  scripts écrits par lui. Méthode : identifier le circuit équivalent à huit
  composants du caisson, puis en tirer le filtre ; essai à l'aveugle en cours.
  **Reste en attente : le scénario.** L'étude d'amélioration en propose trois ; elle
  **recommande le B** — recentrer la question
  sur « tenir la cible : que coûte la fidélité ? » (adapter le filtre ou corriger
  la charge), tout mesurer chez soi en petit signal, écrire soi-même un calcul de
  quarante lignes, ≈ 57 h avant mi-mars. **Thomas n'a pas encore choisi** : tant
  qu'il ne l'a pas fait, le sujet reste celui de `CLAUDE.md`. L'étape 1 ci-dessous
  ne dépend pas de cette décision.

## 2. Les dates qui ne bougent pas

| Date | Quoi | Source |
|---|---|---|
| **14 janv. 2027 9 h → 4 févr. 2027 14 h** | Étape 1 SCEI : titre, encadrant, motivation (50 mots), ancrage (50), MCOT (bibliographie 650, problématique 50, objectifs 100, 2 à 10 références, 5 mots-clés FR + EN, positionnements), **signature de la charte IA** | Attendus pédagogiques TIPE 2026-2027 et page TIPE du SCEI, lus le 02/12/2026 |
| **24 févr. 2027 9 h → 8 juin 2027 14 h** | Étape 2 : PDF de la présentation (4/3, ≤ 5 Mo), DOT, **carnet de bord de l'usage de l'IA** | idem ; charte IA du SCEI |
| **10 juin 2027 9 h → 18 juin 2027 14 h** | Étape 3 : validation par M. Chevalier (8 jours) | idem |
| **21 juin → 10 juillet 2027** | Oraux de la filière PT (15 min + 15 min) | page TIPE du SCEI, lue le 02/12/2026 |
| 19 déc. 2026 → 3 janv. 2027 | Vacances de Noël : **lycée fermé** (GBF, oscilloscope, multimètre du lycée inaccessibles) | calendrier scolaire national — à confirmer pour ton lycée |
| fin avril – début mai 2027 | Écrits de la banque PT | **à confirmer** (dates 2027 non lues à la source) |

Le SCEI précise que ses dates sont « en cours de validation et susceptibles de
changer » : à revérifier début janvier.

## 3. Les prochaines actions (dans l'ordre)

Elles valent quel que soit le périmètre retenu ensuite : tout scénario commence
par mesurer Z(f). Détail des gestes : `fiches/etape-1-mesurer-z.pdf`, puis le
livret (groupes A et B).

**Tout de suite (prévu avant le 6 décembre ; aucune nouvelle de ces quatre points au 19)**

1. **Passer la commande de l'étape 1** — liste de la fiche (page 1), qui reprend
   `PARCOURS.md` 1-B4. Vérifier d'abord chez toi : **un multimètre à toi** et un
   fer à souder (le livret les suppose à la maison ; sinon les ajouter à la
   commande).
2. **Voir M. Chevalier** : son compte sur `lycees.scei-concours.fr` ; la fenêtre du
   10 au 18 juin ; un créneau au lycée **avant le 18 décembre** pour l'inventaire
   et l'essai d'export de l'oscilloscope ; comment faire la contre-mesure B4
   (emprunter GBF et oscilloscope, ou apporter l'enceinte) ; **la charte IA du
   SCEI et la façon dont l'IA a servi dans ce projet** (`CARNET-IA.md`).
3. **Demander un prix pour le fil émaillé** (1,5 mm, 5 à 6 kg) : c'est une demande
   de prix, pas une commande.
4. **Retrouver dans l'historique de tes comptes Claude les requêtes d'avant le
   15 novembre** et les ranger avec le carnet de bord (`CARNET-IA.md`) : la charte
   IA du SCEI les demande à l'étape 2, et plus on attend, plus c'est pénible.

**En parallèle, dès maintenant, sans aucune mesure** (liste du 16/12)

- **Le calcul sur MATLAB, sur des courbes fabriquées** — le jour de la mesure, il ne
  restera qu'à changer le nom du fichier. Dans l'ordre : (a) l'**essai à l'aveugle**
  (`matlab/LISEZMOI.md`) : retrouver les huit composants, envoyer à Claude les huit
  valeurs et les deux figures ; (b) sur la même courbe, **le filtre** : réponse du
  filtre de catalogue sur cette charge, balayage des valeurs normalisées, réseau de
  correction tiré des composants ; (c) **le raccord**, sur une courbe fabriquée du
  bloc médiums. **Les trois énoncés sont écrits** (`matlab/LISEZMOI.md`, § 1 à 7),
  avec leurs valeurs de contrôle ; s'y ajoutent une variante à préparer, la bobine
  à pertes (§ 8 : c'est ce que la vraie courbe demandera sans doute), et la marche
  à suivre du jour de la mesure (§ 9). Relever aussi les boîtes à outils de ton
  MATLAB (commande `ver`).
- **Côté Claude, c'est prêt** : `analyse/controle.py` refait les mêmes calculs par
  un autre chemin et sort une fiche de tous les nombres. Exemple sur des courbes
  fabriquées : `analyse/repetition/fiche-resultats.md`.
- **Les démonstrations, sur papier** — celles que tu devras savoir refaire au
  tableau : l'impédance du circuit à huit composants ; le diviseur de tension chargé
  par une impédance quelconque ; les valeurs de Butterworth ; la fréquence du
  résonateur de Helmholtz ; la condition $Z_a Z_b = R^2$ du réseau de correction.
- **Sur l'enceinte, à la règle** : les cotes des évents et de la caisse, et la
  **prédiction de $f_b$ datée et signée** (B5) — elle doit de toute façon précéder
  la première mesure. Photos du caisson, toi dans le cadre.
- **Le dossier** : le brouillon du MCOT (item 10) ; les requêtes d'avant le
  15 novembre pour le carnet de bord (item 4) ; les signatures du registre.
- **REW** : l'installer, y déclarer la carte son, lire la fiche de l'étape 1.

**Avant les vacances (18 décembre)** — *date passée ; aucune nouvelle au 19/12 : ce
qui n'a pas été fait glisse à la rentrée du 4 janvier.*

5. Inventaire du matériel du lycée et **essai d'export de l'oscilloscope**
   (`PARCOURS.md` 1-B1, 1-B2).
6. Si les pièces sont arrivées : étalons au multimètre (A1) et chaîne GBF +
   oscilloscope sur les étalons (A6), au lycée.

**Pendant les vacances (19 décembre – 3 janvier), à la maison**

7. **Cotes des évents et de la caisse, puis prédiction de f_b, datée et signée,
   avant toute mesure** (B5).
8. Jig, étalonnage dans REW, validation sur la 10 Ω et les condensateurs (A2 à A5).
9. Z(f) du caisson (B1, B2), évents ouverts puis bouchés — **voir la décision 1
   ci-dessous** ; puis Z(f) du bloc médiums (B3), qui sert à la conclusion. **Photographier chaque montage, toi dans le
   cadre** : les jurys le recommandent comme preuve du travail personnel. Que faire
   des trois exports le jour même : `matlab/LISEZMOI.md` § 9.
10. Brouillon complet du MCOT (`MCOT.md` : la bibliographie fait 124 mots sur 650,
   la motivation est vide, l'ancrage et les objectifs dépassent leur limite).

**Janvier**

11. Recoupement des deux chaînes au lycée (A6, A7) s'il n'a pas pu se faire avant.
12. **Saisie de l'étape 1 SCEI entre le 14 et le 28 janvier** (limite : 4 février
    14 h), avec la **signature de la charte IA**. Elle ne demande aucune mesure.

La suite (calcul, bobinage, mesures des filtres) **dépend du scénario** que tu
retiendras : elle sera écrite ici à ce moment-là. Dans le scénario recommandé,
les jalons sont : **10 janvier**, porte du projet (la bosse du filtre de catalogue,
calculée sur la courbe mesurée, dépasse-t-elle 5 dB ?) ; fin des vacances d'hiver,
bobines faites ; **14 mars**, trois filtres mesurés.

## 4. Ce que tu dois trancher (personne d'autre ne le peut)

1. **Mesurer le haut-parleur pendant les vacances avec une seule chaîne validée ?**
   Le livret interdit de brancher le haut-parleur tant que les *deux* chaînes ne
   concordent pas (A7), et la seconde est au lycée, fermé jusqu'au 3 janvier.
   Option proposée : une **porte provisoire** — la chaîne carte son validée sur des
   composants connus (10 Ω, seconde 100 Ω à 0,1 %, condensateurs) — puis le
   recoupement en janvier ; les courbes de décembre restent « provisoires »
   jusque-là. Sans risque matériel (quelques milliampères), c'est une question de
   rigueur : à décider avec M. Chevalier. Sinon, Z(f) glisse à mi-janvier.
2. **Le scénario du TIPE** : A (resserrer seulement), **B (recentrer, recommandé)**
   ou C (centrer sur la bobine) — `audit/ETUDE-AMELIORATION-2026-12.md`, section 4.
   Le scénario B est présenté au complet, vue par vue, dans
   `audit/PRESENTATION-PROPOSITION.pdf` (29 vues, document d'étude du 03/12, sur
   modèle) : c'est le support pour en juger et pour en parler à M. Chevalier.
   À voir avec lui avant de toucher au texte du MCOT. Depuis le 09/12 le plan de
   l'exposé est fixé (le caisson en détail, identification sur MATLAB puis filtre ;
   le raccord en conclusion) : la présentation du 03/12 sera reprise sur ce plan une
   fois l'essai à l'aveugle passé.
3. **Le premier positionnement thématique** : « Électronique » (Sciences
   industrielles) est recommandé — tous les examinateurs de PT le couvrent, et son
   libellé cite « électroacoustique » et « filtres » (étude, annexe A.3).
4. **Signer les décisions déjà prises** dans `DECISIONS-PHASE-0.md` (D2, option E
   et terme par voie de D5, D6, D9, D11, D12) — aucune ne l'est — ou les amender
   après l'étude.
5. **Le niveau fort** : la borne de ≈ 41 V eff tirée de D6 dépasse le plafond de
   20 V eff du livret et la tenue de condensateurs de 250 V ; et dès 9 V le champ
   proche atteint ≈ 125 dB (calcul du livret, sensibilité supposée), au-dessus du
   niveau maximal de beaucoup de micros de mesure — celui du tien est inconnu. À
   refixer.
6. **Ce que la conclusion montre de la voie médium** (ouvert le 09/12) : (a) son
   passe-haut seulement **calculé** sur sa courbe mesurée — une mesure (B3) et le
   même script, c'est le plancher que Claude recommande ; ou (b) le passe-haut aussi
   **construit et mesuré** — une bobine et un condensateur de plus. Dans les deux
   cas, le dire tel quel à l'oral.
7. **Comment on chiffre « tenir la cible »** (ouvert le 16/12 ; c'est le terme par
   voie de D5) — **tranché par toi le 19/12/2026, avant toute mesure** : l'écart à
   une cible qui porte son niveau (Butterworth d'ordre 2 à 100 Hz, abaissé pour le
   passe-bas de la perte dans la résistance de la bobine ; moyenne quadratique des
   écarts en dB de 40 à 250 Hz, sans retirer leur moyenne). C'est la définition des
   énoncés MATLAB ; elle avait été proposée par Claude le 16/12. Écartées : le niveau
   libre de la présentation du 03/12 (sur un passe-haut il couronne 1 mH / 10 µF,
   10 dB sous la cible partout) et le jugement sur la seule somme (un fil à la place
   du passe-bas la satisfait). **Reste à toi** : ta signature et ton motif dans le
   registre (D5), et un détail à écrire avant la première courbe — où on lit $R_e$
   sur la mesure ($R_e$ identifié, ou minimum de $|Z|$).

## 5. État des décisions (résumé — `DECISIONS-PHASE-0.md` fait foi)

| | État au 19/12/2026 |
|---|---|
| D11 plan de l'étude | sujet : **le raccord** ; exposé : **le caisson** ; voie médium en conclusion — Thomas, 09/12, non signé |
| D12 outil de calcul | **MATLAB seul** (R2025), scripts écrits par Thomas — 09/12, non signé |
| D1 définition de f_c | appliquée, **non signée** |
| D2 cible de sommation | **Butterworth 2**, médium inversé — tranchée le 15/11, non signée |
| D3 niveaux d'écoute | ouverte |
| D4 critères | ouverte (les n° 6 et 8 sont à reprendre) |
| D5 fonction de coût | ouverte, sauf **option E : un canal d'ampli par filtre** (15/11, non signée) et le **terme par voie : écart à une cible qui porte son niveau** (19/12, non signé) |
| D6 selfs | **provisoire** : 1,5 Ω, 3 A/mm², deux selfs à prise ; prix sans devis |
| D7 gabarit 4/3 | appliqué, non signé |
| D8 type de caisse | répondue : bass-reflex, deux évents |
| D9 filière, positionnements | PT, individuel ; positionnements et titre ouverts |
| D10 encadrant | M. Chevalier ; compte SCEI à vérifier |

## 6. Quel document croire pour quoi

| Pour… | Lire | Attention |
|---|---|---|
| Où on en est, quoi faire maintenant | **ce fichier** | — |
| Les gestes de l'étape 1 | `fiches/etape-1-mesurer-z.pdf`, livret groupes **A et B** | à jour au 09/12/2026 |
| Le banc électrique et l'acoustique | livret groupes **C et D** | **à ne pas exécuter en l'état** (bandeaux) |
| Une décision | `DECISIONS-PHASE-0.md` | note d'audit en tête |
| Le détail d'une action | `PARCOURS.md` | calendrier et tableau de bord périmés (bandeau) |
| Les phases et leurs portes | `FEUILLE-DE-ROUTE.md` | dates de phases périmées (bandeau) |
| Une démonstration, un modèle | `REFERENCE-TECHNIQUE.md` | non relu le 02/12 ; ignore les décisions du 15/11 |
| Les questions du jury | `NOTES-TIPE.md` | réponses « énergie » et « coût système » à reprendre |
| Les présentations « finales » | `pre-soutenance.html`, `presentation-finale.html` | **maquettes** sur données synthétiques ; D2 y est encore « ouverte » |

## 7. Défauts connus, non corrigés

Liste complète et localisée : `audit/AUDIT-2026-12-02.md`, section 4. Les plus
lourds : groupes C et D du livret à réécrire ; satellite énergie (modèle physique
contesté, non mesurable au wattmètre) ; l'ajustement de Thiele-Small ne reproduit
pas une charge plus riche que son modèle (3 à 5 % d'erreur sur Z(f) là où la
mesure brute fait 1 %) ; la fonction de coût ignore la réponse acoustique des
haut-parleurs ; `REFERENCE-TECHNIQUE.md`, `NOTES-TIPE.md` et les deux maquettes de
présentation n'ont pas reçu les décisions du 15/11/2026.

**Depuis le 09/12/2026**, l'outil de calcul du TIPE est MATLAB : tout ce qui
présente la chaîne Python `analyse/` comme l'outil du projet (`FEUILLE-DE-ROUTE.md`,
`PARCOURS.md`, `REFERENCE-TECHNIQUE.md`, `NOTES-TIPE.md`, `MCOT.md`, les maquettes)
est à relire dans ce sens, et rien de cela n'est réécrit. `presentation-proposition.html`
ne contient ni l'identification du circuit équivalent ni le plan « caisson en
détail, raccord en conclusion » ; ses écarts de forme sont calculés à niveau libre,
définition écartée le 19/12 (voir § 4, point 7) : ses nombres d'écart sont à
recalculer quand elle sera reprise.

**Constaté le 16/12/2026, sur courbes fabriquées.** Le circuit à huit composants
suppose une bobine idéale. Avec une bobine à pertes — le cas d'un vrai
haut-parleur — l'ajustement converge sans message, avec 11 % d'écart moyen et des
composants faux (R_es à 57 Ω pour 100) ; restreindre la bande à 10 – 300 Hz ne
suffit pas. Un neuvième nombre, l'exposant de la bobine, rétablit tout
(`matlab/LISEZMOI.md` § 8). À regarder en premier sur la vraie courbe : la forme
des résidus.
