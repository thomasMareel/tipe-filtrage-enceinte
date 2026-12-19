# JOURNAL — historique daté du projet (TIPE filtrage enceinte)

> **À quoi sert ce fichier.** C'est la **trace datée** de ce qui a été fait, décidé ou
> constaté, dans l'ordre inverse du temps. Il a été sorti de `CLAUDE.md` le 02/12/2026
> (audit) pour que la mémoire de projet reste courte. Il sert aussi de **matière
> première au DOT** (4 à 8 jalons factuels de 50 mots, étape 2 SCEI).
>
> **Ce fichier ne dit pas où on en est** : l'état courant et les prochaines actions
> sont dans **`ETAT.md`** (source unique). Ici on **ajoute** une entrée datée en tête,
> on ne réécrit pas les anciennes. Les entrées antérieures au 02/12/2026 sont
> recopiées de `CLAUDE.md` sans retouche : certaines contiennent des affirmations
> corrigées depuis (voir `audit/AUDIT-2026-12-02.md`).
>
> Journal de la v1 (mai – juin 2026) : `archive-v1/CLAUDE.md`.

## 19/12/2026 — le critère « tenir la cible » est tranché (D5, terme par voie)

**Décision de Thomas**, 15 h 10 (UTC), avant toute mesure : on garde la définition
que Claude avait proposée le 16/12 à titre provisoire. L'écart d'une voie à sa cible
est la moyenne quadratique, de 40 à 250 Hz, de la différence en dB entre la réponse
et la cible de Butterworth d'ordre 2 à 100 Hz — abaissée, pour le passe-bas, de la
perte en continu $R_e/(R_e + r)$ ; la moyenne de l'écart n'est pas retirée.

**Consigné** dans `DECISIONS-PHASE-0.md` (D5 : décision datée, « décidée par :
Thomas », signature et motif laissés à Thomas), `ETAT.md` (§ 4 point 7, § 5),
`matlab/LISEZMOI.md` (§ 6, étape 4), `analyse/controle.py` et la fiche de la
répétition (le mot « provisoire » disparaît ; aucun nombre ne change : c'était déjà
la définition calculée). **Non signé**, donc pas encore gelé au sens du registre.

**Reste ouvert** : les autres termes de D5 (somme, pondérations) ; où on lit $R_e$
sur la courbe mesurée. Les nombres d'écart de `presentation-proposition.html`
(03/12) viennent de la définition écartée : à recalculer quand elle sera reprise.

**Par ailleurs** : le lycée est fermé depuis ce jour ; aucune nouvelle de la
commande de l'étape 1, du rendez-vous avec M. Chevalier ni de l'essai à l'aveugle.

## 16/12/2026 — avancer sans mesure : contrôle de Claude, énoncés (b) et (c), répétition

**Demande de Thomas** : commencer dès maintenant ce qui ne demande aucune expérience,
pour pouvoir tout aligner sur les valeurs dès que la mesure existe. Aucune mesure
n'existe toujours ; tout ce qui suit porte sur des **courbes fabriquées par calcul**.

**Ce que Claude a écrit** (rien de cela n'est le calcul du TIPE, qui reste à écrire
par Thomas sur MATLAB — D12) :

- `analyse/controle.py` : le calcul de contrôle du plan du 09/12, d'un seul tenant —
  lecture des exports REW, repères de la charge, identification des huit composants
  (même écart que dans l'énoncé MATLAB ; Levenberg-Marquardt, et un simplexe réglé
  comme `fminsearch`), validation évents bouchés et $f_b$ par les trois fréquences,
  passe-bas (catalogue, balayage E12, réseau de correction), passe-haut et raccord.
  Sorties : une fiche de tous les nombres, un JSON, quatre figures.
- `analyse/fabriquer_courbes.py` : quatre courbes publiques, reproductibles à
  l'octet (modèle du 03/12 évents ouverts et bouchés ; un bloc médiums inventé ;
  le même circuit avec une bobine à pertes).
- `analyse/repetition/` : la répétition de bout en bout sur ces courbes.
- `matlab/LISEZMOI.md` § 6 à 9 : énoncés (b) le passe-bas et (c) le raccord, avec
  valeurs de contrôle ; la variante « bobine à pertes » ; le jour de la mesure.
- `analyse/tests/test_controle.py` : 27 tests (214 au total, tous au vert).

**Ce que les essais ont établi** (sur modèle, sans mesure) :

- Le contrôle retrouve les valeurs cachées de l'essai à l'aveugle à mieux que 1 %,
  par les deux moteurs (le test décode la réponse scellée à l'exécution, sans
  l'afficher) ; le simplexe converge en moins de 1 600 évaluations.
- Les nombres de la présentation du 03/12, dont les scripts avaient été perdus avec
  leur conteneur, sont **recalculés à l'identique** par un script réécrit de zéro
  (catalogue 4,34 dB, +10,1 dB, 3,16 Ω, 66 % ; 351 couples admissibles ; piège
  0,64 dB, 26 % ; etc.). Deux étaient grossiers : le facteur de qualité du pic haut
  lu à la main vaut 9,0 et non 8,76 (largeur 70,9 – 103,7 Hz), et $f_b$ par les
  trois fréquences tombe à +0,4 % et non +0,7 %. Les valeurs normalisées du piège
  ne changent pas (5,6 Ω, 8,2 mH, 390 µF).
- **Défaut du critère à niveau libre** : voir `DECISIONS-PHASE-0.md`, note du 16/12
  sous D5. Définition provisoire adoptée dans les énoncés ; à trancher par Thomas.
- **Bobine à pertes** : avec un exposant de 0,70, le circuit à huit composants
  converge sans message sur des valeurs fausses (11 % d'écart moyen, résidus en
  vague, $R_{es}$ à 57 Ω pour 100) ; la bande réduite à 10 – 300 Hz ne suffit pas ;
  l'exposant libre rétablit les huit valeurs à 2 % près, par le simplexe aussi
  (environ 1 450 évaluations).
- **Trois fréquences** : la formule soustrait deux grands nombres voisins ; elle
  multiplie par $(f_H/f_b)^2 \approx 6$ l'erreur de position du pic haut. Sous 1 %
  de bruit, +2 % sur $f_b$ pour l'essai à l'aveugle ; l'ajustement, lui, donne
  $f_b$ à mieux que 0,2 %.
- Sur les courbes fabriquées, changer les valeurs du passe-bas gagne peu (écart à
  la cible 4,9 → 3,9 dB), le piège beaucoup (1,0 dB) au prix du rendement (26 %) ;
  la voie médium, sans correction, garde une bosse de +6 dB.

**Non fait, à dessein** : les scripts MATLAB, les démonstrations, les cotes du
caisson, le texte du MCOT — c'est le travail de Thomas (charte IA du SCEI). Le
résultat du contrôle sur les courbes de l'essai à l'aveugle n'est pas versionné : il
révélerait les valeurs cachées.

## 09/12/2026 — plan de l'étude, MATLAB, essai à l'aveugle

- **Deux décisions de Thomas, la seconde amendant la première.** Vers 15 h 17 (UTC) :
  limiter le TIPE au caisson de grave, « pour alléger ». Vers 15 h 45 : cela lui
  paraît « un peu triste », le raccord étant ce qui est intéressant — **le sujet reste
  le raccord, l'exposé détaille la voie grave, la voie médium est faite quand même et
  n'apparaît qu'en conclusion**. Inscrit dans `CLAUDE.md` (§ Sujet), `ETAT.md`,
  `DECISIONS-PHASE-0.md` (D11, non signée).
- **Retouches faites puis annulées par Claude** : après la première formulation, la
  mesure du bloc médiums (B3) avait été retirée de la fiche de l'étape 1 et du livret ;
  elle y est revenue une demi-heure plus tard. La fiche dit désormais « le caisson
  d'abord ; le bloc médiums sert à la conclusion » ; le livret est inchangé.
- **Décision de Thomas : MATLAB, et rien d'autre**, pour tout le calcul (R2025 au
  lycée, clé pour chez lui ; D12, non signée). Les scripts seront écrits par lui ; la
  chaîne Python `analyse/` devient le moyen de contrôle de Claude.
- **Question de Thomas** : peut-on, avec MATLAB, poser un circuit et retrouver les
  valeurs de ses composants à partir des points mesurés ; huit inconnues, n'est-ce pas
  trop ? **Réponse de Claude** : oui, c'est l'ajustement par moindres carrés du circuit
  équivalent ; huit est le nombre de composants du bass-reflex, et chacun se lit sur
  la courbe.
- **Essai à l'aveugle lancé** : `matlab/LISEZMOI.md` (énoncé en dix étapes, rédigé par
  Claude) et deux courbes fabriquées par Claude (évents ouverts, évents bouchés ;
  valeurs scellées en base64 avec leur empreinte SHA-256). Thomas écrit le script.
- **Essais numériques de session** (sur modèle, aucune mesure ; scripts non
  versionnés). Claude n'a pas MATLAB : il a imité `fminsearch` (même simplexe, mêmes
  coefficients, même test d'arrêt). Départ lu sur la courbe, bruit de 1 % et 0,5° :
  les huit composants sont retrouvés à mieux que 1 % en 1 000 à 1 300 évaluations,
  100 fois sur 100, que les inconnues soient les composants ou les paramètres de
  Thiele-Small ; la courbe évents bouchés est prédite au niveau du bruit (1,2 % en
  moyenne). Avec une bobine à pertes ajustée par une inductance pure, l'ajustement
  converge **sans rien signaler** sur des valeurs fausses ($R_e$ +23 % dans ce cas) :
  seuls les résidus le montrent.
- **Vérifié dans la documentation de MathWorks** : `fminsearch` s'arrête par défaut à
  200 évaluations par inconnue ; `lsqnonlin` (Optimization Toolbox) accepte des
  données complexes sans bornes ; l'estimation de paramètres de Simulink Design
  Optimization travaille sur des signaux temporels.
- **En attente de Thomas** : ses huit valeurs et ses deux figures ; la liste de ses
  boîtes à outils (`ver`) ; la voie médium de la conclusion, calculée ou construite.

## 03/12/2026 — présentation de la version recentrée (document d'étude)

- **Demande de Thomas** : une présentation PDF de la version améliorée du TIPE, dans le
  style de celle du 18/11, complète (texte, schémas, calculs), écrite comme pour
  convaincre les professeurs, pour pouvoir l'étudier rapidement.
- **Livré** : `presentation-proposition.html` et `audit/PRESENTATION-PROPOSITION.pdf`
  (29 vues 4/3 : 25 + 4 annexes ; 4,8 Mo). Scénario B de l'étude du 02/12 : la question,
  la physique de la charge, le diviseur de tension, l'échec du filtre de catalogue, les
  deux remèdes (énumération E12 ; circuit bouchon dimensionné à la main par
  Z_a·Z_b = R²), le rendement, la courbe de compromis, les quatre expériences, les
  critères, la place de l'IA, le calendrier, le budget, les risques.
- **Statut** : rédigé et calculé **par Claude** ; tous les chiffres viennent du modèle
  de `analyse/modele_hp.py` (aucune mesure) et le disent à l'écran. Ce n'est **pas** la
  présentation de Thomas ; le scénario n'est **toujours pas choisi**. Le script de
  calcul des figures n'est pas versionné, à dessein (c'est le noyau que Thomas doit
  écrire lui-même).
- **Recoupements faits au passage** : le bouchon **calculé à la main** (5,6 Ω / 8,2 mH /
  390 µF) fait aussi bien que le bouchon ajusté de l'étude (0,64 contre 0,66 dB) ; la
  lecture de f_b par trois fréquences donne 35,2 Hz sur le modèle quand les fréquences
  sont lues finement (l'étude écrivait 35,5 Hz, lu sur une grille trop grossière) ;
  l'étude citait deux budgets (150-230 € et 155-245 €) et deux durées (55 et 57 h) :
  alignés sur 155-245 € et 57 h.

## 02/12/2026 — audit complet et réorganisation

- **Audit complet du dépôt** (demande de Thomas) : code, documents, livret, faisabilité.
  Rapport : `audit/AUDIT-2026-12-02.md`. 171 tests au vert, chaîne `tout_refaire.py`
  rejouée ; aucune mesure n'existe encore, rien n'est commandé.
- **Dates officielles SCEI 2027 lues** dans les Attendus pédagogiques 2026-2027
  (mise à jour du 11/07/2026) : étape 1 du 14/01 9 h au 04/02 14 h ; étape 2 du 24/02
  9 h au 08/06 14 h ; étape 3 du 10/06 9 h au 18/06 14 h. Le dépôt extrapolait
  « 5-6 février », « 9-10 juin », « ~19 juin ».
- **Réorganisation** : état courant dans `ETAT.md` (source unique, importé par
  `CLAUDE.md`), historique dans ce fichier, rapport d'audit dans `audit/`.
- **Corrections** : voir la liste « corrigé le 02/12 » du rapport d'audit.
- **Étude d'amélioration** (`audit/ETUDE-AMELIORATION-2026-12.md`, synthèse en deux
  pages) après quatre réponses de Thomas : l'angle peut bouger si justifié ; 50 à
  90 h d'ici mi-mars ; priorités « fini à temps » et « vraiment le mien » ; projet
  validé par les professeurs le 18/11. Résultat calculé sur la charge modélisée :
  adapter les valeurs du filtre laisse 3,6 dB d'écart de forme (une bobine seule
  fait aussi bien) ; corriger la charge par un circuit bouchon ramène à 0,7 dB
  mais avec 27 % de rendement électrique. Recommandation : recentrer la question
  sur ce compromis fidélité / sobriété (scénario B). **Décision de Thomas en attente.**

- **Charte IA du SCEI découverte et lue** (publiée fin novembre 2026) : l'IA est
  autorisée mais se déclare — carnet de bord des requêtes à l'étape 2, annexe de
  prompts dans la présentation, signature à l'étape 1. `CARNET-IA.md` ouvert ; le
  texte exact des requêtes de Thomas depuis le 15/11 lui a été remis hors dépôt.
  Annexe A de l'étude complétée (rapports de jury, programme de PT,
  positionnement « Électronique » recommandé). Mesure « évents bouchés » ajoutée au
  livret (B2) et à la fiche de l'étape 1.

## Entrées antérieures (recopiées de `CLAUDE.md`, § « État actuel » au 25/11/2026)

- [x] **Présentation du 18/11 faite** : « très bien passée » (Thomas, 25/11/2026). Il
      attaque la phase 1 : **fiche de route de l'étape 1** écrite le 25/11
      (`fiches/etape-1-mesurer-z.pdf`, deux pages A4). Rien n'est encore commandé.
- [x] **Présentation du projet pour le mercredi 18/11/2026** (demande de Thomas du
      15/11) : `presentation-projet.html`, PDF sombre et clair (15 pages, 0,40 Mo
      chacun après `_alleger_pdf.py`, vérifiés page par page) et texte de l'oral.
      Plan validé par Thomas ; format Blueprint en PDF, projeté sur l'ordinateur du
      lycée ; pas de consignes des professeurs ; débat sur la faisabilité après les
      8 min. L'aide de Claude y est déclarée (vue 7).
- [x] **Dossier `oral/` pour la vidéo d'entraînement** (17/11/2026, demande de
      Thomas) : script de **8 min** (Thomas a confirmé 8 min, pas 14-15 ; PDF seul,
      **pas de .pptx**, à sa demande), contexte, consignes vidéo ; vue 5 redessinée
      (une seule sortie, chemin du courant fléché, deux voltmètres) après que Thomas
      a mal lu l'ancien schéma. Fusionné dans `main` le même jour.
- [x] **Vues 5 et 6 réordonnées** (17/11/2026 au soir, demande de Thomas) : la vue 5
      ne présente que l'outil (principe du montage) ; la vue 6 devient « D'abord, tester
      l'appareil sur du connu » (le piège : sur le haut-parleur on ne connaît pas la bonne
      réponse ; résistance de 10 Ω, condensateur de 100 µF avec ses valeurs, deux chaînes,
      la porte), puis « ensuite seulement » la mesure du haut-parleur et la prédiction de
      f_b. Script à 8 min 15. Une autre session avait déjà fait la vidéo (7 min 12 s,
      YouTube non répertorié, voix plus rapide que prévu) et retiré l'encadré de la règle
      de la vue 4 : la vidéo est **en retard** sur les vues 5 et 6 (note en tête de
      `oral/video/RAPPORT.md`). Le JSON du script est la source ; le Markdown et les notes
      HTML se régénèrent depuis lui.
- [x] **Nouveau style « clair élégant » sur toute la présentation du projet**
      (17/11/2026 au soir, maquette des vues 5 et 8 validée par Thomas, puis « tout le PDF
      dans ce style ») : `css/elegant-clair.css` (fond dégradé, panneaux blancs ombrés,
      titres soulignés), page de titre en grille avec les deux photos, schémas
      redessinés (carte son rouge, haut-parleurs, bobine de Brooks en perspective, banc,
      micro en champ proche). Une seule version, claire : `oral/presentation-sombre.pdf`
      est retiré. `oral/presentation.pdf` : 15 pages 4:3, 2,33 Mo, contrôlé page par page
      avec PDFium **et** poppler. Texte dit et notes inchangés. La vidéo d'entraînement
      montre encore l'ancien style.
- [x] **Vue 9 : encadré de sécurité retiré** (17/11/2026, demande de Thomas : « tensions
      élevées derrière l'ampli, sondes ×10, protocole relu par M. Chevalier »). Le texte dit
      le mentionne toujours ; la ligne « à montrer » du script est ajustée. PDF réexportés.
- [x] **Décisions de Thomas du 15/11/2026**, consignées dans
      `DECISIONS-PHASE-0.md` et propagées (feuille de route, MCOT, PARCOURS,
      `criteres_geles.json`) :
      - **D2 tranchée : Butterworth 2**, voie médium inversée ; le report du 13/09
        est levé. Motif de Thomas : près de moitié moins de cuivre qu'en LR2, pour
        un budget qui permette de comparer l'actif (ALI) et les passifs. Reste la
        signature.
      - **D5, option E : montage voie par voie.** Un canal du E-800 par filtre (deux
        sorties du SX-801 vers deux entrées distinctes). La contrainte ≥ 4 Ω se lit
        voie par voie : catalogue 3,29 Ω (disqualifié), candidat 7,08 / 5,27 Ω.
        **À reprendre** : le satellite énergétique et la réponse « coût système » de
        `NOTES-TIPE.md` supposaient le passif sur un seul canal (Thomas en a pris
        note).
      - **D6 provisoire** : $r_{max} = 1{,}5$ Ω, $J_{max} = 3$ A/mm², deux selfs à
        prise intermédiaire, prix sur 25 €/kg (pas de devis). À 350 W permanents,
        1,5 Ω donnerait 3,86 A/mm². Thomas a donc choisi d'**appliquer $J_{max}$ au
        niveau fort de D3**, désormais borné à **≈ 211 W permanents par canal**
        (≈ 41 V eff ; les 9 V eff recommandés en sont loin). Il **accepte** que les
        critères n° 5 et 7 (coût, masse) soient calculés, avec une méthode à écrire.
        Restent : le modèle DCR/prix et le devis.
      - **D9 en partie** : filière PT, TIPE individuel.
      - **1-B4** : wattmètre possédé, 8 Ω et ballast prêtés par le lycée ; rien de
        commandé. Micro de mesure XLR (modèle à relever).
- [ ] **Audit complet du dépôt du 15/11/2026 : défauts trouvés, NON corrigés**
      (en attente de l'accord de Thomas). Tests (171) et chaîne `tout_refaire.py`
      reproductibles ; nombres de contrôle et 332 renvois vérifiés. À corriger :
      1. **« 7,1 % en borne au pire cas » est faux.** C'est ½√(10² + 10²), une
         somme quadratique, pas une borne. Le pire cas est **+11,1 % / −9,1 %**
         (10 % au 1ᵉʳ ordre) ; le 4,1 % GUM est juste. Concerne § Nombres de
         contrôle, `incertitudes.py:500`, LISEZMOI et les tests.
      2. **La chaîne ne calcule jamais f_c au sens du § 04.1.** Sur la charge
         modélisée, l'optimisé croise vers 109 Hz.
      3. **`min|Zin|` est hors de J** : `enumere_e12` est appelé sans `zin_min`.
      4. **Vue 17 de la finale** : 33,4 % dans la figure, 42,6 % dans le texte et
         en A9.
      5. **Oscilloscope** : le code suppose CH2 = V_Rref, alors que le montage A
         du livret branche CH2 = V_tot.
      6. **La chaîne prendrait le CSV synthétique**, ou le premier CSV
         alphabétique, et ne lit pas un export REW.
      7. **`lire_rew`** est faussé par la virgule décimale doublée d'une virgule
         séparatrice.
      8. **Le garde-fou de caisse** ne cherche les pics qu'entre 10 et 100 Hz.
      9. **Les PDF des decks** sont en retard sur le HTML, et la légende de
         l'annexe A6 déborde de la vue.
      10. **Incohérences mineures entre documents** (condensateur des pavillons
          dit inconnu dans `analyse/LISEZMOI.md`, PDF du livret dit périmé à tort,
          etc.).
- [x] **Dépôt organisé pour travailler depuis plusieurs comptes Claude**
      (15/11/2026, demande de Thomas). Tout le travail qui n'existait qu'en local
      a été fusionné sur `main` et poussé : les corrections de la vérification des
      faits du 30/09 (restées dans un worktree), le dossier `dissertation/` (jamais
      versionné). La mémoire de Claude, jusque-là dans le profil Windows du premier
      compte, est versionnée dans `.claude/memoire/` (fiches mises à jour) et
      importée en tête de ce fichier. `.gitattributes` (LF pour les `.py`),
      `.gitignore` (worktrees) et `README.md` § « Reprendre le projet sur un autre
      compte Claude » complètent le dispositif.
- [x] **Vérification des faits du 30/09/2026** (commit 91ab852) : contribution
      personnelle déclarée honnêtement (§ Conventions), VituixCAD et Adams-Roe
      en sources, § 01.10 bis et § 08.5 corrigés, tableau de bord des décisions
      réconcilié. Les PDF n'ont pas été régénérés depuis (§ Conventions).

- [x] **Constat du 16/09/2026 (étudiant) : la caisse du sub est BASS-REFLEX à
      DEUX ÉVENTS**, et 2 pavillons d'ultra-aigu sont câblés en parallèle des
      médiums. D8 de `DECISIONS-PHASE-0.md` est **répondue**. Répercuté ici
      (§ Sujet, § Données à confirmer, § Points scientifiques), dans
      `FEUILLE-DE-ROUTE.md` (phases 1, 2 et 4) et dans `DECISIONS-PHASE-0.md`
      (D3 et D8). **Rien d'autre ne change** : problématique, récit en 4 actes,
      critères, chaîne de mesure, optimisation E12 et portes de validation sont
      inchangés — le modèle à 7-8 paramètres était déjà écrit et testé pour ce
      cas. Propagé depuis dans `REFERENCE-TECHNIQUE.md`, `MCOT.md`,
      `NOTES-TIPE.md`, le code et les deux présentations (16/09/2026).
- [x] **Encadrant désigné : M. Chevalier** (16/09/2026, D10). Restent le contrôle
      de son compte SCEI et l'avertissement sur la fenêtre de mi-juin.
- [x] **Interface de mesure connue** : Focusrite Scarlett Solo 3ᵉ gén. (16/09).
- [x] **Jig d'impédance arbitré le 23/09/2026** par un panel de trois relecteurs
      et un arbitre : montage standard de REW, R_sense = 100 Ω (§ Matériel). Le
      câblage du 16/09 (micro en travers d'une 10 Ω) était faux. Propagé dans le
      livret, REFERENCE-TECHNIQUE.md (§ 02, sous-section Scarlett), PARCOURS.md,
      FEUILLE-DE-ROUTE.md, DECISIONS-PHASE-0.md, NOTES-TIPE.md et les diapositives.
- [x] **PARCOURS.md** (202 actions, A à Z) et **livret de manipulations** écrits ;
      livret relu le 23/09 (voir § Documents).
- [x] **Liste d'achats de la phase 1 établie** (PARCOURS.md, 1-B4) : trois 100 Ω
      (deux à 0,1 % pour le jig, une à 1 % pour l'oscilloscope), une 33 Ω, la 10 Ω
      de validation, un ballast 10 Ω / 5 W, condensateurs étalons, connecteurs.
      **Rien n'est encore commandé.**

- [x] v1 complète (pré-soutenance présentée aux profs début juin 2026 ; finale
      v1 structurée en attente de mesures) — **gelée dans archive-v1/**.
- [x] Pivot v2 acté : FEUILLE-DE-ROUTE.md créée, MCOT.md réécrit (v2),
      CLAUDE.md (ce fichier) réécrit, README mis à jour.
- [x] **REFERENCE-TECHNIQUE.md** rédigée (13 sept. 2026) : compagnon « comment /
      pourquoi » de la feuille de route, dont la section 08 fixe le cadre SCEI
      (oral 15 + 15 min, PDF 4/3 ≤ 5 Mo, limites de mots du MCOT, calendrier).
      C'est elle qui a permis de corriger l'oral « 10 min », le « ±11 % » sur
      f_c et la fenêtre de saisie du MCOT dans les autres documents.
- [x] Documents v2 réalignés sur ce cadre (13 sept. 2026) : CLAUDE.md,
      FEUILLE-DE-ROUTE.md, MCOT.md, README.md, index.html.
- [x] **Dossier `analyse/` écrit et éprouvé** : chaîne complète lecture des
      mesures → ajustement Thiele-Small (5 ou 8 paramètres, aiguillage `auto`) →
      optimisation E12 → figures ; **19 407 lignes de Python dont 4 253 de
      tests** (recompté le 30/09/2026 : 19 319 du 16/09 jusqu'au commit c15a3da,
      19 407 depuis c24324f du 23/09 ; le « 19 313 » écrit ici était périmé),
      **171 tests au vert** (`python -m unittest discover -s analyse/tests`,
      revérifié le 30/09/2026) et `python analyse/tout_refaire.py` en 8 étapes,
      exit 0. *Piège Windows, réglé le 15/11/2026* : sur une extraction avec
      `core.autocrlf=true` (cas des worktrees), **24 sous-cas échouaient**, tous du
      même test de convention (`test_contrat…test_tous_les_sources_sont_utf8_sans_crlf`,
      un sous-cas par fichier `.py`), sans aucune régression du code.
      `.gitattributes` impose désormais LF aux `.py` ; une copie extraite avant
      cette date se répare en ré-extrayant ses `.py` (sans modification en cours).
- [ ] Phase 0 à finir : définition de f_c (D1, appliquée partout mais **gel à
      signer**), critères (D4), 2 niveaux d'écoute (D3, borné par D6), fonction de
      coût (D5, sauf l'option E gelée), confirmation de D6 (provisoire), signature
      de D2 (tranchée le 15/11), positionnements et titre (D9), gabarit D7
      (appliqué, **à signer**) — décisions de l'étudiant, à dater dans
      `DECISIONS-PHASE-0.md`.
- [x] **NOTES-TIPE.md réécrit en v2** (13 sept. 2026) : questions du jury sur le
      problème inverse, l'optimisation E12 et les incertitudes ; la v1 portait
      encore les trois architectures (dont le RC 1er ordre abandonné) et le
      « ≈ 11 % pour un RC ». Les placeholders y restent à combler après mesures.
- [x] **Refonte v2 des deux decks faite** (`pre-soutenance.html`,
      `presentation-finale.html`) : récit en 4 actes, gabarit SCEI **4/3
      (1024×768)**, figures injectées par marqueurs `<!--FIG:nom-->` (7 couples
      dans la présentation finale, 2 dans la pré-soutenance). Le « ± 11 % sur
      f_c » n'y figure plus qu'en **annexe A3, comme contre-exemple explicitement
      réfuté**. Le site Pages reflète donc la v2.
- [x] **PDF régénérés le 23/09/2026** après ces corrections : présentation
      finale 50 pages **1,80 Mo**, pré-soutenance 10 pages 0,51 Mo (sombre et
      claire), livret 90 pages A4 1,80 Mo. Deux défauts d'export corrigés au
      passage : poids (glyphes Type 3 dupliqués → `_alleger_pdf.py`, sans perte)
      et libellés SVG décalés dans le PDF (→ `geometricPrecision`). Détail :
      EXPORT-PDF.md § 3.3 et § 4.
