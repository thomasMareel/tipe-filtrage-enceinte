# matlab/ — le calcul du TIPE, sur MATLAB

> **Qui a fait quoi.** Les scripts MATLAB de ce dossier sont **écrits par Thomas**
> (MATLAB R2025, licence du lycée) : décision du 09/12/2026, MATLAB est son seul
> outil de calcul. **Ce fichier-ci et les courbes de `essai-aveugle/` sont
> produits par Claude** : ce sont des énoncés et un jeu d'essai, pas un programme.
> Claude relit et contrôle ensuite (charte IA du SCEI : Thomas tente d'abord), avec
> son propre calcul, fait par un autre chemin (`analyse/controle.py`, en Python).

**Trois exercices, dans l'ordre, tous faisables avant la première mesure** — le
jour où les courbes de l'enceinte existent, il ne reste qu'à changer les noms de
fichiers (§ 9) :

| | Quoi | Où |
|---|---|---|
| (a) | retrouver les huit composants d'un circuit caché | § 1 à 5 |
| (b) | le passe-bas sur cette charge : catalogue, valeurs normalisées, réseau de correction | § 6 |
| (c) | le raccord : passe-haut sur une courbe de bloc médiums, croisement, somme | § 7 |
| en plus | ce qui arrivera sans doute sur la vraie courbe : la bobine à pertes | § 8 |

## 1. L'essai à l'aveugle du 09/12/2026

**But.** Vérifier, avant toute mesure, que la méthode retrouve les composants
d'un circuit quand on les connaît. Claude a calculé deux courbes d'impédance à
partir du circuit ci-dessous, avec **huit valeurs qu'il garde cachées**, et leur a
ajouté un bruit de mesure réaliste (1 % sur le module, 0,5° sur la phase). Thomas
écrit le script, annonce ses huit valeurs, puis on compare.

| Fichier | Rôle |
|---|---|
| `essai-aveugle/z-events-ouverts.txt` | la courbe à ajuster |
| `essai-aveugle/z-events-bouches.txt` | **validation seulement** (étape 10) : elle ne sert pas à l'ajustement |
| `essai-aveugle/reponse-scellee.txt` | les valeurs cachées, voilées en base64, avec leur empreinte SHA-256 ; à n'ouvrir qu'après |
| `essai-aveugle/z-bloc-mediums.txt` | pour l'exercice (c) : un bloc médiums **inventé** (rien de caché, § 7) |
| `essai-aveugle/z-events-ouverts-bobine-a-pertes.txt` | pour le § 8 : le circuit du § 4, avec une bobine à pertes |

**Format des deux courbes.** Les lignes qui commencent par `*` sont des
commentaires ; viennent ensuite trois colonnes séparées par un espace, avec un
point décimal : fréquence (Hz), module (Ω), phase (degrés). 48 points par octave
de 10 Hz à 1 kHz, soit 320 points. La présentation est calquée sur un export texte
de REW. **À vérifier sur le premier vrai export** : l'en-tête, le séparateur et le
signe décimal dépendent des réglages de REW.

## 2. Le circuit : huit composants

```
        Re      Le
 +───[ R ]───[ L ]────┬────────┬────────┬─────────┐
                      │        │        │      [ Lceb ]  air de la caisse
                   [ Res ]  [ Lces ]  [ Cmes ]  [ Cmep ]  air des évents
                      │        │        │      [ Rel ]   fuites
 −────────────────────┴────────┴────────┴─────────┘
       bobine          membrane : pertes,        caisse + évents
                       suspension, masse         (les trois en série)
```

Chaque composant se voit sur la courbe : $R_e$ est le plancher, $L_e$ la remontée
à droite ; les fréquences des deux pics et du creux, avec la largeur des pics,
fixent $L_{ces}$, $C_{mes}$, $L_{ceb}$ et $C_{mep}$ ; les hauteurs des pics et la
profondeur du creux fixent $R_{es}$ et $R_{el}$. Huit inconnues, pour 320 points à
deux nombres chacun.

## 3. Les étapes (ce que le script doit faire)

Unités conseillées pour les huit inconnues : **Ω, mH et µF** (des nombres entre
0,5 et 1 000, plus lisibles que des henrys et des farads).

1. **Lire** le fichier (`readmatrix`, en ignorant les lignes en `*`) ; reconstruire
   l'impédance complexe à partir du module et de la phase (attention aux degrés).
2. **Tracer** le module et la phase en fonction de la fréquence, axe horizontal
   logarithmique (`semilogx`). On doit voir deux pics et un creux.
3. **Écrire la fonction du circuit** : elle reçoit les huit valeurs et un vecteur
   de fréquences, elle rend l'impédance complexe. C'est le calcul à faire d'abord
   sur papier (associations en série et en parallèle).
4. **Contrôler cette fonction** avec le tableau du § 4, avant d'aller plus loin.
5. **Lire des valeurs de départ sur la courbe** : les fréquences $f_L$, $f_b$,
   $f_H$ (pic bas, creux, pic haut), puis
   - $R_e \approx$ le module au creux ; $L_e \approx \mathrm{Im}(Z)/(2\pi f)$ à 1 kHz ;
   - $f_s \approx f_L f_H / f_b$ et $\alpha \approx (f_H^2-f_b^2)(f_b^2-f_L^2)/(f_L^2 f_H^2)$
     (R. H. Small, 1973) ;
   - $R_{es} \approx 1{,}5 \times$ la hauteur du plus grand pic, $Q_{ms} \approx 5$,
     $R_{el} \approx 1\ \Omega$ ;
   - $L_{ces} = R_{es}/(2\pi f_s Q_{ms})$, $C_{mes} = Q_{ms}/(2\pi f_s R_{es})$,
     $L_{ceb} = L_{ces}/\alpha$, $C_{mep} = 1/\big((2\pi f_b)^2 L_{ceb}\big)$.

   Ces relations sont celles d'un circuit RLC parallèle (fréquence propre, facteur
   de qualité) et d'un LC série : **à savoir redémontrer**.
6. **Écrire l'écart** : pour un jeu de huit valeurs, la somme sur tous les points
   de $\lvert Z_{calc}/Z_{mes} - 1 \rvert^2$. L'écart est *relatif* pour que le creux
   (quelques ohms) compte autant que les pics (plusieurs dizaines d'ohms).
7. **Minimiser** cet écart avec `fminsearch`, à partir des valeurs de départ. Relever
   `MaxFunEvals` et `MaxIter` (par `optimset`) : par défaut MATLAB s'arrête à
   200 × 8 = 1 600 évaluations, et il en faut de l'ordre de 1 000 à 1 500.
8. **Juger le résultat** : superposer la courbe calculée et les points ; tracer
   l'écart relatif en chaque point, en %. Attendu ici : environ 1 % en moyenne et
   **sans forme** (c'est le bruit ajouté). Une forme régulière dans les résidus
   voudrait dire que le circuit ne décrit pas la courbe.
9. **Recommencer depuis un autre départ** (les valeurs de départ changées de
   ± 20 %) : on doit retomber sur les mêmes huit valeurs.
10. **Valider sur ce qui n'a pas servi** : évents bouchés, l'air des évents ne bouge
    plus, ce qui revient à remplacer $C_{mep}$ par un fil (à expliquer). Calculer
    cette courbe avec les huit valeurs trouvées, **sans rien réajuster**, et la
    superposer au second fichier.

**À envoyer à Claude** : les huit valeurs, l'écart final, la figure des résidus,
la figure « évents bouchés ». Claude ouvre alors la réponse et compare.

## 4. Valeurs de contrôle pour la fonction du circuit

Avec $R_e = 5{,}4\ \Omega$, $L_e = 1{,}9$ mH, $R_{es} = 100\ \Omega$,
$L_{ces} = 65{,}2$ mH, $C_{mes} = 243$ µF, $L_{ceb} = 21{,}7$ mH,
$C_{mep} = 951$ µF, $R_{el} = 0{,}68\ \Omega$ (le modèle de la présentation du
03/12, **pas** les valeurs cachées) :

| $f$ | 20 Hz | 50 Hz | 100 Hz | 200 Hz |
|---|---|---|---|---|
| module | 13,91 Ω | 7,71 Ω | 22,38 Ω | 5,77 Ω |
| phase | −47,8° | +34,3° | −57,6° | −15,3° |

Évents bouchés ($C_{mep}$ remplacé par un fil), à 100 Hz : 18,59 Ω et −58,8°.

## 5. Ce que Claude a vérifié, et ce qu'il n'a pas pu vérifier

Claude n'a pas MATLAB. Il a imité l'algorithme de `fminsearch` (même simplexe de
départ, mêmes coefficients, même test d'arrêt) avec un autre outil, sur ces deux
fichiers : à partir d'un départ lu comme à l'étape 5, les huit valeurs sont
retrouvées à mieux que 1 % en 1 000 à 1 300 évaluations, et de même sur 100 autres
tirages de bruit. La courbe « évents bouchés » est prédite à 1,2 % près en moyenne,
c'est-à-dire au niveau du bruit. **MATLAB lui-même n'a pas été essayé** : c'est le
rôle de l'essai.

## 6. Exercice (b) : le passe-bas sur cette charge

**But.** Voir ce que devient un filtre calculé pour 8 Ω quand on le branche sur la
charge de l'exercice (a), puis chercher mieux : d'abord en changeant ses valeurs,
ensuite en corrigeant la charge. Le filtre : une bobine $L$ en série (elle a une
résistance $r$), puis un condensateur $C$ en parallèle sur le haut-parleur. Partout
ici $r = 1{,}5\ \Omega$ (valeur provisoire, décision D6).

1. **Écrire la fonction du filtre** : elle reçoit $L$, $C$, $r$, les fréquences et
   l'impédance $Z$ de la charge **point par point** ; elle rend $H$ = tension aux
   bornes du haut-parleur / tension de l'amplificateur, et $Z_{in}$, l'impédance que
   voit l'amplificateur. C'est un diviseur de tension : **à démontrer sur papier**
   (c'est une des démonstrations de ta liste).
2. **La contrôler** avec le tableau ci-dessous, avant d'aller plus loin.
3. **Le filtre de catalogue** (18 mH, 150 µF) sur la courbe `z-events-ouverts.txt`,
   prise telle quelle (aucun circuit n'est nécessaire ici : $Z$ est la colonne du
   fichier). Tracer $20\log_{10}|H|$ et $|Z_{in}|$ ; relever le maximum de la
   réponse et sa fréquence, le minimum de $|Z_{in}|$ et sa fréquence. L'amplificateur
   demande au moins 4 Ω.
4. **Chiffrer l'écart à la cible.** La cible est le passe-bas de Butterworth d'ordre
   2 à 100 Hz, $1/\big(1 + \sqrt2\,jx - x^2\big)$ avec $x = f/100$, abaissé de la
   perte en continu $R_e/(R_e + r)$ que la résistance de la bobine impose quels que
   soient $L$ et $C$. L'écart : la moyenne quadratique, sur les points de 40 à
   250 Hz, de la différence en dB entre la réponse et cette cible. (Définition
   **que tu as retenue le 19/12/2026**, avant toute mesure — décision D5, terme par
   voie ; il reste à la signer dans `DECISIONS-PHASE-0.md`.)
5. **Balayer les valeurs normalisées** : $L$ parmi les 24 valeurs E12 de 1 à 82 mH,
   $C$ parmi les 24 de 10 à 820 µF, soit 576 couples. Garder ceux qui laissent
   $|Z_{in}| \ge 4\ \Omega$ à toute fréquence ; parmi eux, le plus petit écart.
6. **Corriger la charge au lieu du filtre**, avec **tes** huit composants de
   l'exercice (a) : un réseau en parallèle du haut-parleur qui rend l'ensemble
   égal à $R_e$. Il vient de la condition $Z_a Z_b = R_e^2$ (**à démontrer**).
   - Le réseau **exact** : sept pièces, le « dual » du circuit entier. Le calculer et
     vérifier que le haut-parleur en parallèle avec lui vaut $R_e$ à toute fréquence.
     Regarder les valeurs : sont-elles achetables ?
   - Le **piège unique** : un R-L-C série qui n'aplanit que le pic haut, celui du
     raccord, en assimilant ce pic à un R-L-C parallèle (hauteur, fréquence, largeur).
     Arrondir ses trois valeurs à la série E12.
   - Le passe-bas de Butterworth calculé pour $R_e$ (et non pour 8 Ω), arrondi en
     E12, sur la charge corrigée par le piège : écart, maximum, $|Z_{in}|$ minimale.
7. **Le prix de la correction** : la part de la puissance fournie par l'amplificateur
   qui arrive au haut-parleur, sommée sur 40 à 250 Hz (le reste chauffe la bobine et
   la résistance du piège).

**Valeurs de contrôle** (pas celles de l'exercice). Filtre 18 mH, 1,5 Ω, 150 µF :

| Charge | 50 Hz | 100 Hz | 200 Hz | $\lvert Z_{in}\rvert$ à 100 Hz |
|---|---|---|---|---|
| 8 Ω résistifs | −1,62 dB, −40,2° | −3,86 dB, −85,5° | −12,82 dB, −134,7° | 9,96 Ω |
| circuit du § 4 | −3,08 dB, −23,4° | +3,68 dB, −134,3° | −15,24 dB, −134,4° | 4,88 Ω |

Sur le circuit du § 4, aux 320 fréquences des fichiers (48 points par octave) :

| | Écart à la cible | Maximum de la réponse | $\lvert Z_{in}\rvert$ minimale | Part reçue par le haut-parleur |
|---|---|---|---|---|
| catalogue, sur 8 Ω | 0,68 dB | −1,5 dB | 8,98 Ω | 79 % |
| catalogue 18 mH / 150 µF | 4,90 dB | +10,1 dB vers 90 Hz | 3,16 Ω vers 91 Hz | 66 % |
| meilleur couple E12 (351 admissibles sur 576) : 27 mH / 10 µF | 3,89 dB | +5,1 dB | 8,01 Ω | 83 % |
| 12 mH / 220 µF, sans correction | 5,45 dB | +9,6 dB | 2,31 Ω | 53 % |
| 12 mH / 220 µF, avec le piège 5,6 Ω / 8,2 mH / 390 µF | 0,99 dB | +0,5 dB | 4,88 Ω | 26 % |

Réseau exact du circuit du § 4 : $R_e$ = 5,4 Ω en série avec [ 65,2 µF en parallèle
de ( 0,29 Ω + 2 236 µF + 7,09 mH + ( 42,9 Ω // 744 µF // 27,7 mH ) ) ]. Piège avant
arrondi : pic haut à 85,9 Hz et 63,8 Ω, d'où 5,9 Ω, 8,35 mH, 411 µF. Butterworth
pour 5,4 Ω : 12,15 mH et 208 µF.

**À envoyer à Claude**, pour la courbe de l'essai : le maximum de la réponse du
filtre de catalogue et sa fréquence, $|Z_{in}|$ minimale, l'écart ; le couple E12
retenu et son écart ; les trois valeurs du piège, et l'écart obtenu avec lui ; les
deux figures de l'étape 3.

## 7. Exercice (c) : le raccord

**But.** Traiter la voie médium par la même méthode, puis regarder les deux voies
ensemble. `essai-aveugle/z-bloc-mediums.txt` est la courbe d'un bloc médiums
**inventé** (deux médiums en série, deux pavillons en parallèle derrière leurs
condensateurs) : elle n'a rien à voir avec ton enceinte, et rien n'y est caché. On
ne l'ajuste pas : le filtre se calcule directement sur ses points.

1. **Écrire la fonction du passe-haut** : un condensateur $C$ en série, puis une
   bobine $L$ (résistance $r$) en parallèle sur la charge. Même démarche qu'au § 6.
   La contrôler : sur 8 Ω résistifs, avec 150 µF, 18 mH et 1,5 Ω, on doit trouver
   −12,81 dB et +125,0° à 50 Hz ; −3,23 dB et +86,9° à 100 Hz ; −0,20 dB et +41,5° à
   200 Hz.
2. **Le passe-haut de catalogue** (150 µF, 18 mH) sur la courbe du bloc médiums :
   maximum de la réponse, $|Z_{in}|$ minimale, écart à la cible (ici le passe-haut
   de Butterworth, $-x^2/\big(1 + \sqrt2\,jx - x^2\big)$, sans perte : un
   condensateur en série ne coûte aucun niveau en haut de bande).
3. **Le croisement.** $f_c$ est la fréquence, entre 40 et 250 Hz, où les deux voies
   ont le même module (décision D1). La chercher pour les deux filtres de catalogue,
   chacun sur sa courbe.
4. **La somme.** Tracer les deux voies et leur somme, **médium inversé** (décision
   D2 : $H_{grave} - H_{médium}$), puis sans l'inversion : on doit voir un creux
   profond à la place d'une bosse. Expliquer pourquoi (déphasage entre les voies).
5. **Chercher mieux** : le meilleur couple E12 pour le passe-haut (même balayage
   qu'au § 6), puis le raccord obtenu avec la voie grave corrigée par le piège.

**Valeurs de contrôle** : les deux filtres de catalogue sur 8 Ω résistifs, avec
$r = 1{,}5\ \Omega$, se croisent à 96,4 Hz ; chaque voie y est à −3,6 dB ; la somme
avec inversion y vaut +2,4 dB ; sans inversion elle plonge de plus de 20 dB.

Ces sommes portent sur les **tensions aux bornes** des haut-parleurs : elles
supposent les deux voies de même sensibilité et ne disent rien du rayonnement. À
dire tel quel à l'oral.

**À envoyer à Claude** : le maximum, $|Z_{in}|$ minimale et l'écart du passe-haut
de catalogue ; $f_c$ et la valeur de la somme à $f_c$ pour les filtres de
catalogue ; le couple E12 retenu ; la figure de l'étape 4.

## 8. Ce qui arrivera sans doute sur la vraie courbe : la bobine à pertes

Le circuit à huit composants prend la bobine pour une inductance pure. Celle d'un
vrai haut-parleur ne l'est pas : des courants de Foucault circulent dans les pièces
polaires, et son impédance monte moins vite que la fréquence, avec une phase
inférieure à 90° (Vanderkooy 1989, Leach 2002 : `REFERENCE-TECHNIQUE.md` § 01.12). Le
signe, sur la courbe mesurée : des **résidus qui ont une forme**, surtout en haut
de bande — et alors les six composants mécaniques sont faux eux aussi, sans aucun
message d'erreur.

`essai-aveugle/z-events-ouverts-bobine-a-pertes.txt` permet de s'y préparer : c'est
le circuit du § 4 (valeurs connues), avec une bobine à pertes.

1. Passer ton script de l'exercice (a) dessus, sans rien changer. Attendu : un
   écart relatif moyen d'environ **11 %**, des résidus en forme de vague, et des
   composants très loin de ceux du § 4 ($R_{es}$ vers 57 Ω au lieu de 100).
2. Remplacer l'impédance de la bobine, $2\pi j f L_e$, par
   $2\pi f_0 L_e\,(jf/f_0)^n$ avec $f_0 = 1$ kHz, et ajouter $n$ aux inconnues
   (départ : $n = 1$, qui redonne l'inductance pure). Attendu : $n \approx 0{,}70$,
   un écart moyen revenu vers 1 %, des résidus sans forme, et les huit valeurs du
   § 4 à 2 % près.
3. Essayer aussi de restreindre l'ajustement à 10 – 300 Hz avec huit composants :
   attendu, **cela ne suffit pas** (5 % d'écart, composants encore faux).

Neuf nombres au lieu de huit, donc, si la vraie courbe le demande — et seulement si
elle le demande : c'est la forme des résidus qui décide, pas une préférence.

## 9. Le jour de la mesure

1. **Exporter** de REW, en texte, les trois mesures (menu *File → Export* ; l'intitulé
   exact est à relever ce jour-là) et les ranger **telles quelles**, sans les
   retoucher, dans `analyse/mesures/rew/` :
   `AAAA-MM-JJ_sub_events_ouverts.txt`, `AAAA-MM-JJ_sub_events_bouches.txt`,
   `AAAA-MM-JJ_mediums_tel_que_cable.txt` (la date est celle de la manipulation).
2. **Ouvrir un des fichiers** et vérifier ce que le § 1 suppose : lignes d'en-tête
   en `*`, trois colonnes, séparateur, signe décimal, module en ohms (et non un
   niveau en dB), phase en degrés. Adapter la lecture si besoin.
3. **Toi** : changer les noms de fichiers dans tes scripts (a), (b), (c) ; les
   lancer ; regarder d'abord les résidus (§ 8).
4. **Claude** : `python analyse/controle.py --ouverts … --bouches … --mediums …
   --sortie analyse/controles/AAAA-MM-JJ`, qui écrit une fiche de tous les nombres
   et quatre figures. Un exemple, sur des courbes fabriquées, est dans
   `analyse/repetition/fiche-resultats.md`.
5. **Comparer** tes nombres et ceux de la fiche. Un désaccord de plus de 1 à 2 % se
   cherche avant d'écrire quoi que ce soit.
6. **Reporter** : le rapport max/min de $|Z|$ dans la problématique, $f_b$ et sa
   comparaison à ta prédiction signée, la bosse du filtre de catalogue (la porte du
   projet : plus de 5 dB ?), puis `ETAT.md` et `JOURNAL.md`.
