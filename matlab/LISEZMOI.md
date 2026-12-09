# matlab/ — le calcul du TIPE, sur MATLAB

> **Qui a fait quoi.** Les scripts MATLAB de ce dossier sont **écrits par Thomas**
> (MATLAB R2025, licence du lycée) : décision du 09/12/2026, MATLAB est son seul
> outil de calcul. **Ce fichier-ci et les deux courbes de `essai-aveugle/` sont
> produits par Claude** : c'est un énoncé et un jeu d'essai, pas un programme.
> Claude relit et contrôle ensuite (charte IA du SCEI : Thomas tente d'abord).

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
