# -*- coding: utf-8 -*-
"""fabriquer_courbes.py -- courbes d'impedance FABRIQUEES par calcul (Claude, 16/12/2026).

AUCUNE DE CES COURBES N'EST UNE MESURE. Elles servent a deux choses, avant que
l'enceinte soit mesuree :

  * donner a Thomas de quoi ecrire et essayer ses scripts MATLAB (matlab/) ;
  * faire tourner le controle de Claude (analyse/controle.py) de bout en bout, pour
    que le jour de la mesure il ne reste qu'a changer les noms de fichiers.

Chaque fichier imite un export texte de REW (lignes de commentaire en '*', puis trois
colonnes : frequence en Hz, module en ohm, phase en degres) et le DIT dans sa
premiere ligne. Le bruit ajoute (1 % sur le module, 0,5 degre sur la phase,
gaussien) est tire d'une graine fixe : relancer ce script redonne les memes fichiers
a l'octet pres (un test le verifie).

Quatre courbes PUBLIQUES sont fabriquees ici -- leurs valeurs sont ecrites
ci-dessous, il n'y a rien a deviner :

  analyse/repetition/z-events-ouverts.txt    le circuit a huit composants du modele
  analyse/repetition/z-events-bouches.txt    de la presentation du 03/12/2026
  matlab/essai-aveugle/z-bloc-mediums.txt    un bloc mediums + pavillons invente
  matlab/essai-aveugle/z-events-ouverts-bobine-a-pertes.txt
                                             le meme circuit, bobine a pertes

Les deux courbes de l'ESSAI A L'AVEUGLE (matlab/essai-aveugle/z-events-*.txt) ne
viennent PAS de ce script : leurs valeurs sont cachees (reponse-scellee.txt).

    python analyse/fabriquer_courbes.py          # reecrit les quatre fichiers
"""

import os
import sys

import numpy as np

_ICI = os.path.dirname(os.path.abspath(__file__))
_RACINE = os.path.dirname(_ICI)
if _ICI not in sys.path:
    sys.path.insert(0, _ICI)

import controle as CT       # noqa: E402

BRUIT_MODULE = 0.01         # 1 %
BRUIT_PHASE_DEG = 0.5       # degre
POINTS_PAR_OCTAVE = 48
F_DEBUT, F_FIN = 10.0, 1000.0


def circuit_public():
    """Les huit composants du modele de la presentation du 03/12/2026, calcules
    depuis ses parametres (Re 5,4 ohm ; Le 1,9 mH ; Res 100 ohm ; fs 40 Hz ; Qms 6,1 ;
    alpha 3 ; fb 35 Hz ; Ql 7) -- ordres de grandeur, AUCUNE mesure."""
    Re, Le, Res, fs, Qms, alpha, fb, Ql = 5.4, 1.9e-3, 100.0, 40.0, 6.1, 3.0, 35.0, 7.0
    Lces = Res / (2 * np.pi * fs * Qms)
    Cmes = Qms / (2 * np.pi * fs * Res)
    Lceb = Lces / alpha
    Cmep = 1.0 / ((2 * np.pi * fb) ** 2 * Lceb)
    Rel = 2 * np.pi * fb * Lceb / Ql
    return np.array([Re, Le, Res, Lces, Cmes, Lceb, Cmep, Rel])


# Bloc mediums INVENTE pour l'exercice du raccord : deux mediums de 4 ohm en serie,
# chacun decrit par un R-L-C parallele (une seule resonance : charge close), et en
# parallele du tout deux pavillons de 8 ohm derriere 6,8 uF chacun.
MEDIUM_INVENTE = dict(Re=3.2, Le=0.28e-3, Res=30.0, fs=92.0, Qms=5.5,
                      R_pavillon=8.0, C_pavillon=6.8e-6)


# Variante "bobine a pertes" : meme circuit public, mais l'impedance de la bobine
# croit comme (jw)^n avec n < 1 (courants de Foucault dans les pieces polaires),
# normalisee pour valoir 2.pi.f.Le en module a 1 kHz. Un vrai haut-parleur se
# comporte ainsi ; le circuit a huit composants ne peut pas suivre cette courbe.
EXPOSANT_BOBINE_A_PERTES = 0.70


def Z_bloc_mediums(f, p=None):
    p = dict(MEDIUM_INVENTE if p is None else p)
    jw = 2j * np.pi * np.asarray(f, dtype=float)
    L = p['Res'] / (2 * np.pi * p['fs'] * p['Qms'])
    C = p['Qms'] / (2 * np.pi * p['fs'] * p['Res'])
    un = p['Re'] + jw * p['Le'] + 1.0 / (1.0 / p['Res'] + 1.0 / (jw * L) + jw * C)
    branche = (p['R_pavillon'] + 1.0 / (jw * p['C_pavillon'])) / 2.0
    return CT.parallele(2.0 * un, branche)


def grille_export():
    n = int(round(np.log2(F_FIN / F_DEBUT) * POINTS_PAR_OCTAVE))
    return F_DEBUT * 2.0 ** (np.arange(n + 1) / float(POINTS_PAR_OCTAVE))


def bruiter(Z, graine, u_module=BRUIT_MODULE, u_phase_deg=BRUIT_PHASE_DEG):
    rng = np.random.default_rng(graine)
    mod = np.abs(Z) * (1.0 + u_module * rng.standard_normal(Z.size))
    phi = np.degrees(np.angle(Z)) + u_phase_deg * rng.standard_normal(Z.size)
    return mod, phi


def ecrire_export(chemin, f, mod, phi, commentaires):
    lignes = ['* ' + c for c in commentaires]
    lignes += ['* Frequency Step: %d ppo' % POINTS_PAR_OCTAVE,
               '* Start Frequency: %.3f Hz' % f[0], '*',
               '* Freq(Hz) Z(Ohms) Phase(degrees)']
    lignes += ['%.3f %.4f %.3f' % (a, b, c) for a, b, c in zip(f, mod, phi)]
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(lignes) + '\n')


_ENTETE = ('Presentation calquee sur un export texte de REW : lignes de commentaire '
           'en *, puis trois colonnes')

COURBES = (
    # (chemin relatif a la racine, fonction f -> Z, graine, commentaires)
    (os.path.join('analyse', 'repetition', 'z-events-ouverts.txt'),
     lambda f: CT.circuit8(f, circuit_public()), 2026121601,
     ('Courbe FABRIQUEE par calcul (repetition du 16/12/2026) - CE N EST PAS UNE MESURE',
      _ENTETE, 'Mesure simulee : caisson, events ouverts - modele PUBLIC du 03/12/2026')),
    (os.path.join('analyse', 'repetition', 'z-events-bouches.txt'),
     lambda f: CT.circuit8(f, circuit_public(), bouche=True), 2026121602,
     ('Courbe FABRIQUEE par calcul (repetition du 16/12/2026) - CE N EST PAS UNE MESURE',
      _ENTETE, 'Mesure simulee : caisson, events bouches - modele PUBLIC du 03/12/2026')),
    (os.path.join('matlab', 'essai-aveugle', 'z-events-ouverts-bobine-a-pertes.txt'),
     lambda f: CT.circuit8(f, circuit_public(), n=EXPOSANT_BOBINE_A_PERTES), 2026121604,
     ('Courbe FABRIQUEE par calcul (variante bobine a pertes, 16/12/2026) - CE N EST PAS UNE MESURE',
      _ENTETE, 'Mesure simulee : caisson, events ouverts - modele PUBLIC du 03/12/2026, '
               'bobine en (jw)^n')),
    (os.path.join('matlab', 'essai-aveugle', 'z-bloc-mediums.txt'),
     Z_bloc_mediums, 2026121603,
     ('Courbe FABRIQUEE par calcul (exercice du raccord, 16/12/2026) - CE N EST PAS UNE MESURE',
      _ENTETE, 'Mesure simulee : bloc mediums tel que cable (2 mediums en serie, '
               '2 pavillons en parallele) - valeurs INVENTEES')),
)


def fabriquer(racine=_RACINE, bavard=True):
    f = grille_export()
    faits = []
    for rel, fonction, graine, commentaires in COURBES:
        mod, phi = bruiter(fonction(f), graine)
        chemin = os.path.join(racine, rel)
        ecrire_export(chemin, f, mod, phi, commentaires)
        faits.append(chemin)
        if bavard:
            print('ecrit : %s (%d points)' % (rel, f.size))
    return faits


if __name__ == '__main__':
    fabriquer()
