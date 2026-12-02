# `analyse/mesures/` — données brutes, en lecture seule

> **Ce qui est dans ce dossier a coûté une séance de banc. Ce qui est dans
> `analyse/resultats/` coûte dix secondes.** Les deux ne se confondent jamais :
> un fichier de `mesures/` est versionné, daté, et **ne se réécrit pas**. Si un
> dépouillement était faux, on rejoue `depouiller()` — on ne corrige pas le
> fichier à la main.
>
> Référence de format : `REFERENCE-TECHNIQUE.md` § 09.3 (format), § 02.11
> (protocole), § 02.12 (tableau de relevé et contrat d'interface avec l'acte 2).
> Le code qui lit et écrit tout cela est `analyse/io_mesures.py`.

---

## 1. Ce que contient le dossier

| Fichier | Statut |
|---|---|
| `exemple_synthetique_sub.csv` | **SYNTHÉTIQUE** — engendré par un modèle **bass-reflex à deux évents**, aucune mesure. Sert à éprouver la chaîne avant la première séance. |
| `AAAA-MM-JJ_etalonnage_{R8,C100uF,C10uF,L18mH}.csv` | *[[à mesurer — phase 1]]* porte de validation sur composants connus (§ 02.8) |
| `AAAA-MM-JJ_sub_caisse_Rref{100,10}.csv` | *[[à mesurer — phase 1]]* le relevé clé, et son recoupement avec l'autre étalon (§ 02.4) |
| `AAAA-MM-JJ_mediums_serie.csv` | *[[à mesurer — phase 1]]* les deux médiums **tels qu'ils sont câblés — pavillons d'ultra-aigu connectés**, jusqu'à 2 kHz |
| `AAAA-MM-JJ_sub_events_champ_proche.csv` | *[[à mesurer — phase 4]]* pression en champ proche : membrane **et** chacun des deux évents (§ 3.2) |
| `rew/`, `scope/` | *[[à créer]]* exports REW (`.txt`/`.zma`) et acquisitions brutes d'oscilloscope, sous le **même nom** que le CSV dépouillé correspondant |
| `composants.csv` | *[[à créer — avant la phase 3]]* valeur nominale, valeur **mesurée**, incertitude, DCR mesurée, prix, date. Un condensateur ±20 % acheté à 150 µF en fait 163 : le design optimal se recalcule sur les valeurs mesurées. |

**Convention de nom** : `AAAA-MM-JJ_dipole_condition.csv`, en minuscules, sans
accent ni espace. La date est celle de la **manip**, pas celle du fichier.

---

## 2. Le format CSV « maison »

Une ligne de titre, puis **une métadonnée par ligne** au format `# clé: valeur`,
puis la ligne de noms de colonnes, puis les points. Séparateur virgule, point
décimal, encodage **UTF-8**, fins de ligne LF, **9 chiffres significatifs**.

```
# TIPE filtrage enceinte -- mesure d impedance
# version_format: 1
# date: 2026-10-05T14:32
# dipole: sub 18 pouces en caisse
# montage: A (dipole a la masse) -- GBF + oscilloscope 2 voies
# R_ref_nominale_ohm: 100
# R_ref_mesuree_ohm: 99.7
# ... (14 cles au total)
f_Hz,V_dipole_V,V_Rref_V,dt_s,module_Z_ohm,phase_deg,u_module_alea_ohm,u_phase_deg
10,0.145651214,2.35589022,0.00840446206,6.18242786,30.2560634,0.122405827,1.5
```

### 2.1 Les huit colonnes obligatoires

| Colonne | Unité | Contenu | Origine |
|---|---|---|---|
| `f_Hz` | Hz | fréquence **lue à l'oscilloscope**, avec toute sa résolution — pas la consigne du GBF | mesure |
| `V_dipole_V` | V | amplitude voie 1 (aux bornes du dipôle) | mesure |
| `V_Rref_V` | V | amplitude voie 2 (aux bornes de l'étalon) | mesure |
| `dt_s` | s | Δt = t(V_Rref) − t(V_dipole), deux passages par zéro **montants** successifs, **avec son signe** | mesure |
| `module_Z_ohm` | Ω | \|Z\| = R_ref · V_d / V_R | **recalculé** |
| `phase_deg` | ° | φ = 360 · f · Δt ; **φ > 0 = charge inductive** | **recalculé** |
| `u_module_alea_ohm` | Ω | incertitude-type **aléatoire** (k = 1), point par point → poids `1/u²` de l'ajustement | calculé |
| `u_phase_deg` | ° | incertitude-type (k = 1) | calculé |

Toute colonne **supplémentaire** est acceptée et conservée : en montage A ou B,
ajouter `V_tot_V`, et — recommandé par le § 02.12 — le **nombre de divisions
occupées** et le **calibre** de chaque voie, sans quoi l'incertitude de gain
n'est pas reconstructible après coup.

### 2.2 Pourquoi les lectures brutes ET les grandeurs dérivées

Si l'on découvre après coup que `R_ref` valait 99,2 Ω et non 99,7, ou qu'une
sonde était en ×10, **la série entière reste exploitable** : on rejoue
`io_mesures.depouiller()`. Un fichier qui ne porterait que \|Z\| n'est pas une
mesure, c'est un dessin. Un test de non-régression impose que les colonnes
dérivées se recalculent depuis les colonnes brutes.

### 2.3 Pourquoi l'incertitude est scindée en deux

Le bruit de lecture est **aléatoire** et varie d'un point à l'autre : il va dans
la colonne `u_module_alea_ohm`. La tolérance de `R_ref` et l'étalonnage de
chaîne sont **systématiques** — ils multiplient *tous* les \|Z\| de la série :
ils vont dans l'en-tête (`u_R_ref_relative_pct`, `u_systematique_relative_pct`)
et s'appliquent **après** l'ajustement, en propagation sur les paramètres
(§ 03.5). Les mélanger fausse le χ², biaise Rₑ et sous-estime les barres
d'erreur des paramètres de Thiele-Small.

### 2.4 Les quatorze métadonnées obligatoires

`version_format`, `date`, `dipole`, `montage`, `R_ref_nominale_ohm`,
`R_ref_mesuree_ohm`, `u_R_ref_relative_pct`, `u_systematique_relative_pct`,
`niveau_Vd_RMS_V`, `temperature_C`, `operateur`, `appareil`,
`Re_DC_avant_ohm`, `Re_DC_apres_ohm`.

Elles sont **refusées si absentes** (`io_mesures.verifier_metadonnees`) : sans
elles, une courbe d'impédance n'est pas reproductible. L'écart `Re_DC` avant /
après mesure le seul échauffement, et c'est lui qui alimente l'étude de dérive
thermique de la phase 4.

---

## 3. Utilisation depuis Python

```python
import io_mesures as E                       # depuis le dossier analyse/

d, meta = E.lire_mesure('mesures/2026-10-05_sub_caisse_Rref100.csv')
erreurs, avertissements = E.valider_mesure(d, meta)

d = E.depouiller(d, meta)                    # rejouer |Z| et phi (R_ref corrigé)
E.ecrire_mesure('mesures/2026-10-05_sub_caisse_Rref100.csv', d, meta)

print(E.diagnostiquer_caisse(d['f_Hz'], d['module_Z_ohm'])['modele'])
print(E.diagnostiquer_grille(d['f_Hz'], d['module_Z_ohm'])['n_points_pic'])
```

`valider_mesure` rend **deux listes**. Les *erreurs* (colonne absente, NaN,
fréquences non croissantes, incertitude ≤ 0, tension ≤ 0, métadonnée manquante)
disqualifient le fichier ; les *avertissements* le laissent lisible mais
signalent : colonnes dérivées incohérentes, grille trop lâche au pic, **deux
pics détectés**, fichier synthétique.

### 3.1 Le diagnostic « deux pics » n'est pas cosmétique

`diagnostiquer_caisse` compte les pics de \|Z\| :

- **un pic** → caisse **close**, modèle de Thiele-Small à **5 paramètres** ;
- **deux pics** encadrant un creux → **bass-reflex** (f_L < f_b < f_H est un
  résultat démontré, § 01.10), et il faut **8 paramètres**.

Ajuster un modèle à 5 paramètres sur une courbe à deux pics **converge** et
donne des valeurs **fausses, sans message d'erreur** : c'est exactement le genre
de piège que le jury cherche.

> **Le constat est fait (2026-09-16).** Le sub est en **bass-reflex, avec deux
> évents** — l'étudiant l'a relevé sur l'enceinte. La décision **D8** de
> `DECISIONS-PHASE-0.md` portait sur ce *constat* : il est répondu, le code
> l'attendait. Ce que la mesure de phase 1 apportera n'est plus le *type* de
> caisse mais ses trois **nombres** — α, f_b et Q_l — encore *[[à mesurer]]*.
> Le diagnostic reste donc branché : il doit maintenant **confirmer** deux pics,
> et signaler si, contre toute attente, il n'en voyait qu'un (évent obstrué,
> bande de balayage trop étroite, ou fuite qui noie le creux).

### 3.2 Ce que le bass-reflex ajoute au protocole

Trois choses, toutes à préparer **avant** la séance :

1. **Descendre assez bas.** Le pic inférieur d'un bass-reflex tombe bien sous
   f_b : sur le modèle illustratif il est à **16 Hz**. Une série qui commence à
   20 Hz le manque, et l'ajustement à 8 paramètres n'a plus de quoi séparer α de
   f_b. Consigne : **balayer depuis 10 Hz**, et densifier de f_b/3 à 3 f_b.
2. **Mesurer la géométrie de la caisse** : volume intérieur, nombre d'évents
   (2), diamètre et longueur de chacun. Elle donne une **prédiction indépendante
   et falsifiable** de f_b par le résonateur de Helmholtz
   (`modele_hp.frequence_accord_helmholtz`), à confronter au f_b *ajusté* sur
   Z(f). Deux chemins vers le même nombre valent mieux que deux fois le même :
   un écart de 5 à 10 % est **attendu** (volume utile, interaction entre évents
   voisins, absorbant) ; un écart de 30 % dénonce une erreur.
3. **En acoustique, la membrane ne suffit plus.** Un bass-reflex a deux sources
   et, sous f_b, elles sont en **opposition de phase**. Le champ proche se
   relève donc sur la membrane **et sur chaque évent**, en module *et en phase*,
   et se recombine par la méthode de **Keele**
   (`modele_hp.somme_champ_proche_bassreflex`) :

   $$p_{\text{total}} = p_D + \sum_i \sqrt{S_i/S_d}\; p_i$$

   La pondération est en **racine des aires**, c'est-à-dire en **rayons** — pas
   en aires. Sur un évent de 100 mm devant une membrane de $S_d = 0{,}119$ m²,
   l'erreur coûterait **11,8 dB** sur la contribution de l'évent.

### 3.3 Le bloc médium se mesure **pavillons connectés**

L'enceinte porte deux pavillons d'ultra-aigu **en parallèle des médiums**. Ils
sont hors périmètre **acoustique** — ils ne rayonnent rien à 100 Hz — mais ils
sont **dans la charge électrique** que voit le passe-haut. La question ouverte
n'est plus *y a-t-il un condensateur en série avec eux ?* — **il est présent**
(constat de Thomas du 16/09/2026) — mais **quelle est sa valeur** `[[à mesurer]]`.

| Câblage | \|Z\| du bloc à 100 Hz (modèle, `MED_TYP` + 2 × 8 Ω) | Conséquence |
|---|---|---|
| pavillons + condensateur 6,8 µF | 23,7 Ω au lieu de 29,3 Ω | **−19 %** : notable, pas anodin |
| pavillons sans condensateur | 3,7 Ω | **−87 %**, sous le minimum de 4 Ω du E-800 ; et les pavillons prennent du 100 Hz à pleine puissance |

*(chiffres produits par `modele_hp.effet_branche_aigu` — un **modèle** sur des
ordres de grandeur étiquetés, pas une mesure)*

**La conséquence pratique est la même dans les deux cas** : on relève le bloc
médium **tel qu'il est câblé**, pavillons connectés, puisque c'est cela que le
filtre voit. La réponse au *[[à vérifier]]* ne change pas le protocole ; elle
change ce qu'on aura le droit d'en dire — et, dans le second cas, elle impose de
**limiter le niveau** des balayages sous 500 Hz.

---

## 4. Formats importés

### 4.1 Export texte REW — la chaîne PRINCIPALE (refait le 02/12/2026)

Depuis l'arbitrage du 23/09/2026, **la mesure principale du projet est l'export
REW de la carte son** (des centaines de points) ; l'oscilloscope n'apporte qu'une
dizaine de points de recoupement. Jusqu'au 02/12/2026 la chaîne ne savait
pourtant lire que le relevé d'oscilloscope : un export REW n'avait **aucun
chemin** vers l'ajustement. C'est corrigé :

```
python analyse/importer_rew.py analyse/mesures/rew/2026-12-20_sub.txt \
    --dipole "sub 18 pouces en caisse" --date 2026-12-20 \
    --u-module-pct 2 --u-phase-deg 2 \
    --origine "A7 du 20/12/2026 : biais moyen 1,2 %, |dphi| max 1,5 deg"
```

- L'export se range **tel quel** dans `rew/` ; le script écrit à côté un CSV au
  **format 2** (cinq colonnes : `f_Hz, module_Z_ohm, phase_deg,
  u_module_alea_ohm, u_phase_deg`) qui porte le nom et l'empreinte SHA-256 de
  l'export. Le format 1 (huit colonnes, lectures brutes) reste celui de
  l'oscilloscope.
- **Les incertitudes ne s'inventent pas** : REW n'en donne aucune. Elles viennent
  de la porte d'étalonnage (livret, A2 à A7) et se passent au script avec leur
  origine ; sans elles, l'import refuse.
- Séparateur et décimale sont détectés **ligne par ligne** ; tout ce qui est
  ambigu ou irrégulier lève une erreur au lieu d'être deviné. L'ancien lecteur
  prenait « 20,5 54,3 -3,5 » (décimale virgule, séparateur espace) pour un
  fichier à séparateur virgule.
- La série importée est prise par `tout_refaire.py` dès que son `dipole`
  contient « sub » ou « grave » : **une mesure réelle passe devant l'exemple
  synthétique** (`io_mesures.choisir_serie_principale`).
- **[[à vérifier sur le premier export réel]]** : l'unité de la colonne 2 (ohm, et
  non dB SPL — contrôlé) et la convention de signe de la phase (positive pour
  une charge inductive : se vérifie sur le condensateur étalon, phase −90°).

### 4.2 CSV d'oscilloscope — `lire_scope(chemin)` puis `depouiller_scope(...)`

Deux conventions, à déclarer (corrigé le 02/12/2026 — le code ne connaissait que
la première alors que le livret câble la seconde) :
- `ch2='Rref'` — montage C, GBF flottant : CH1 = V_dipole, CH2 = V_Rref ;
- `ch2='total'` — **montage A du livret (A6, B4)**, dipôle à la masse :
  CH1 = V_dipole, CH2 = **V_tot**. La tension de la résistance étalon n'est pas
  lue : elle se déduit par soustraction de **phaseurs**, V_R = V_tot − V_dipole.
  Pour un relevé aux curseurs (V_dipole, V_tot, Δt entre les deux),
  `io_mesures.convertir_montage_A` rend V_Rref et Δt au sens du format 1.
  **Ne jamais recopier V_tot dans la colonne `V_Rref_V`** : on obtiendrait
  R·V_d/V_tot, faux de 30 % et plus au pic.
**[[format du modèle du lycée à relever]]** — le lecteur est tolérant (en-tête
quelconque, séparateur auto-détecté, temps reconstruit depuis un `Increment` si
l'appareil n'exporte pas de colonne de temps) et consigne ses hypothèses dans
`meta`.

Le dépouillement se fait par **détection synchrone**, pas au curseur :

| Estimateur | Fenêtre de 10 périodes | Fenêtre de 10,37 périodes |
|---|---|---|
| DFT brute | +0,03 % | **+2,1 %** |
| DFT tronquée à N périodes entières | +0,04 % | +0,03 % |
| **Moindres carrés (`lstsq`, défaut)** | +0,03 % | +0,03 % |

*(valeurs produites par l'auto-test de `io_mesures.py` sur une acquisition
simulée avec bruit et offset ; ordres de grandeur conformes au § 09.3)*

La projection sur un seul point de DFT n'est exacte que si la fenêtre contient
un **nombre entier de périodes** ; sinon la fuite spectrale biaise le résultat
et l'offset continu ne se projette plus à zéro. Une erreur de quelques pour
cent sur \|Z\| ruine l'ajustement de l'acte 2 — **et ne se signale pas**. D'où
le défaut `methode='lstsq'`, valable pour une fenêtre quelconque, qui absorbe
l'offset au passage.

---

## 5. Le fichier `exemple_synthetique_sub.csv`

**DONNÉES SYNTHÉTIQUES — aucune mesure de l'enceinte du projet.** Il est
engendré par `python analyse/io_mesures.py --exemple` à partir du modèle
**bass-reflex à 8 paramètres** de `modele_hp` (`Z_bassreflex8`), avec des
paramètres **typiques de datasheet** (§ 01.13) : Rₑ = 5,4 Ω, Lₑ = 1,9 mH,
R_es = 100 Ω, f_s = **40 Hz** (résonance en **champ libre** : la caisse est dans
le modèle), Q_ms = 6,1, α = 3, f_b = 35 Hz, Q_l = 7. Bruit gaussien de 1,4 % par
voie, **graine fixée** (un tirage non reproductible n'est pas un résultat).

**Il était en caisse close jusqu'au 2026-09-16**, faute de savoir. Le constat de
l'étudiant l'a fait passer en bass-reflex à deux évents — sans quoi la commande
gelée `python analyse/tout_refaire.py` n'exercerait **jamais** le garde-fou de
caisse ni le modèle à 8 paramètres, c'est-à-dire la pièce la plus utile du code.

La courbe qui en sort porte **deux pics** (16,3 Hz / 54 Ω et 85,9 Hz / 64 Ω)
encadrant un **creux** à 34,2 Hz / 6,1 Ω, et \|Z\|(100 Hz) = 22,4 Ω. **Le second
pic tombe en pleine zone de raccord** : c'est ce qui rend l'hypothèse « 8 Ω
résistifs » du filtre catalogue encore plus fausse qu'en caisse close — et c'est
l'argument central du TIPE, renforcé et non affaibli par ce constat.

L'en-tête porte en plus, depuis la même date, la **géométrie de la caisse**
(`geometrie_caisse`, *ILLUSTRATIVE [[à mesurer]]* : 110 L, 2 évents de 100 mm ×
274 mm) et le **f_b prédit** par Helmholtz (`fb_predit_Helmholtz_Hz` = 35,01 Hz,
convention de bout $k=1{,}463$). Les deux y sont pour être **confrontés** au f_b
ajusté sur Z(f) — la prédiction falsifiable du § 3.2, pas une décoration. Le
volume 110 L est celui qui donne $lpha=3$ avec $V_{as}=330$ L, c'est-à-dire
exactement le jeu qui engendre la courbe : les deux constantes ne peuvent plus
se contredire.

**À dire sans détour** : ces cotes d'évent ont été **résolues à l'envers** pour
donner $f_b=35$ Hz. Sur ce fichier de test, la concordance entre le $f_b$
géométrique et le $f_b$ ajusté est donc une **vérification de code**, pas un
résultat — le test falsifiable n'aura lieu que sur les cotes **mesurées** de la
vraie caisse.

Il sert à éprouver toute la chaîne — lecture, validation, ajustement,
optimisation, figures — **avant** la première séance de banc. Aucun chiffre
qui en sort n'est citable comme résultat, et `valider_mesure` le rappelle par
**deux** avertissements à chaque lecture : « fichier déclaré SYNTHÉTIQUE » et
« 2 pics détectés […] la caisse se comporte en BASS-REFLEX ».

---

## 6. Avant de quitter la salle de TP

1. `R_ref` **mesurée** au multimètre (REL), et la température notée.
2. Tableau des κ d'appariement CH1/CH2 **par couple de calibres**.
3. Pour chaque point : fréquence avec toute sa résolution, calibres, nombre de
   divisions occupées, niveau GBF, les deux amplitudes, Δt **avec son signe**.
4. **Type A** : 5 répétitions complètes d'un point de plateau et d'un point de
   pic — c'est la seule source honnête de l'incertitude aléatoire.
5. `Re` DC au multimètre **avant et après**.
6. Trois contrôles de cohérence immédiats : \|Z\|(f_min) > R_e,DC ; φ = 0 au
   sommet du pic ; \|Z\| et φ décroissants vers R_e quand f baisse.
   (Le contrôle v1 « \|Z\| → R_e à 10 Hz » est **faux** : la branche
   motionnelle n'est pas éteinte une octave et demie sous la résonance.)
7. Exporter les acquisitions brutes dans `scope/` **avant** de débrancher.
8. **Bass-reflex (depuis le 2026-09-16)** : balayer **depuis 10 Hz** — le pic
   inférieur est bien sous f_b — et relever **au mètre-ruban** le volume
   intérieur de la caisse et les cotes des **deux** évents (diamètre, longueur).
   Sans ces quatre nombres, la prédiction de f_b par Helmholtz n'existe pas, et
   l'ajustement à 8 paramètres n'a plus rien à contredire.
9. **Bloc médium** : le relever **pavillons connectés**, et noter s'il y a un
   **condensateur en série** avec eux — valeur lue sur le corps, et *mesurée*
   si l'accès le permet. Si ce condensateur n'existe pas, **limiter le niveau**
   du balayage sous 500 Hz : les pavillons y prendraient toute la puissance.
