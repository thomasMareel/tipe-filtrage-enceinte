# Répétition du 16/12/2026 — le contrôle de Claude sur des courbes fabriquées

> **COURBES FABRIQUÉES PAR CALCUL — CE NE SONT PAS DES MESURES.** Aucun nombre de cette fiche ne décrit l'enceinte.
> Fiche produite par `analyse/controle.py`, le script de **contrôle de Claude** (Python). Ce n'est pas le calcul du TIPE : celui-ci se fait sur MATLAB, par Thomas.

| Courbe | Fichier | Points | Bande |
|---|---|---|---|
| ouverts | `z-events-ouverts.txt` | 320 | 10 à 1001 Hz |
| bouches | `z-events-bouches.txt` | 320 | 10 à 1001 Hz |
| mediums | `z-bloc-mediums.txt` | 320 | 10 à 1001 Hz |

Réglages : bobine du filtre de résistance 1,5 Ω ; raccord visé 100 Hz ; forme jugée sur 40 à 250 Hz ; l'amplificateur demande au moins 4 Ω.

## 1. La charge : ce que le filtre voit

| Repère | Fréquence | Module |
|---|---|---|
| pic bas | 16,3 Hz | 54,5 Ω |
| pic haut | 85,8 Hz | 63,5 Ω |
| creux | 34,3 Hz | 6,08 Ω |
| à 100 Hz | — | 22,6 Ω à −57,2° |

Rapport max|Z| / min|Z| : **11,7** sur toute la bande, **11,7** sur 40 – 250 Hz (de 5,4 à 63,4 Ω).

## 2. Le circuit équivalent : huit composants

| Composant | Rôle | Départ lu sur la courbe | Valeur ajustée | Incertitude due au bruit |
|---|---|---|---|---|
| Re | résistance de la bobine | 6,075 Ω | **5,394 Ω** | ± 0,09 % |
| Le | inductance de la bobine | 1,830 mH | **1,901 mH** | ± 0,12 % |
| Res | pertes de la membrane | 95,32 Ω | **100,7 Ω** | ± 0,85 % |
| Lces | souplesse de la suspension | 74,47 mH | **65,21 mH** | ± 0,12 % |
| Cmes | masse mobile | 204,9 µF | **242,6 µF** | ± 0,11 % |
| Lceb | air de la caisse | 25,81 mH | **21,77 mH** | ± 0,12 % |
| Cmep | air des évents | 834,5 µF | **951,2 µF** | ± 0,12 % |
| Rel | fuites de la caisse | 1,000 Ω | **0,685 Ω** | ± 0,87 % |

Les mêmes sous l'autre forme : f_s = 40,01 Hz, Q_ms = 6,14, Q_es = 0,33, Q_ts = 0,31, α = 2,99, f_b = 34,97 Hz, Q_l = 7,0.

- **Écart final** Σ|Z_calc/Z_mes − 1|² = **0,0573** ; écart relatif moyen 1,17 %, maximal 3,47 % (à 46 Hz).
- **Forme des résidus** (autocorrélation au rang 1 ; proche de 0 = du bruit, proche de 1 = une forme) : module 0,13, phase 0,02.
- **Simplexe réglé comme `fminsearch`**, même départ : 790 évaluations, écart 0,0573, valeurs à 0,00 % au plus de celles ci-dessus.
- **Autres départs** : 20 tirés à ± 30 % ; **20** retombent sur les mêmes huit valeurs.

**La bobine est-elle une inductance pure ?** Trois lectures de la même courbe ; si elles s'accordent, le circuit à huit composants suffit.

| Lecture | Exposant n | Écart moyen | Forme (module) | R_e | R_es | L_ces | C_mes | L_ceb | C_mep | R_el |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 composants, toute la bande | 1,000 | 1,17 % | 0,13 | 5,394 | 100,7 | 65,21 | 242,6 | 21,77 | 951,2 | 0,685 |
| 8 composants, 10 à 300 Hz | 1,000 | 1,19 % | 0,20 | 5,397 | 100,5 | 65,25 | 242,4 | 21,79 | 950,6 | 0,684 |
| bobine à pertes (exposant n libre) | 0,999 | 1,17 % | 0,13 | 5,391 | 100,8 | 65,22 | 242,6 | 21,78 | 951,0 | 0,687 |

Écart maximal entre ces lectures sur les six composants mécaniques : **0,2 %**.

## 3. Validation : évents bouchés (rien n'est réajusté)

- Courbe prédite contre courbe lue : écart relatif moyen **1,18 %**, maximal 3,08 % (à 11 Hz) ; forme des résidus : module −0,01, phase −0,04.
- Pic unique : lu à 79,99 Hz (68,1 Ω), prédit à 80,00 Hz (69,3 Ω).
- **Accord f_b** : 35,04 Hz par les trois fréquences ; 34,97 Hz d'après les composants ; 34,29 Hz au creux du module. (La lecture par les trois fréquences multiplie par 6 l'erreur de position du pic haut.)

## 4. Le passe-bas sur cette charge

| | valeurs | écart à la cible (dB) | maximum de la réponse (dB) | impédance minimale vue par l'ampli (Ω) | rendement |
|---|---|---|---|---|---|
| catalogue, sur 8 Ω (référence) | 18,0 mH / 150 µF | 0,68 | −1,5 (à 22 Hz) | 8,98 (à 60 Hz) | 79 % |
| **catalogue, sur la courbe** | 18,0 mH / 150 µF | 4,91 | +10,1 (à 90 Hz) | 3,18 (à 91 Hz) | 66 % |
| catalogue, sur le circuit ajusté | 18,0 mH / 150 µF | 4,91 | +10,1 (à 89 Hz) | 3,16 (à 90 Hz) | 66 % |
| **meilleur couple E12 admissible** | 27,0 mH / 10 µF | 3,89 | +5,1 (à 100 Hz) | 7,92 (à 26 Hz) | 83 % |
| meilleur couple E12 sans la contrainte | 4,7 mH / 820 µF | 3,73 | +4,0 (à 77 Hz) | 1,59 (à 84 Hz) | 18 % |
| bobine de 18 mH seule | 18,0 mH / 0 µF | 4,46 | +3,9 (à 104 Hz) | 7,80 (à 26 Hz) | 83 % |

**Bosse du filtre de catalogue** (son maximum sur la courbe, rapporté à son maximum sur 8 Ω) : **11,5 dB**. Porte du projet : elle doit dépasser 5 dB.

Balayage des 576 couples E12 : 351 laissent au moins 4 Ω à l'amplificateur, dont 17 à moins de 0,3 dB du meilleur. Le même balayage fait sur le circuit ajusté désigne 27,0 mH / 10 µF.

*Écart à la cible* : écart quadratique moyen, sur 40 – 250 Hz, entre la réponse et la cible de Butterworth abaissée de la perte en continu dans la bobine (ici −2,1 dB). Définition du terme par voie de la décision D5 (`DECISIONS-PHASE-0.md`).

## 5. Corriger la charge : réseau tiré des composants

**Réseau exact** (référence théorique, en parallèle du haut-parleur) : R0 = 5,39 Ω en série avec [ Cz = 65,3 µF en parallèle de ( R1 = 0,29 Ω + C1 = 2241 µF + L1 = 7,06 mH + ( R2 = 42,5 Ω // C2 = 748 µF // L2 = 27,7 mH ) ) ]. Monté sur la courbe, l'ensemble reste à 2,6 % près égal à R_e.

**Piège unique sur le pic haut**, calculé à la main sur le circuit ajusté : pic à 85,8 Hz, 63,9 Ω ; largeur de 70,9 à 103,6 Hz ; Q = 9,03 ; R_p = 58,5 Ω, L_p = 12,0 mH, C_p = 286 µF. D'où le piège R = 5,9 Ω, L = 8,3 mH, C = 413 µF — en valeurs normalisées **5,6 Ω, 8,2 mH, 390 µF**.

Passe-bas de Butterworth calculé pour R_e : 12,1 mH et 209 µF, soit 12,0 mH et 220 µF en valeurs normalisées.

| | valeurs | écart à la cible (dB) | maximum de la réponse (dB) | impédance minimale vue par l'ampli (Ω) | rendement |
|---|---|---|---|---|---|
| ce filtre, sans correction | 12,0 mH / 220 µF | 5,46 | +9,6 (à 90 Hz) | 2,33 (à 92 Hz) | 53 % |
| **ce filtre, avec le piège** | 12,0 mH / 220 µF | 0,99 | +0,5 (à 19 Hz) | 4,86 (à 26 Hz) | 26 % |

Résistance du piège : 86 mW par volt² à l'amplificateur, au pire à 76 Hz. Le rendement ne compte que la puissance reçue par le haut-parleur.

## 6. Conclusion : la voie médium et le raccord

Bloc médiums : pic 88,4 Hz (64,3 Ω) ; 37,5 Ω à −51,2° à 100 Hz ; rapport max/min 9,0 sur 40 – 250 Hz.

| | valeurs (L / C) | écart à la cible (dB) | maximum de la réponse (dB) | impédance minimale vue par l'ampli (Ω) | rendement |
|---|---|---|---|---|---|
| passe-haut de catalogue, sur 8 Ω | 18,0 mH / 150 µF | 0,32 | +0,0 (à 459 Hz) | 7,56 (à 185 Hz) | 94 % |
| **passe-haut de catalogue, sur la courbe** | 18,0 mH / 150 µF | 4,95 | +9,7 (à 92 Hz) | 3,62 (à 91 Hz) | 70 % |
| **meilleur couple E12 admissible** | 10,0 mH / 150 µF | 3,95 | +6,2 (à 112 Hz) | 4,17 (à 108 Hz) | 60 % |
| meilleur couple E12 sans la contrainte | 1,2 mH / 560 µF | 0,97 | +1,5 (à 261 Hz) | 1,80 (à 202 Hz) | 14 % |

Balayage : 348 couples sur 576 laissent au moins 4 Ω à l'amplificateur.

| Raccord (médium inversé) | Passe-bas | Passe-haut | Croisement f_c | Niveau des voies à f_c | Déphasage entre voies à f_c | Somme à f_c | Écart de forme de la somme | Creux de la somme sans l'inversion |
|---|---|---|---|---|---|---|---|---|
| catalogue, sur 8 Ω (référence) | 18,0 mH / 150 µF | 18,0 mH / 150 µF | 96,4 Hz | −3,6 dB | 8° | 2,4 dB | **0,46 dB** | −20,9 dB |
| **catalogue, sur les deux courbes** | 18,0 mH / 150 µF | 18,0 mH / 150 µF | 91,5 Hz | 9,5 dB | −10° | 15,5 dB | **4,45 dB** | −7,6 dB |
| meilleur couple E12 de chaque voie, sans correction | 27,0 mH / 10 µF | 10,0 mH / 150 µF | 103,3 Hz | 4,7 dB | −10° | 10,7 dB | **3,97 dB** | −12,0 dB |
| voie grave corrigée par le piège | 12,0 mH / 220 µF | 10,0 mH / 150 µF | 84,6 Hz | −3,5 dB | −38° | 2,0 dB | **2,30 dB** | −7,6 dB |

Ces sommes portent sur les **tensions aux bornes des haut-parleurs** : elles supposent les deux voies de même sensibilité et ne disent rien du rayonnement. Ce n'est pas une réponse acoustique. Écart de forme de la somme : écart quadratique moyen à la somme cible sur 40 – 250 Hz, moyenne retirée (le niveau d'ensemble est libre, pas le niveau relatif des voies).
