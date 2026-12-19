# -*- coding: utf-8 -*-
"""controle.py -- le CONTROLE, par Claude, des calculs du plan du 09/12/2026.

CE QUE C'EST, ET CE QUE CE N'EST PAS. Depuis la decision D12 (Thomas, 09/12/2026)
le calcul du TIPE se fait sur MATLAB, par des scripts que Thomas ecrit dans
matlab/. Ce fichier n'est donc PAS l'outil du TIPE et ne sera pas presente : c'est
le moyen qu'a Claude, qui n'a pas MATLAB, de refaire les memes calculs par un autre
chemin pour controler les nombres que Thomas annonce. Il a ete ecrit par Claude,
le 16/12/2026, avant toute mesure, pour que le jour ou les courbes existent il n'y
ait plus qu'a lui donner les fichiers.

Il suit le plan D11 (le caisson en detail, le raccord en conclusion) :

  1. lire les exports texte de REW (caisson events ouverts, events bouches, bloc
     mediums tel qu'il est cable) ;
  2. reperes de la charge : pics, creux, |Z| a 100 Hz, rapport max/min ;
  3. identification du circuit equivalent a HUIT composants par moindres carres de
     l'ecart relatif complexe  somme |Z_calc/Z_mes - 1|^2  -- la meme grandeur que
     dans le script MATLAB (matlab/LISEZMOI.md, etape 6), minimisee ici de deux
     facons : Levenberg-Marquardt, et le simplexe de Nelder-Mead regle comme
     fminsearch ;
  4. validation sur ce qui n'a pas servi : la courbe events bouches predite sans
     rien reajuster ; f_b par la methode des trois frequences ;
  5. le passe-bas sur cette charge : filtre de catalogue, balayage des valeurs
     normalisees E12, reseau de correction tire des composants ;
  6. en conclusion, le passe-haut sur la courbe du bloc mediums et le raccord des
     deux voies (croisement, somme, polarite).

Lancement, depuis la racine du depot :

    python analyse/controle.py --ouverts F1 [--bouches F2] [--mediums F3]
                               --sortie DOSSIER [--dcr 1.5] [--fc 100]

Sorties dans DOSSIER : fiche-resultats.md (a lire), resultats.json (tous les
nombres), et quatre figures PNG.

AUCUNE MESURE DE L'ENCEINTE N'EXISTE AU 16/12/2026 : tout ce que ce script a
produit jusqu'ici l'a ete sur des courbes FABRIQUEES par calcul.
"""

import argparse
import json
import os
import sys
from collections import OrderedDict

import numpy as np
from scipy import optimize

_ICI = os.path.dirname(os.path.abspath(__file__))
if _ICI not in sys.path:
    sys.path.insert(0, _ICI)

import filtre as F          # noqa: E402
import io_mesures as IO     # noqa: E402

# ----------------------------------------------------------------------------------
# 0. Constantes
# ----------------------------------------------------------------------------------

NOMS = ('Re', 'Le', 'Res', 'Lces', 'Cmes', 'Lceb', 'Cmep', 'Rel')
# unites d'affichage : celles conseillees a Thomas (ohm, mH, uF)
FACTEURS = np.array([1.0, 1e3, 1.0, 1e3, 1e6, 1e3, 1e6, 1.0])
UNITES = ('\u03a9', 'mH', '\u03a9', 'mH', 'µF', 'mH', 'µF', '\u03a9')
ROLES = ('résistance de la bobine', 'inductance de la bobine', 'pertes de la membrane',
         'souplesse de la suspension', 'masse mobile', 'air de la caisse',
         "air des évents", 'fuites de la caisse')

BANDE_AJUSTEMENT = (10.0, 1000.0)     # Hz, celle de l'essai a l'aveugle
BANDE_FORME = (40.0, 250.0)           # Hz, bande ou l'on juge la forme du filtre
DCR_DEFAUT = 1.5                      # ohm, D6 provisoire
ZIN_MIN = 4.0                         # ohm, minimum admis par le t.amp E-800
L_CATALOGUE, C_CATALOGUE = 18e-3, 150e-6
W_REF = 2.0 * np.pi * 1000.0          # pulsation de reference de la bobine a pertes

E12 = np.array([1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2])
L_E12 = np.concatenate([E12 * 1e-3, E12 * 1e-2])     # 1,0 a 82 mH  (24 valeurs)
C_E12 = np.concatenate([E12 * 1e-5, E12 * 1e-4])     # 10 a 820 uF  (24 valeurs)


# ----------------------------------------------------------------------------------
# 1. Le circuit a huit composants
# ----------------------------------------------------------------------------------

def circuit8(f, c, bouche=False, n=1.0):
    """Impedance du circuit equivalent du haut-parleur en caisse bass-reflex.

        Re -- Le -- [ Res // Lces // Cmes // (Lceb + Cmep + Rel en serie) ]

    c = (Re, Le, Res, Lces, Cmes, Lceb, Cmep, Rel) en ohm, henry, farad.
    bouche=True : events obtures, l'air des events ne bouge plus -- Cmep est
    remplace par un fil, la caisse devient close.
    n : exposant de la bobine. n = 1 est l'inductance pure du circuit a huit
    composants. n < 1 est une bobine A PERTES (semi-inductance), ecrite
    jw.Le.(jw/w_ref)^(n-1) pour que Le reste "l'inductance a 1 kHz" : c'est une
    variante de DIAGNOSTIC, pas un neuvieme composant du circuit de Thomas.
    """
    Re, Le, Res, Lces, Cmes, Lceb, Cmep, Rel = [float(x) for x in c]
    jw = 2j * np.pi * np.asarray(f, dtype=float)
    Z_caisse = jw * Lceb + Rel
    if not bouche:
        Z_caisse = Z_caisse + 1.0 / (jw * Cmep)
    Y = 1.0 / Res + 1.0 / (jw * Lces) + jw * Cmes + 1.0 / Z_caisse
    Z_bobine = jw * Le
    if n != 1.0:
        Z_bobine = Z_bobine * (jw / W_REF) ** (n - 1.0)
    return Re + Z_bobine + 1.0 / Y


def parametres_equivalents(c):
    """Les memes huit nombres sous la forme "frequences et facteurs de qualite"."""
    Re, Le, Res, Lces, Cmes, Lceb, Cmep, Rel = [float(x) for x in c]
    fs = 1.0 / (2.0 * np.pi * np.sqrt(Lces * Cmes))
    fb = 1.0 / (2.0 * np.pi * np.sqrt(Lceb * Cmep))
    Qms = Res * np.sqrt(Cmes / Lces)
    Qes = 2.0 * np.pi * fs * Cmes * Re
    alpha = Lces / Lceb
    return OrderedDict([
        ('fs_Hz', fs), ('Qms', Qms), ('Qes', Qes), ('Qts', Qms * Qes / (Qms + Qes)),
        ('alpha', alpha), ('fb_Hz', fb), ('Ql', 2.0 * np.pi * fb * Lceb / Rel),
        ('fC_theorique_Hz', fs * np.sqrt(1.0 + alpha)),
    ])


# ----------------------------------------------------------------------------------
# 2. Lecture et reperes de la courbe
# ----------------------------------------------------------------------------------

def lire_courbe(chemin, bande=BANDE_AJUSTEMENT):
    """Export texte REW -> (f, Z complexe, meta), restreint a la bande."""
    f, mod, phi, meta = IO.lire_rew(chemin)
    Z = mod * np.exp(1j * np.radians(phi))
    m = (f >= bande[0] * 0.99) & (f <= bande[1] * 1.01)
    meta['n_points_bande'] = int(m.sum())
    meta['bande_Hz'] = [float(f[m][0]), float(f[m][-1])]
    entete = ' '.join(meta.get('entete_brute', [])).upper()
    meta['fabriquee'] = any(mot in entete for mot in ('FABRIQU', 'SYNTH', 'SIMUL'))
    return f[m], Z[m], meta


def _lisser(y, k):
    if k <= 1:
        return y
    noyau = np.ones(k) / k
    return np.convolve(np.pad(y, k // 2, mode='edge'), noyau, mode='valid')[:y.size]


def _affiner(f, mod, i, maximum=True, marge=1.10, demi_min=3):
    """Extremum affine par une parabole en ln f, sur une fenetre qui s'adapte a sa
    largeur : tous les points contigus dont le module est a moins de 10 % de celui
    du point i (un creux large prend une fenetre large, un pic pointu une fenetre
    etroite). C'est ce qui rend la lecture peu sensible au bruit de mesure.

    Pour un PIC la parabole est ajustee sur 1/|Z|^2 : pres d'une resonance
    |Z|^2 ~ Rp^2/(1 + 4.Q^2.ln^2(f/f0)), donc 1/|Z|^2 EST une parabole en ln f, et
    la hauteur lue n'est pas rabotee. Pour un CREUX, sur ln|Z|."""
    y = np.log(mod)
    seuil = np.log(marge)
    a = i
    while a > 0 and abs(y[a - 1] - y[i]) < seuil:
        a -= 1
    b = i
    while b < f.size - 1 and abs(y[b + 1] - y[i]) < seuil:
        b += 1
    a, b = min(a, max(0, i - demi_min)), max(b, min(f.size - 1, i + demi_min))
    x = np.log(f[a:b + 1])
    g = 1.0 / mod[a:b + 1] ** 2 if maximum else y[a:b + 1]
    p = np.polyfit(x - x.mean(), g, 2)
    if p[0] <= 0:                                   # dans les deux cas on cherche un minimum de g
        return float(f[i]), float(mod[i])
    xs = -p[1] / (2.0 * p[0])
    gs = np.polyval(p, xs)
    if abs(xs) > (x[-1] - x[0]) / 2.0 or (maximum and gs <= 0):
        return float(f[i]), float(mod[i])
    return float(np.exp(xs + x.mean())), float(gs ** -0.5 if maximum else np.exp(gs))


def reperes_courbe(f, Z, bande=(10.0, 400.0)):
    """Pics et creux de |Z| : les deux pics les plus marques et le creux entre eux
    (une seule bosse -> 'pics' n'a qu'un element). Positions affinees par parabole,
    donc peu sensibles au bruit de mesure."""
    m = (f >= bande[0]) & (f <= bande[1])
    fb_, mod = f[m], np.abs(Z[m])
    y = _lisser(np.log(mod), 7)
    idx = [i for i in range(2, y.size - 2) if y[i] > y[i - 1] and y[i] >= y[i + 1]]
    # proeminence : hauteur au-dessus du plus haut des deux minima encadrants
    cand = []
    for i in idx:
        g = y[:i][::-1]
        d = y[i + 1:]
        mg = np.min(g[:np.argmax(g > y[i])] if np.any(g > y[i]) else g) if g.size else y[i]
        md = np.min(d[:np.argmax(d > y[i])] if np.any(d > y[i]) else d) if d.size else y[i]
        cand.append((y[i] - max(mg, md), i))
    cand = sorted([c for c in cand if c[0] > np.log(1.15)], reverse=True)[:2]
    pics = sorted(i for _, i in cand)
    rep = OrderedDict(pics=[], creux=None)
    for i in pics:
        j = max(0, i - 3) + int(np.argmax(mod[max(0, i - 3):i + 4]))
        fp, zp = _affiner(fb_, mod, j, maximum=True)
        rep['pics'].append(OrderedDict(f_Hz=fp, module_ohm=zp))
    if len(pics) == 2:
        j = pics[0] + int(np.argmin(y[pics[0]:pics[1] + 1]))
        fc, zc = _affiner(fb_, mod, j, maximum=False)
        rep['creux'] = OrderedDict(f_Hz=fc, module_ohm=zc)
    return rep


def valeur_a(f, Z, f0):
    """Z interpolee a f0 (module en log, phase deroulee, sur ln f)."""
    lf = np.log(f)
    mod = np.exp(np.interp(np.log(f0), lf, np.log(np.abs(Z))))
    phi = np.interp(np.log(f0), lf, np.unwrap(np.angle(Z)))
    return mod * np.exp(1j * phi)


def reperes_charge(f, Z):
    """Les nombres que la problematique attend : rapport max/min, |Z| a 100 Hz."""
    rep = reperes_courbe(f, Z)
    mod = np.abs(Z)
    z100 = valeur_a(f, Z, 100.0)
    out = OrderedDict(rep)
    out['Z_100Hz_module_ohm'] = float(abs(z100))
    out['Z_100Hz_phase_deg'] = float(np.degrees(np.angle(z100)))
    for nom, (a, b) in (('bande_complete', (f[0], f[-1])), ('40_250Hz', BANDE_FORME)):
        m = (f >= a) & (f <= b)
        out['max_sur_min_' + nom] = float(mod[m].max() / mod[m].min())
        out['max_ohm_' + nom] = float(mod[m].max())
        out['min_ohm_' + nom] = float(mod[m].min())
    return out


# ----------------------------------------------------------------------------------
# 3. Identification : valeurs de depart, ajustement, diagnostics
# ----------------------------------------------------------------------------------

def depart_depuis_courbe(f, Z):
    """Valeurs de depart lues sur la courbe, EXACTEMENT comme l'etape 5 de
    matlab/LISEZMOI.md (relations de R. H. Small, 1973)."""
    rep = reperes_courbe(f, Z)
    if len(rep['pics']) < 2 or rep['creux'] is None:
        raise ValueError("depart_depuis_courbe : la courbe n'a pas deux pics et un creux "
                         "-- ce n'est pas une charge bass-reflex (ou la bande est trop "
                         "etroite)")
    fL, fH = rep['pics'][0]['f_Hz'], rep['pics'][1]['f_Hz']
    fb = rep['creux']['f_Hz']
    Re = rep['creux']['module_ohm']
    Le = float(np.imag(Z[-1]) / (2.0 * np.pi * f[-1]))
    if Le <= 0:
        Le = 1e-3
    fs = fL * fH / fb
    alpha = (fH ** 2 - fb ** 2) * (fb ** 2 - fL ** 2) / (fL ** 2 * fH ** 2)
    Res = 1.5 * max(p['module_ohm'] for p in rep['pics'])
    Qms, Rel = 5.0, 1.0
    Lces = Res / (2.0 * np.pi * fs * Qms)
    Cmes = Qms / (2.0 * np.pi * fs * Res)
    Lceb = Lces / alpha
    Cmep = 1.0 / ((2.0 * np.pi * fb) ** 2 * Lceb)
    return np.array([Re, Le, Res, Lces, Cmes, Lceb, Cmep, Rel])


def ecart(c, f, Z, n=1.0, bouche=False):
    """La grandeur minimisee : somme sur les points de |Z_calc/Z_mes - 1|^2."""
    return float(np.sum(np.abs(circuit8(f, c, bouche=bouche, n=n) / Z - 1.0) ** 2))


def _residus_log(x, f, Z, n_libre):
    n = x[8] if n_libre else 1.0
    r = circuit8(f, np.exp(x[:8]), n=n) / Z - 1.0
    return np.concatenate([r.real, r.imag])


def ajuster(f, Z, c0, n_libre=False):
    """Moindres carres par Levenberg-Marquardt sur les LOGARITHMES des composants
    (ils restent positifs, et un pas vaut une variation relative).

    Retourne un dict : c (8 valeurs SI), n, ecart, u_rel (incertitude-type relative
    tiree de la courbure du minimum et du residu : elle ne dit que ce que le BRUIT
    laisse d'indetermine, pas l'erreur de modele), nfev.
    """
    x0 = np.log(np.asarray(c0, dtype=float))
    if n_libre:
        x0 = np.concatenate([x0, [1.0]])
    sol = optimize.least_squares(_residus_log, x0, args=(f, Z, n_libre), method='lm',
                                 xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=6000)
    p = x0.size
    ddl = 2 * f.size - p
    s2 = 2.0 * sol.cost / ddl
    try:
        cov = s2 * np.linalg.inv(sol.jac.T @ sol.jac)
        u = np.sqrt(np.diag(cov))
    except np.linalg.LinAlgError:
        u = np.full(p, np.nan)
    return OrderedDict(c=np.exp(sol.x[:8]), n=float(sol.x[8]) if n_libre else 1.0,
                       u_n=float(u[8]) if n_libre else 0.0,
                       ecart=float(2.0 * sol.cost), u_rel=u[:8], nfev=int(sol.nfev),
                       succes=bool(sol.success))


def ajuster_simplexe(f, Z, c0, tolx=1e-4, tolf=1e-4, max_eval=20000):
    """Le chemin de Thomas, imite : simplexe de Nelder-Mead sur les huit valeurs en
    ohm, mH et uF. Le simplexe de depart de scipy (5 % sur chaque coordonnee) et son
    test d'arret (TolX ET TolFun) sont ceux de fminsearch ; ce n'est pourtant PAS
    MATLAB, et seul l'essai de Thomas dit ce que fait MATLAB."""
    u0 = np.asarray(c0, dtype=float) * FACTEURS
    sol = optimize.minimize(lambda u: ecart(u / FACTEURS, f, Z), u0, method='Nelder-Mead',
                            options=dict(xatol=tolx, fatol=tolf, maxfev=max_eval,
                                         maxiter=max_eval))
    return OrderedDict(c=sol.x / FACTEURS, ecart=float(sol.fun), nfev=int(sol.nfev),
                       succes=bool(sol.success))


def autocorrelation(r):
    """Autocorrelation au rang 1 : ~0 si les residus sont du bruit, proche de 1 s'ils
    dessinent une forme reguliere (le circuit ne decrit alors pas la courbe)."""
    r = np.asarray(r, dtype=float) - np.mean(r)
    d = float(np.sum(r * r))
    return float(np.sum(r[1:] * r[:-1]) / d) if d > 0 else 0.0


def diagnostics_residus(f, Z, Zc):
    """Ecart relatif point par point entre la courbe calculee Zc et la courbe Z."""
    rel = Zc / Z - 1.0
    r_mod = np.abs(Zc) / np.abs(Z) - 1.0
    r_phi = np.degrees(np.angle(Zc / Z))
    i = int(np.argmax(np.abs(rel)))
    return OrderedDict([
        ('ecart_somme', float(np.sum(np.abs(rel) ** 2))),
        ('relatif_moyen_pct', float(100 * np.mean(np.abs(rel)))),
        ('relatif_max_pct', float(100 * np.abs(rel[i]))),
        ('f_du_max_Hz', float(f[i])),
        ('module_rms_pct', float(100 * np.sqrt(np.mean(r_mod ** 2)))),
        ('phase_rms_deg', float(np.sqrt(np.mean(r_phi ** 2)))),
        ('autocorrelation_module', autocorrelation(r_mod)),
        ('autocorrelation_phase', autocorrelation(r_phi)),
    ])


def autres_departs(f, Z, c0, c_ref, n=20, dispersion=0.30, graine=1, tolerance=0.005):
    """n departs tires a +/- dispersion autour de c0 : combien retombent sur c_ref ?"""
    rng = np.random.default_rng(graine)
    bons, pire = 0, 0.0
    for _ in range(n):
        dep = np.asarray(c0) * (1.0 + dispersion * rng.uniform(-1.0, 1.0, 8))
        try:
            c = ajuster(f, Z, dep)['c']
        except Exception:
            continue
        e = float(np.max(np.abs(c / c_ref - 1.0)))
        if e < tolerance:
            bons += 1
            pire = max(pire, e)
    return OrderedDict(n=n, dispersion=dispersion, retombent=bons, ecart_max_entre_eux=pire)


def identifier(f, Z, bande_reduite=(10.0, 300.0)):
    """Toute l'identification : depart, deux moteurs, diagnostics, variantes de la
    bobine (pour savoir si l'inductance pure Le suffit sur une vraie courbe)."""
    c0 = depart_depuis_courbe(f, Z)
    lm = ajuster(f, Z, c0)
    nm = ajuster_simplexe(f, Z, c0)
    c = lm['c']
    res = OrderedDict()
    res['depart'] = c0
    res['c'] = c
    res['u_rel'] = lm['u_rel']
    res['ecart'] = lm['ecart']
    res['nfev_lm'] = lm['nfev']
    res['simplexe'] = OrderedDict(c=nm['c'], ecart=nm['ecart'], nfev=nm['nfev'],
                                  succes=nm['succes'],
                                  ecart_max_avec_lm=float(np.max(np.abs(nm['c'] / c - 1.0))))
    res['equivalents'] = parametres_equivalents(c)
    res['residus'] = diagnostics_residus(f, Z, circuit8(f, c))
    res['autres_departs'] = autres_departs(f, Z, c0, c)

    # --- la bobine est-elle une inductance pure ? trois lectures de la meme courbe
    var = OrderedDict()
    var['8 composants, toute la bande'] = OrderedDict(
        c=c, n=1.0, residus=res['residus'])
    m = (f >= bande_reduite[0]) & (f <= bande_reduite[1])
    if m.sum() >= 40 and m.sum() < f.size:
        a = ajuster(f[m], Z[m], c)
        var['8 composants, %g à %g Hz' % bande_reduite] = OrderedDict(
            c=a['c'], n=1.0,
            residus=diagnostics_residus(f[m], Z[m], circuit8(f[m], a['c'])))
    a = ajuster(f, Z, c, n_libre=True)
    var['bobine à pertes (exposant n libre)'] = OrderedDict(
        c=a['c'], n=a['n'], u_n=a['u_n'],
        residus=diagnostics_residus(f, Z, circuit8(f, a['c'], n=a['n'])))
    res['variantes_bobine'] = var
    motion = slice(2, 8)
    res['derive_max_composants_mecaniques'] = float(max(
        np.max(np.abs(v['c'][motion] / c[motion] - 1.0)) for v in var.values()))
    return res


def trois_frequences(fL, fH, fC):
    """f_b par la methode des trois frequences (events ouverts puis bouches)."""
    return float(np.sqrt(fL ** 2 + fH ** 2 - fC ** 2))


def valider_events_bouches(f_o, Z_o, f_b, Z_b, c):
    """La courbe events bouches predite par les huit valeurs, sans rien reajuster."""
    Zc = circuit8(f_b, c, bouche=True)
    out = OrderedDict(residus=diagnostics_residus(f_b, Z_b, Zc))
    rep_b = reperes_courbe(f_b, Z_b)
    rep_o = reperes_courbe(f_o, Z_o)
    fin = np.exp(np.linspace(np.log(f_b[0]), np.log(f_b[-1]), 6000))
    Zfin = np.abs(circuit8(fin, c, bouche=True))
    m = fin < 400.0
    out['pic_predit_Hz'] = float(fin[m][np.argmax(Zfin[m])])
    out['pic_predit_ohm'] = float(Zfin[m].max())
    if rep_b['pics']:
        pic = max(rep_b['pics'], key=lambda p: p['module_ohm'])
        out['pic_mesure_Hz'] = pic['f_Hz']
        out['pic_mesure_ohm'] = pic['module_ohm']
        if len(rep_o['pics']) == 2:
            fL, fH = rep_o['pics'][0]['f_Hz'], rep_o['pics'][1]['f_Hz']
            out['fb_trois_frequences_Hz'] = trois_frequences(fL, fH, pic['f_Hz'])
            # f_b^2 = f_L^2 + f_H^2 - f_C^2 : difference de deux grands nombres voisins.
            # Une erreur relative e sur la position du pic haut devient e.(f_H/f_b)^2.
            out['amplification_erreur_de_pic'] = float(
                (fH / out['fb_trois_frequences_Hz']) ** 2)
            out['fb_creux_du_module_Hz'] = rep_o['creux']['f_Hz']
    out['fb_des_composants_Hz'] = parametres_equivalents(c)['fb_Hz']
    return out


# ----------------------------------------------------------------------------------
# 4. Le filtre sur la charge
# ----------------------------------------------------------------------------------

def grille(f1=10.0, f2=1000.0, n_par_octave=96):
    n = int(round(np.log2(f2 / f1) * n_par_octave))
    return f1 * 2.0 ** (np.arange(n + 1) / float(n_par_octave))


def sur_grille(f, Z, fg):
    """Courbe mesuree ramenee sur la grille fg (bornee a la bande mesuree)."""
    fg = fg[(fg >= f[0]) & (fg <= f[-1])]
    return fg, valeur_a(f, Z, fg)


def parallele(a, b):
    return a * b / (a + b)


def e12_proche(x):
    """Valeur normalisee E12 la plus proche (au sens du rapport)."""
    d = np.floor(np.log10(x))
    cand = np.concatenate([E12 * 10.0 ** (d - 1), E12 * 10.0 ** d, E12 * 10.0 ** (d + 1)])
    return float(cand[np.argmin(np.abs(np.log(cand / x)))])


def butterworth(R, fc=100.0):
    """L et C du second ordre de Butterworth sur une charge resistive R."""
    w = 2.0 * np.pi * fc
    return np.sqrt(2.0) * R / w, 1.0 / (np.sqrt(2.0) * R * w)


def _forme(dB, dB_cible, m, niveau='cible'):
    """Ecart quadratique moyen (dB) entre une reponse et sa cible sur le masque m.

    niveau='cible' : la cible porte son niveau, rien n'est retire (definition
                     proposee le 16/12/2026, RETENUE par Thomas le 19/12/2026 :
                     decision D5, terme par voie -- DECISIONS-PHASE-0.md) ;
    niveau='libre' : la moyenne de l'ecart est retiree (on ne juge que la forme).
                     C'etait la definition de la presentation du 03/12/2026 ; elle
                     est MAL POSEE pour un passe-haut : elle couronne 1 mH / 10 uF,
                     une pente pure 10 dB sous la cible. Gardee pour recalculer les
                     nombres du 03/12, pas pour choisir un filtre.
    """
    d = dB[m] - dB_cible[m]
    if niveau == 'libre':
        d = d - d.mean()
    return float(np.sqrt(np.mean(d ** 2)))


def bilan_passe_bas(f, L, C, Z, r=DCR_DEFAUT, fc=100.0, Z_hp=None, Re=None,
                    niveau='cible', bande=BANDE_FORME):
    """Ce que fait le passe-bas (L serie de resistance r, C parallele) sur la charge Z.

    Z    : ce que le filtre voit (le haut-parleur, ou le haut-parleur corrige).
    Z_hp : le haut-parleur seul, si Z contient un reseau de correction ; le
           rendement ne compte alors que la puissance qui va AU HAUT-PARLEUR.
    Re   : resistance du haut-parleur en continu (defaut : le minimum de |Z|).

    ecart_cible_dB : ecart quadratique moyen, sur 40-250 Hz, entre 20 log|H| et la
                     CIBLE = Butterworth d'ordre 2 a fc, abaissee de la perte en
                     continu Re/(Re + r) -- la resistance de la bobine fait perdre ce
                     niveau quels que soient L et C, ce n'est pas un defaut de forme ;
    max_dB         : maximum de 20 log|H| sur toute la grille (0 dB = la tension de
                     l'amplificateur) ;
    min_Zin_ohm    : minimum de l'impedance vue par l'amplificateur ;
    rendement      : puissance active recue par le haut-parleur / puissance active
                     fournie, sommees sur 40-250 Hz.
    """
    Zc = Z * np.ones_like(f, dtype=complex)
    Zh = Zc if Z_hp is None else Z_hp * np.ones_like(f, dtype=complex)
    if Re is None:
        Re = float(np.min(np.abs(Zh)))
    H = F.H_pb(f, L, C, Zc, r)
    Zin = F.impedance_entree_pb(f, L, C, Zc, r)
    dB = 20.0 * np.log10(np.abs(H))
    perte = 20.0 * np.log10(Re / (Re + r))
    cible = 20.0 * np.log10(np.abs(F.cible(f, 'butterworth', fc)[0])) + perte
    m = (f >= bande[0]) & (f <= bande[1])
    i, j = int(np.argmax(dB)), int(np.argmin(np.abs(Zin)))
    P_fournie = np.real(1.0 / Zin)                       # pour 1 V a l'amplificateur
    P_hp = np.abs(H) ** 2 * np.real(1.0 / Zh)
    return OrderedDict([
        ('L_mH', L * 1e3), ('C_uF', C * 1e6), ('r_ohm', r),
        ('ecart_cible_dB', _forme(dB, cible, m, niveau)),
        ('perte_en_continu_dB', float(perte)),
        ('max_dB', float(dB[i])), ('f_du_max_Hz', float(f[i])),
        ('gain_100Hz_dB', float(20 * np.log10(abs(valeur_a(f, H, 100.0))))),
        ('min_Zin_ohm', float(np.abs(Zin[j]))), ('f_du_min_Zin_Hz', float(f[j])),
        ('rendement', float(P_hp[m].sum() / P_fournie[m].sum())),
    ])


def bilan_passe_haut(f, C, L, Z, r=DCR_DEFAUT, fc=100.0, niveau='cible',
                     bande=BANDE_FORME):
    """Le meme bilan pour le passe-haut (C serie, L de resistance r en parallele).
    Sa cible est le Butterworth d'ordre 2 a fc, sans perte : un condensateur en
    serie ne coute aucun niveau en haut de bande."""
    Zc = Z * np.ones_like(f, dtype=complex)
    H = F.H_ph(f, C, L, Zc, r)
    Zin = F.impedance_entree_ph(f, C, L, Zc, r)
    dB = 20.0 * np.log10(np.abs(H))
    cible = 20.0 * np.log10(np.abs(F.cible(f, 'butterworth', fc)[1]))
    m = (f >= bande[0]) & (f <= bande[1])
    i, j = int(np.argmax(dB)), int(np.argmin(np.abs(Zin)))
    P_fournie = np.real(1.0 / Zin)
    P_hp = np.abs(H) ** 2 * np.real(1.0 / Zc)
    return OrderedDict([
        ('C_uF', C * 1e6), ('L_mH', L * 1e3), ('r_ohm', r),
        ('ecart_cible_dB', _forme(dB, cible, m, niveau)),
        ('max_dB', float(dB[i])), ('f_du_max_Hz', float(f[i])),
        ('gain_100Hz_dB', float(20 * np.log10(abs(valeur_a(f, H, 100.0))))),
        ('min_Zin_ohm', float(np.abs(Zin[j]))), ('f_du_min_Zin_Hz', float(f[j])),
        ('rendement', float(P_hp[m].sum() / P_fournie[m].sum())),
    ])


def balayage_e12(f, Z, r=DCR_DEFAUT, fc=100.0, voie='grave', zin_min=ZIN_MIN,
                 marge_dB=0.3, Re=None, niveau='cible'):
    """Les 576 couples (L, C) des series E12 (1 a 82 mH, 10 a 820 uF) : celui dont la
    reponse est la plus proche de la cible parmi ceux qui laissent |Z_in| >= zin_min
    a l'amplificateur, et le meilleur tout court (pour voir ce que coute la
    contrainte)."""
    lignes = []
    for L in L_E12:
        for C in C_E12:
            b = (bilan_passe_bas(f, L, C, Z, r, fc, Re=Re, niveau=niveau)
                 if voie == 'grave' else bilan_passe_haut(f, C, L, Z, r, fc, niveau=niveau))
            lignes.append(b)
    adm = [b for b in lignes if b['min_Zin_ohm'] >= zin_min]
    libre = min(lignes, key=lambda b: b['ecart_cible_dB'])
    out = OrderedDict(n_couples=len(lignes), n_admissibles=len(adm), zin_min_ohm=zin_min,
                      meilleur_sans_contrainte=libre)
    if adm:
        best = min(adm, key=lambda b: b['ecart_cible_dB'])
        out['meilleur_admissible'] = best
        out['n_proches_du_meilleur'] = int(sum(
            b['ecart_cible_dB'] <= best['ecart_cible_dB'] + marge_dB for b in adm))
        out['marge_dB'] = marge_dB
    return out


# ----------------------------------------------------------------------------------
# 5. Reseau de correction tire des composants
# ----------------------------------------------------------------------------------

def reseau_conjugue(c):
    """Le reseau qui, mis EN PARALLELE du haut-parleur, rend l'ensemble egal a Re a
    toute frequence. Il vient de la condition Za.Zb = Re^2 appliquee branche par
    branche : serie <-> parallele, L <-> C (C = L/Re^2, L = C.Re^2), R -> Re^2/R.

        Re en serie avec [ Cz  //  ( R1 + C1 + L1 + (R2 // C2 // L2) ) ]

    C'est un resultat EXACT sur le circuit a huit composants -- et un reseau de sept
    pieces dont certaines sont enormes : il sert de reference, pas de plan de cablage.
    """
    Re, Le, Res, Lces, Cmes, Lceb, Cmep, Rel = [float(x) for x in c]
    k = Re ** 2
    return OrderedDict([('R0', Re), ('Cz', Le / k), ('R1', k / Res), ('C1', Lces / k),
                        ('L1', Cmes * k), ('R2', k / Rel), ('C2', Lceb / k),
                        ('L2', Cmep * k)])


def Z_reseau_conjugue(f, rz):
    jw = 2j * np.pi * np.asarray(f, dtype=float)
    Z2 = 1.0 / (1.0 / rz['R2'] + jw * rz['C2'] + 1.0 / (jw * rz['L2']))
    Zs = rz['R1'] + 1.0 / (jw * rz['C1']) + jw * rz['L1'] + Z2
    return rz['R0'] + parallele(1.0 / (jw * rz['Cz']), Zs)


def Z_piege(f, R, L, C):
    """Piege serie R-L-C (a monter en parallele du haut-parleur)."""
    jw = 2j * np.pi * np.asarray(f, dtype=float)
    return R + jw * L + 1.0 / (jw * C)


def piege_depuis_pic(f, Z, Re):
    """Le piege "a la main", lu sur le pic HAUT de la courbe (celui du raccord).

    Le pic est assimile a un R-L-C parallele : hauteur Rp = Zmax - Re, frequence f0,
    largeur f2 - f1 relevee la ou |Z| = racine(Re.Zmax), d'ou Q = f0.racine(Zmax/Re)
    /(f2 - f1), Lp = Rp/(2.pi.f0.Q), Cp = Q/(2.pi.f0.Rp). Le piege qui l'aplanit :
    R = Re + Re^2/Rp, L' = Re^2.Cp, C' = Lp/Re^2.
    A appeler sur une courbe LISSE (le circuit ajuste), pas sur des points bruites.
    """
    mod = np.abs(Z)
    rep = reperes_courbe(f, Z)
    if not rep['pics']:
        raise ValueError('piege_depuis_pic : aucun pic')
    f0 = rep['pics'][-1]['f_Hz']
    i0 = int(np.argmin(np.abs(f - f0)))
    Zmax = float(mod[i0])
    niveau = np.sqrt(Re * Zmax)
    i1 = i0
    while i1 > 0 and mod[i1] > niveau:
        i1 -= 1
    i2 = i0
    while i2 < f.size - 1 and mod[i2] > niveau:
        i2 += 1
    f1 = float(np.interp(niveau, [mod[i1], mod[i1 + 1]], [f[i1], f[i1 + 1]]))
    f2 = float(np.interp(niveau, [mod[i2], mod[i2 - 1]], [f[i2], f[i2 - 1]]))
    Rp = Zmax - Re
    Q = f0 * np.sqrt(Zmax / Re) / (f2 - f1)
    Lp = Rp / (2.0 * np.pi * f0 * Q)
    Cp = Q / (2.0 * np.pi * f0 * Rp)
    R, L, C = Re + Re ** 2 / Rp, Re ** 2 * Cp, Lp / Re ** 2
    return OrderedDict([
        ('f0_Hz', float(f0)), ('Zmax_ohm', Zmax), ('Rp_ohm', float(Rp)), ('f1_Hz', f1),
        ('f2_Hz', f2), ('Q', float(Q)), ('Lp_mH', Lp * 1e3), ('Cp_uF', Cp * 1e6),
        ('R_ohm', float(R)), ('L_mH', L * 1e3), ('C_uF', C * 1e6),
        ('R_E12_ohm', e12_proche(R)), ('L_E12_mH', e12_proche(L) * 1e3),
        ('C_E12_uF', e12_proche(C) * 1e6),
    ])


def etude_correction(fg, Zg, c, r=DCR_DEFAUT, fc=100.0):
    """Corriger la charge au lieu d'adapter le filtre : reseau exact (reference),
    puis piege unique sur le pic haut, et le passe-bas de Butterworth calcule pour Re."""
    Re = float(c[0])
    out = OrderedDict()
    rz = reseau_conjugue(c)
    out['reseau_exact'] = OrderedDict([
        ('R0_ohm', rz['R0']), ('Cz_uF', rz['Cz'] * 1e6), ('R1_ohm', rz['R1']),
        ('C1_uF', rz['C1'] * 1e6), ('L1_mH', rz['L1'] * 1e3), ('R2_ohm', rz['R2']),
        ('C2_uF', rz['C2'] * 1e6), ('L2_mH', rz['L2'] * 1e3)])
    Zexact = parallele(Zg, Z_reseau_conjugue(fg, rz))
    out['reseau_exact']['ecart_max_a_Re_sur_la_courbe_pct'] = float(
        100 * np.max(np.abs(Zexact / Re - 1.0)))
    Lb, Cb = butterworth(Re, fc)
    out['butterworth_pour_Re'] = OrderedDict(
        L_mH=Lb * 1e3, C_uF=Cb * 1e6, L_E12_mH=e12_proche(Lb) * 1e3,
        C_E12_uF=e12_proche(Cb) * 1e6)
    Lb12, Cb12 = e12_proche(Lb), e12_proche(Cb)
    out['sans_correction'] = bilan_passe_bas(fg, Lb12, Cb12, Zg, r, fc, Re=Re)

    pg = piege_depuis_pic(fg, circuit8(fg, c), Re)
    out['piege'] = pg
    Rt, Lt, Ct = pg['R_E12_ohm'], pg['L_E12_mH'] * 1e-3, pg['C_E12_uF'] * 1e-6
    Zt = Z_piege(fg, Rt, Lt, Ct)
    Zcor = parallele(Zg, Zt)
    b = bilan_passe_bas(fg, Lb12, Cb12, Zcor, r, fc, Z_hp=Zg, Re=Re)
    H = F.H_pb(fg, Lb12, Cb12, Zcor, r)
    P_R = np.abs(H) ** 2 * Rt / np.abs(Zt) ** 2          # W dans la resistance, pour 1 V
    k = int(np.argmax(P_R))
    b['puissance_resistance_piege_mW_par_V2'] = float(1e3 * P_R[k])
    b['f_de_cette_puissance_Hz'] = float(fg[k])
    out['avec_piege'] = b
    return out


# ----------------------------------------------------------------------------------
# 6. Le raccord (conclusion) : voie medium et somme des deux voies
# ----------------------------------------------------------------------------------

def croisements(f, H1, H2, bande=BANDE_FORME):
    """Frequences de [40 ; 250] Hz ou |H1| = |H2| (definition D1 de f_c, ici sur les
    tensions aux bornes des haut-parleurs : G_sub = G_med = 1)."""
    d = 20 * np.log10(np.abs(H1)) - 20 * np.log10(np.abs(H2))
    m = (f >= bande[0]) & (f <= bande[1])
    fm, dm = f[m], d[m]
    out = []
    for i in np.where(np.sign(dm[1:]) != np.sign(dm[:-1]))[0]:
        t = dm[i] / (dm[i] - dm[i + 1])
        out.append(float(np.exp(np.log(fm[i]) + t * (np.log(fm[i + 1]) - np.log(fm[i])))))
    return out


def bilan_raccord(f, H_pb, H_ph, fc=100.0, bande=BANDE_FORME):
    """Somme des deux voies, medium inverse (D2), comparee a la somme cible."""
    S = H_pb - H_ph
    Sc = F.cible_somme(f, 'butterworth', fc, pol=-1)
    dB, dBc = 20 * np.log10(np.abs(S)), 20 * np.log10(np.abs(Sc))
    m = (f >= bande[0]) & (f <= bande[1])
    fx = croisements(f, H_pb, H_ph, bande)
    out = OrderedDict(croisements_Hz=fx)
    out['ecart_forme_somme_dB'] = _forme(dB, dBc, m, niveau='libre')
    out['somme_min_dB'] = float(dB[m].min())
    out['somme_max_dB'] = float(dB[m].max())
    S_non_inverse = 20 * np.log10(np.abs(H_pb + H_ph))
    out['somme_sans_inversion_min_dB'] = float(S_non_inverse[m].min())
    if fx:
        a, b = valeur_a(f, H_pb, fx[0]), valeur_a(f, H_ph, fx[0])
        out['niveau_des_voies_au_croisement_dB'] = float(20 * np.log10(abs(a)))
        out['dephasage_entre_voies_au_croisement_deg'] = float(
            np.degrees(np.angle(a / (-b))))       # medium inverse : 0 = en phase
        out['somme_au_croisement_dB'] = float(20 * np.log10(abs(a - b)))
    return out


# ----------------------------------------------------------------------------------
# 7. Enchainement complet
# ----------------------------------------------------------------------------------

def controler(ch_ouverts, ch_bouches=None, ch_mediums=None, r=DCR_DEFAUT, fc=100.0,
              bande=BANDE_AJUSTEMENT):
    """Tous les calculs du plan sur les fichiers donnes -> (resultats, courbes).

    resultats : dictionnaire serialisable (JSON) ; courbes : tableaux pour les figures.
    """
    R, K = OrderedDict(), {}
    R['parametres'] = OrderedDict(dcr_ohm=r, fc_Hz=fc, bande_ajustement_Hz=list(bande),
                                  bande_forme_Hz=list(BANDE_FORME), zin_min_ohm=ZIN_MIN)
    f, Z, meta = lire_courbe(ch_ouverts, bande)
    R['fichiers'] = OrderedDict(ouverts=_resume_meta(ch_ouverts, meta))
    R['charge'] = reperes_charge(f, Z)
    ident = identifier(f, Z)
    R['identification'] = ident
    c = ident['c']
    K.update(f=f, Z=Z, c=c)

    if ch_bouches:
        f2, Z2, meta2 = lire_courbe(ch_bouches, bande)
        R['fichiers']['bouches'] = _resume_meta(ch_bouches, meta2)
        R['events_bouches'] = valider_events_bouches(f, Z, f2, Z2, c)
        K.update(f_b=f2, Z_b=Z2)

    # --- le passe-bas, sur la courbe MESUREE puis sur le circuit ajuste
    fg, Zg = sur_grille(f, Z, grille(bande[0], bande[1]))
    Zmod = circuit8(fg, c)
    pb = OrderedDict()
    Re = float(c[0])
    pb['reference_8_ohm'] = bilan_passe_bas(fg, L_CATALOGUE, C_CATALOGUE, 8.0, r, fc, Re=8.0)
    pb['catalogue_sur_la_courbe'] = bilan_passe_bas(fg, L_CATALOGUE, C_CATALOGUE, Zg, r, fc,
                                                    Re=Re)
    pb['catalogue_sur_le_circuit'] = bilan_passe_bas(fg, L_CATALOGUE, C_CATALOGUE, Zmod, r,
                                                     fc, Re=Re)
    pb['bosse_dB'] = pb['catalogue_sur_la_courbe']['max_dB'] - pb['reference_8_ohm']['max_dB']
    pb['bobine_seule'] = bilan_passe_bas(fg, L_CATALOGUE, 1e-15, Zg, r, fc, Re=Re)
    pb['balayage_e12_sur_la_courbe'] = balayage_e12(fg, Zg, r, fc, 'grave', Re=Re)
    pb['balayage_e12_sur_le_circuit'] = balayage_e12(fg, Zmod, r, fc, 'grave', Re=Re)
    R['passe_bas'] = pb
    R['correction'] = etude_correction(fg, Zg, c, r, fc)
    K.update(fg=fg, Zg=Zg)

    if ch_mediums:
        f3, Z3, meta3 = lire_courbe(ch_mediums, bande)
        R['fichiers']['mediums'] = _resume_meta(ch_mediums, meta3)
        fm, Zm = sur_grille(f3, Z3, fg)
        if fm.size != fg.size:
            fg2, Zg2 = sur_grille(f, Z, fm)
        else:
            fg2, Zg2 = fg, Zg
        med = OrderedDict(charge=reperes_charge(f3, Z3))
        med['reference_8_ohm'] = bilan_passe_haut(fm, C_CATALOGUE, L_CATALOGUE, 8.0, r, fc)
        med['catalogue_sur_la_courbe'] = bilan_passe_haut(fm, C_CATALOGUE, L_CATALOGUE,
                                                          Zm, r, fc)
        med['balayage_e12'] = balayage_e12(fm, Zm, r, fc, 'medium')
        R['passe_haut'] = med

        def un_raccord(H1, bilan_pb, bilan_ph):
            H2 = F.H_ph(fm, bilan_ph['C_uF'] * 1e-6, bilan_ph['L_mH'] * 1e-3, Zm, r)
            v = bilan_raccord(fm, H1, H2, fc)
            v['passe_bas'], v['passe_haut'] = bilan_pb, bilan_ph
            return v, H2

        rac, traces = OrderedDict(), []
        un = np.ones_like(fm, dtype=complex)
        rac['catalogue_sur_8_ohm'] = bilan_raccord(
            fm, F.H_pb(fm, L_CATALOGUE, C_CATALOGUE, 8.0 * un, r),
            F.H_ph(fm, C_CATALOGUE, L_CATALOGUE, 8.0 * un, r), fc)
        rac['catalogue_sur_8_ohm']['passe_bas'] = pb['reference_8_ohm']
        rac['catalogue_sur_8_ohm']['passe_haut'] = med['reference_8_ohm']
        H1 = F.H_pb(fg2, L_CATALOGUE, C_CATALOGUE, Zg2, r)
        rac['catalogue'], H2 = un_raccord(H1, pb['catalogue_sur_la_courbe'],
                                          med['catalogue_sur_la_courbe'])
        traces.append(('Filtres de catalogue, sur les deux courbes lues', H1, H2))

        a = pb['balayage_e12_sur_la_courbe'].get('meilleur_admissible')
        b = med['balayage_e12'].get('meilleur_admissible')
        if a and b:
            H1 = F.H_pb(fg2, a['L_mH'] * 1e-3, a['C_uF'] * 1e-6, Zg2, r)
            rac['meilleurs_e12_voie_par_voie'], H2 = un_raccord(H1, a, b)
            traces.append(('Meilleur couple E12 de chaque voie, sans correction', H1, H2))
        if b:
            co = R['correction']
            pg, bw = co['piege'], co['butterworth_pour_Re']
            Zcor = parallele(Zg2, Z_piege(fg2, pg['R_E12_ohm'], pg['L_E12_mH'] * 1e-3,
                                          pg['C_E12_uF'] * 1e-6))
            H1 = F.H_pb(fg2, bw['L_E12_mH'] * 1e-3, bw['C_E12_uF'] * 1e-6, Zcor, r)
            rac['grave_corrige_par_le_piege'], H2 = un_raccord(H1, co['avec_piege'], b)
            traces.append(('Voie grave corrigée par le piège ; médium : meilleur couple E12',
                           H1, H2))
        R['raccord'] = rac
        K.update(fm=fm, Zm=Zm, f_m=f3, Z_m=Z3, traces_raccord=traces)
    return R, K


def _resume_meta(chemin, meta):
    return OrderedDict(fichier=os.path.basename(chemin), n_points=meta['n_points_bande'],
                       bande_Hz=meta['bande_Hz'], fabriquee=meta['fabriquee'],
                       alerte=meta.get('alerte'),
                       entete=meta.get('entete_brute', [])[:3])


# ----------------------------------------------------------------------------------
# 8. Fiche de resultats (markdown)
# ----------------------------------------------------------------------------------

def fr(x, nd=2):
    """Nombre a la francaise (virgule decimale)."""
    if x is None:
        return '—'
    return (('%.' + str(nd) + 'f') % x).replace('.', ',').replace('-', '\u2212')


def _ligne_bilan(nom, b):
    return '| %s | %s | %s | %s (à %s Hz) | %s (à %s Hz) | %s %% |' % (
        nom, '%s mH / %s µF' % (fr(b['L_mH'], 1), fr(b['C_uF'], 0)),
        fr(b['ecart_cible_dB']), ('+' if b['max_dB'] >= 0 else '') + fr(b['max_dB'], 1),
        fr(b['f_du_max_Hz'], 0), fr(b['min_Zin_ohm']), fr(b['f_du_min_Zin_Hz'], 0),
        fr(100 * b['rendement'], 0))


_ENTETE_BILAN = ('| | valeurs | écart à la cible (dB) | maximum de la réponse (dB) | '
                 'impédance minimale vue par l\'ampli (\u03a9) | rendement |\n|---|---|---|---|---|---|')


def fiche(R, titre='Fiche de résultats'):
    """Texte markdown : tous les nombres du plan, dans l'ordre de l'exposé."""
    L = []
    p = R['parametres']
    fab = [v['fabriquee'] for v in R['fichiers'].values()]
    L.append('# %s' % titre)
    L.append('')
    if all(fab):
        L.append('> **COURBES FABRIQUÉES PAR CALCUL — CE NE SONT PAS DES MESURES.** '
                 'Aucun nombre de cette fiche ne décrit l\'enceinte.')
    elif any(fab):
        L.append('> **ATTENTION : une partie des courbes est FABRIQUÉE par calcul.**')
    else:
        L.append('> Courbes lues telles quelles dans les exports ci-dessous '
                 '(leur en-tête ne les dit pas fabriquées).')
    L.append('> Fiche produite par `analyse/controle.py`, le script de **contrôle de '
             'Claude** (Python). Ce n\'est pas le calcul du TIPE : celui-ci se fait sur '
             'MATLAB, par Thomas.')
    L.append('')
    L.append('| Courbe | Fichier | Points | Bande |')
    L.append('|---|---|---|---|')
    for nom, v in R['fichiers'].items():
        L.append('| %s | `%s` | %d | %s à %s Hz |%s' % (
            nom, v['fichier'], v['n_points'], fr(v['bande_Hz'][0], 0),
            fr(v['bande_Hz'][1], 0), ' **alerte : %s**' % v['alerte'] if v['alerte'] else ''))
    L.append('')
    L.append('Réglages : bobine du filtre de résistance %s \u03a9 ; raccord visé %s Hz ; '
             'forme jugée sur %s à %s Hz ; l\'amplificateur demande au moins %s \u03a9.'
             % (fr(p['dcr_ohm'], 1), fr(p['fc_Hz'], 0), fr(p['bande_forme_Hz'][0], 0),
                fr(p['bande_forme_Hz'][1], 0), fr(p['zin_min_ohm'], 0)))

    # --- 1. la charge
    ch = R['charge']
    L += ['', '## 1. La charge : ce que le filtre voit', '']
    L.append('| Repère | Fréquence | Module |')
    L.append('|---|---|---|')
    noms_pics = ['pic bas', 'pic haut'] if len(ch['pics']) == 2 else ['pic']
    for nom, pic in zip(noms_pics, ch['pics']):
        L.append('| %s | %s Hz | %s \u03a9 |' % (nom, fr(pic['f_Hz'], 1), fr(pic['module_ohm'], 1)))
    if ch['creux']:
        L.append('| creux | %s Hz | %s \u03a9 |' % (fr(ch['creux']['f_Hz'], 1),
                                               fr(ch['creux']['module_ohm'], 2)))
    L.append('| à 100 Hz | — | %s \u03a9 à %s° |' % (fr(ch['Z_100Hz_module_ohm'], 1),
                                                fr(ch['Z_100Hz_phase_deg'], 1)))
    L.append('')
    L.append('Rapport max|Z| / min|Z| : **%s** sur toute la bande, **%s** sur 40 – 250 Hz '
             '(de %s à %s \u03a9).' % (fr(ch['max_sur_min_bande_complete'], 1),
                                  fr(ch['max_sur_min_40_250Hz'], 1),
                                  fr(ch['min_ohm_40_250Hz'], 1), fr(ch['max_ohm_40_250Hz'], 1)))

    # --- 2. identification
    idn = R['identification']
    L += ['', '## 2. Le circuit équivalent : huit composants', '']
    L.append('| Composant | Rôle | Départ lu sur la courbe | Valeur ajustée | '
             'Incertitude due au bruit |')
    L.append('|---|---|---|---|---|')
    for i, nom in enumerate(NOMS):
        L.append('| %s | %s | %s %s | **%s %s** | ± %s %% |' % (
            nom, ROLES[i], _val(idn['depart'][i] * FACTEURS[i]), UNITES[i],
            _val(idn['c'][i] * FACTEURS[i]), UNITES[i], fr(100 * idn['u_rel'][i], 2)))
    e = idn['equivalents']
    L.append('')
    L.append('Les mêmes sous l\'autre forme : f_s = %s Hz, Q_ms = %s, Q_es = %s, '
             'Q_ts = %s, \u03b1 = %s, f_b = %s Hz, Q_l = %s.'
             % (fr(e['fs_Hz']), fr(e['Qms']), fr(e['Qes']), fr(e['Qts']), fr(e['alpha']),
                fr(e['fb_Hz']), fr(e['Ql'], 1)))
    rs, sx, ad = idn['residus'], idn['simplexe'], idn['autres_departs']
    L.append('')
    L.append('- **Écart final** \u03a3|Z_calc/Z_mes \u2212 1|² = **%s** ; écart relatif moyen %s %%, '
             'maximal %s %% (à %s Hz).' % (fr(rs['ecart_somme'], 4),
                                          fr(rs['relatif_moyen_pct']),
                                          fr(rs['relatif_max_pct']), fr(rs['f_du_max_Hz'], 0)))
    L.append('- **Forme des résidus** (autocorrélation au rang 1 ; proche de 0 = du bruit, '
             'proche de 1 = une forme) : module %s, phase %s.'
             % (fr(rs['autocorrelation_module']), fr(rs['autocorrelation_phase'])))
    L.append('- **Simplexe réglé comme `fminsearch`**, même départ : %d évaluations, écart '
             '%s, valeurs à %s %% au plus de celles ci-dessus%s.'
             % (sx['nfev'], fr(sx['ecart'], 4), fr(100 * sx['ecart_max_avec_lm'], 2),
                '' if sx['succes'] else ' (**arrêté avant convergence**)'))
    L.append('- **Autres départs** : %d tirés à ± %s %% ; **%d** retombent sur les mêmes '
             'huit valeurs.' % (ad['n'], fr(100 * ad['dispersion'], 0), ad['retombent']))
    L.append('')
    L.append('**La bobine est-elle une inductance pure ?** Trois lectures de la même '
             'courbe ; si elles s\'accordent, le circuit à huit composants suffit.')
    L.append('')
    L.append('| Lecture | Exposant n | Écart moyen | Forme (module) | R_e | R_es | L_ces | '
             'C_mes | L_ceb | C_mep | R_el |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|')
    for nom, v in idn['variantes_bobine'].items():
        cc = v['c'] * FACTEURS
        L.append('| %s | %s | %s %% | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            nom, fr(v['n'], 3), fr(v['residus']['relatif_moyen_pct']),
            fr(v['residus']['autocorrelation_module']), _val(cc[0]), _val(cc[2]),
            _val(cc[3]), _val(cc[4]), _val(cc[5]), _val(cc[6]), _val(cc[7])))
    L.append('')
    d = idn['derive_max_composants_mecaniques']
    L.append('Écart maximal entre ces lectures sur les six composants mécaniques : '
             '**%s**.' % ('plus de 100 % — les lectures ne s\'accordent pas : la bobine '
                          'n\'est pas une inductance pure, c\'est la troisième lecture '
                          'qu\'il faut croire' if d > 1.0 else fr(100 * d, 1) + ' %'))

    # --- 3. events bouches
    if 'events_bouches' in R:
        vb = R['events_bouches']
        L += ['', '## 3. Validation : évents bouchés (rien n\'est réajusté)', '']
        L.append('- Courbe prédite contre courbe lue : écart relatif moyen **%s %%**, '
                 'maximal %s %% (à %s Hz) ; forme des résidus : module %s, phase %s.'
                 % (fr(vb['residus']['relatif_moyen_pct']),
                    fr(vb['residus']['relatif_max_pct']),
                    fr(vb['residus']['f_du_max_Hz'], 0),
                    fr(vb['residus']['autocorrelation_module']),
                    fr(vb['residus']['autocorrelation_phase'])))
        if 'pic_mesure_Hz' in vb:
            L.append('- Pic unique : lu à %s Hz (%s \u03a9), prédit à %s Hz (%s \u03a9).'
                     % (fr(vb['pic_mesure_Hz']), fr(vb['pic_mesure_ohm'], 1),
                        fr(vb['pic_predit_Hz']), fr(vb['pic_predit_ohm'], 1)))
        if 'fb_trois_frequences_Hz' in vb:
            L.append('- **Accord f_b** : %s Hz par les trois fréquences ; %s Hz d\'après '
                     'les composants ; %s Hz au creux du module. (La lecture par les trois '
                     'fréquences multiplie par %s l\'erreur de position du pic haut.)'
                     % (fr(vb['fb_trois_frequences_Hz']), fr(vb['fb_des_composants_Hz']),
                        fr(vb['fb_creux_du_module_Hz']),
                        fr(vb['amplification_erreur_de_pic'], 0)))

    # --- 4. passe-bas
    pb = R['passe_bas']
    L += ['', '## 4. Le passe-bas sur cette charge', '', _ENTETE_BILAN]
    L.append(_ligne_bilan('catalogue, sur 8 \u03a9 (référence)', pb['reference_8_ohm']))
    L.append(_ligne_bilan('**catalogue, sur la courbe**', pb['catalogue_sur_la_courbe']))
    L.append(_ligne_bilan('catalogue, sur le circuit ajusté', pb['catalogue_sur_le_circuit']))
    b = pb['balayage_e12_sur_la_courbe']
    if 'meilleur_admissible' in b:
        L.append(_ligne_bilan('**meilleur couple E12 admissible**', b['meilleur_admissible']))
    L.append(_ligne_bilan('meilleur couple E12 sans la contrainte', b['meilleur_sans_contrainte']))
    L.append(_ligne_bilan('bobine de 18 mH seule', pb['bobine_seule']))
    L.append('')
    L.append('**Bosse du filtre de catalogue** (son maximum sur la courbe, rapporté à son '
             'maximum sur 8 \u03a9) : **%s dB**. Porte du projet : elle doit dépasser 5 dB.'
             % fr(pb['bosse_dB'], 1))
    L.append('')
    L.append('Balayage des %d couples E12 : %d laissent au moins %s \u03a9 à l\'amplificateur%s. '
             'Le même balayage fait sur le circuit ajusté désigne %s.'
             % (b['n_couples'], b['n_admissibles'], fr(b['zin_min_ohm'], 0),
                ', dont %d à moins de %s dB du meilleur' % (
                    b['n_proches_du_meilleur'], fr(b['marge_dB'], 1))
                if 'n_proches_du_meilleur' in b else '',
                _couple(pb['balayage_e12_sur_le_circuit'].get('meilleur_admissible'))))
    L.append('')
    L.append('*Écart à la cible* : écart quadratique moyen, sur 40 – 250 Hz, entre la réponse '
             'et la cible de Butterworth abaissée de la perte en continu dans la bobine '
             '(ici %s dB). Définition du terme par voie de la décision D5 '
             '(`DECISIONS-PHASE-0.md`).'
             % fr(pb['catalogue_sur_la_courbe']['perte_en_continu_dB'], 1))

    # --- 5. correction
    co = R['correction']
    pg, rx = co['piege'], co['reseau_exact']
    L += ['', '## 5. Corriger la charge : réseau tiré des composants', '']
    L.append('**Réseau exact** (référence théorique, en parallèle du haut-parleur) : '
             'R0 = %s \u03a9 en série avec [ Cz = %s µF en parallèle de ( R1 = %s \u03a9 + C1 = %s µF '
             '+ L1 = %s mH + ( R2 = %s \u03a9 // C2 = %s µF // L2 = %s mH ) ) ]. Monté sur la '
             'courbe, l\'ensemble reste à %s %% près égal à R_e.'
             % (fr(rx['R0_ohm']), fr(rx['Cz_uF'], 1), fr(rx['R1_ohm']), fr(rx['C1_uF'], 0),
                fr(rx['L1_mH']), fr(rx['R2_ohm'], 1), fr(rx['C2_uF'], 0), fr(rx['L2_mH'], 1),
                fr(rx['ecart_max_a_Re_sur_la_courbe_pct'], 1)))
    L.append('')
    L.append('**Piège unique sur le pic haut**, calculé à la main sur le circuit ajusté : '
             'pic à %s Hz, %s \u03a9 ; largeur de %s à %s Hz ; Q = %s ; R_p = %s \u03a9, '
             'L_p = %s mH, C_p = %s µF. D\'où le piège R = %s \u03a9, L = %s mH, C = %s µF — '
             'en valeurs normalisées **%s \u03a9, %s mH, %s µF**.'
             % (fr(pg['f0_Hz'], 1), fr(pg['Zmax_ohm'], 1), fr(pg['f1_Hz'], 1),
                fr(pg['f2_Hz'], 1), fr(pg['Q']), fr(pg['Rp_ohm'], 1), fr(pg['Lp_mH'], 1),
                fr(pg['Cp_uF'], 0), fr(pg['R_ohm'], 1), fr(pg['L_mH'], 1),
                fr(pg['C_uF'], 0), fr(pg['R_E12_ohm'], 1), fr(pg['L_E12_mH'], 1),
                fr(pg['C_E12_uF'], 0)))
    bw = co['butterworth_pour_Re']
    L.append('')
    L.append('Passe-bas de Butterworth calculé pour R_e : %s mH et %s µF, soit %s mH et '
             '%s µF en valeurs normalisées.'
             % (fr(bw['L_mH'], 1), fr(bw['C_uF'], 0), fr(bw['L_E12_mH'], 1),
                fr(bw['C_E12_uF'], 0)))
    L += ['', _ENTETE_BILAN]
    L.append(_ligne_bilan('ce filtre, sans correction', co['sans_correction']))
    L.append(_ligne_bilan('**ce filtre, avec le piège**', co['avec_piege']))
    L.append('')
    L.append('Résistance du piège : %s mW par volt² à l\'amplificateur, au pire à %s Hz. '
             'Le rendement ne compte que la puissance reçue par le haut-parleur.'
             % (fr(co['avec_piege']['puissance_resistance_piege_mW_par_V2'], 0),
                fr(co['avec_piege']['f_de_cette_puissance_Hz'], 0)))

    # --- 6. raccord
    if 'passe_haut' in R:
        ph, rc = R['passe_haut'], R['raccord']
        chm = ph['charge']
        L += ['', '## 6. Conclusion : la voie médium et le raccord', '']
        pics = ', '.join('%s Hz (%s \u03a9)' % (fr(q['f_Hz'], 1), fr(q['module_ohm'], 1))
                         for q in chm['pics']) or 'aucun'
        L.append('Bloc médiums : pic %s ; %s \u03a9 à %s° à 100 Hz ; rapport max/min %s sur '
                 '40 – 250 Hz.' % (pics, fr(chm['Z_100Hz_module_ohm'], 1),
                                   fr(chm['Z_100Hz_phase_deg'], 1),
                                   fr(chm['max_sur_min_40_250Hz'], 1)))
        L += ['', _ENTETE_BILAN.replace('valeurs', 'valeurs (L / C)')]
        L.append(_ligne_bilan('passe-haut de catalogue, sur 8 \u03a9', ph['reference_8_ohm']))
        L.append(_ligne_bilan('**passe-haut de catalogue, sur la courbe**',
                              ph['catalogue_sur_la_courbe']))
        bm = ph['balayage_e12']
        if 'meilleur_admissible' in bm:
            L.append(_ligne_bilan('**meilleur couple E12 admissible**',
                                  bm['meilleur_admissible']))
        L.append(_ligne_bilan('meilleur couple E12 sans la contrainte',
                              bm['meilleur_sans_contrainte']))
        L.append('')
        L.append('Balayage : %d couples sur %d laissent au moins %s \u03a9 à l\'amplificateur.'
                 % (bm['n_admissibles'], bm['n_couples'], fr(bm['zin_min_ohm'], 0)))
        L.append('')
        L.append('| Raccord (médium inversé) | Passe-bas | Passe-haut | Croisement f_c | '
                 'Niveau des voies à f_c | Déphasage entre voies à f_c | Somme à f_c | '
                 'Écart de forme de la somme | Creux de la somme sans l\'inversion |')
        L.append('|---|---|---|---|---|---|---|---|---|')
        for nom, cle_ in (('catalogue, sur 8 \u03a9 (référence)', 'catalogue_sur_8_ohm'),
                          ('**catalogue, sur les deux courbes**', 'catalogue'),
                          ('meilleur couple E12 de chaque voie, sans correction',
                           'meilleurs_e12_voie_par_voie'),
                          ('voie grave corrigée par le piège',
                           'grave_corrige_par_le_piege')):
            if cle_ not in rc:
                continue
            v = rc[cle_]
            fx = ' ; '.join(fr(x, 1) + ' Hz' for x in v['croisements_Hz']) or 'aucun'
            L.append('| %s | %s | %s | %s | %s dB | %s° | %s dB | **%s dB** | %s dB |' % (
                nom, _couple(v['passe_bas']), _couple(v['passe_haut']), fx,
                fr(v.get('niveau_des_voies_au_croisement_dB'), 1),
                fr(v.get('dephasage_entre_voies_au_croisement_deg'), 0),
                fr(v.get('somme_au_croisement_dB'), 1), fr(v['ecart_forme_somme_dB']),
                fr(v['somme_sans_inversion_min_dB'], 1)))
        L.append('')
        L.append('Ces sommes portent sur les **tensions aux bornes des haut-parleurs** : '
                 'elles supposent les deux voies de même sensibilité et ne disent rien du '
                 'rayonnement. Ce n\'est pas une réponse acoustique. Écart de forme de la '
                 'somme : écart quadratique moyen à la somme cible sur 40 – 250 Hz, moyenne '
                 'retirée (le niveau d\'ensemble est libre, pas le niveau relatif des voies).')
    L.append('')
    return '\n'.join(L)


def _val(x):
    """Trois ou quatre chiffres utiles, a la francaise."""
    ax = abs(x)
    nd = 3 if ax < 10 else (2 if ax < 100 else (1 if ax < 1000 else 0))
    return fr(x, nd)


def _couple(b):
    if not b:
        return 'aucun couple admissible'
    return '%s mH / %s µF' % (fr(b['L_mH'], 1), fr(b['C_uF'], 0))


def serialisable(x):
    if isinstance(x, dict):
        return OrderedDict((str(k), serialisable(v)) for k, v in x.items())
    if isinstance(x, (list, tuple)):
        return [serialisable(v) for v in x]
    if isinstance(x, np.ndarray):
        return [serialisable(v) for v in x.tolist()]
    if isinstance(x, (np.floating, np.integer)):
        return x.item()
    if isinstance(x, np.bool_):
        return bool(x)
    return x


# ----------------------------------------------------------------------------------
# 9. Figures de controle
# ----------------------------------------------------------------------------------

ENCRE, ENCRE2, TRAME = '#191919', '#666666', '#e4e4e4'
BLEU, ORANGE, AQUA, GRIS_POINT = '#257de0', '#f47230', '#00b894', '#8c8c8c'


def _axes(ax, ylabel, xlabel=None, xlim=(10, 1000)):
    ax.set_xscale('log')
    ax.set_xlim(*xlim)
    ax.set_xticks([10, 20, 50, 100, 200, 500, 1000])
    ax.set_xticklabels(['10', '20', '50', '100', '200', '500', '1 000'])
    ax.minorticks_off()
    ax.grid(True, color=TRAME, linewidth=0.8)
    ax.set_axisbelow(True)
    for cote in ('top', 'right'):
        ax.spines[cote].set_visible(False)
    for cote in ('left', 'bottom'):
        ax.spines[cote].set_color(TRAME)
    ax.tick_params(colors=ENCRE2, length=0)
    ax.set_ylabel(ylabel, color=ENCRE2)
    if xlabel:
        ax.set_xlabel(xlabel, color=ENCRE2)


def figures(R, K, dossier, mention=''):
    """Quatre figures PNG de controle. mention : bandeau (ex. 'courbes fabriquees')."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans',
                         'text.color': ENCRE, 'axes.titlesize': 11,
                         'axes.titleweight': 'bold', 'axes.titlelocation': 'left',
                         'legend.frameon': False, 'savefig.dpi': 150,
                         'figure.facecolor': 'white', 'axes.facecolor': 'white'})
    faites = []
    f, Z, c = K['f'], K['Z'], K['c']
    fin = grille(f[0], f[-1], 192)
    xlim = (f[0], f[-1])

    def finir(fig, nom):
        if mention:
            fig.text(0.995, 0.005, mention, ha='right', va='bottom', fontsize=8,
                     color=ENCRE2)
        chemin = os.path.join(dossier, nom)
        fig.savefig(chemin)
        plt.close(fig)
        faites.append(chemin)

    def trois_etages(fx, Zx, Zfin, Zc, titre, nom, etiquette_calc):
        fig, axs = plt.subplots(3, 1, figsize=(8, 8.2), sharex=True,
                                gridspec_kw=dict(height_ratios=[3, 2, 2]),
                                constrained_layout=True)
        axs[0].plot(fx, np.abs(Zx), '.', color=GRIS_POINT, ms=4, label='points de la courbe lue')
        axs[0].plot(fin, np.abs(Zfin), color=BLEU, lw=2, label=etiquette_calc)
        axs[0].set_yscale('log')
        axs[0].set_yticks([5, 10, 20, 50, 100])
        axs[0].set_yticklabels(['5', '10', '20', '50', '100'])
        _axes(axs[0], 'module (\u03a9)', xlim=xlim)
        axs[0].legend(loc='upper right')
        axs[0].set_title(titre)
        axs[1].plot(fx, np.degrees(np.angle(Zx)), '.', color=GRIS_POINT, ms=4)
        axs[1].plot(fin, np.degrees(np.angle(Zfin)), color=BLEU, lw=2)
        _axes(axs[1], 'phase (°)', xlim=xlim)
        axs[2].axhline(0, color=ENCRE2, lw=0.8)
        axs[2].plot(fx, 100 * (np.abs(Zc) / np.abs(Zx) - 1.0), '.', color=BLEU, ms=4)
        _axes(axs[2], 'écart sur le module (%)', 'fréquence (Hz)', xlim=xlim)
        finir(fig, nom)

    rs = R['identification']['residus']
    trois_etages(f, Z, circuit8(fin, c), circuit8(f, c),
                 'Évents ouverts : circuit à huit composants ajusté '
                 '(écart moyen %s %%)' % fr(rs['relatif_moyen_pct']),
                 'fig-1-identification.png', 'circuit ajusté')
    if 'f_b' in K:
        vb = R['events_bouches']['residus']
        trois_etages(K['f_b'], K['Z_b'], circuit8(fin, c, bouche=True),
                     circuit8(K['f_b'], c, bouche=True),
                     'Évents bouchés : courbe prédite sans rien réajuster '
                     '(écart moyen %s %%)' % fr(vb['relatif_moyen_pct']),
                     'fig-2-events-bouches.png', 'prédiction du circuit')

    # --- figure 3 : le passe-bas sur la charge
    fg, Zg = K['fg'], K['Zg']
    r, fc = R['parametres']['dcr_ohm'], R['parametres']['fc_Hz']
    fig, axs = plt.subplots(2, 1, figsize=(8, 7.2), sharex=True, constrained_layout=True)
    cible = (20 * np.log10(np.abs(F.cible(fg, 'butterworth', fc)[0]))
             + R['passe_bas']['catalogue_sur_la_courbe']['perte_en_continu_dB'])
    axs[0].plot(fg, cible, color=ENCRE2, lw=1.4, ls='--',
                label='cible (Butterworth à %g Hz, moins la perte dans la bobine)' % fc)
    series = [('filtre de catalogue 18 mH / 150 µF', L_CATALOGUE, C_CATALOGUE, Zg, BLEU)]
    best = R['passe_bas']['balayage_e12_sur_la_courbe'].get('meilleur_admissible')
    if best:
        series.append(('meilleur couple E12 admissible (%s)' % _couple(best),
                       best['L_mH'] * 1e-3, best['C_uF'] * 1e-6, Zg, ORANGE))
    co = R['correction']
    pg, bw = co['piege'], co['butterworth_pour_Re']
    Zcor = parallele(Zg, Z_piege(fg, pg['R_E12_ohm'], pg['L_E12_mH'] * 1e-3,
                                 pg['C_E12_uF'] * 1e-6))
    series.append(('charge corrigée par le piège + %s mH / %s µF'
                   % (fr(bw['L_E12_mH'], 0), fr(bw['C_E12_uF'], 0)),
                   bw['L_E12_mH'] * 1e-3, bw['C_E12_uF'] * 1e-6, Zcor, AQUA))
    for nom, Lx, Cx, Zx, coul in series:
        axs[0].plot(fg, 20 * np.log10(np.abs(F.H_pb(fg, Lx, Cx, Zx, r))), color=coul, lw=2,
                    label=nom)
        axs[1].plot(fg, np.abs(F.impedance_entree_pb(fg, Lx, Cx, Zx, r)), color=coul, lw=2)
    axs[0].set_ylim(-30, 15)
    _axes(axs[0], 'tension aux bornes du haut-parleur (dB)', xlim=xlim)
    axs[0].legend(loc='lower left', fontsize=9)
    axs[0].set_title('Le passe-bas sur la charge lue (bobine de %s \u03a9)' % fr(r, 1))
    axs[1].axhline(ZIN_MIN, color=ENCRE2, lw=1.0, ls=':')
    axs[1].text(xlim[1], ZIN_MIN, ' minimum de l\'amplificateur : %g \u03a9 ' % ZIN_MIN,
                ha='right', va='bottom', fontsize=9, color=ENCRE2)
    axs[1].set_yscale('log')
    axs[1].set_yticks([2, 5, 10, 20, 50, 100])
    axs[1].set_yticklabels(['2', '5', '10', '20', '50', '100'])
    _axes(axs[1], 'impédance vue par l\'amplificateur (\u03a9)', 'fréquence (Hz)', xlim=xlim)
    finir(fig, 'fig-3-passe-bas.png')

    # --- figure 4 : le raccord
    if 'fm' in K:
        fm = K['fm']
        jeux = K['traces_raccord']
        fig, axs = plt.subplots(len(jeux), 1, figsize=(8, 3.5 * len(jeux)), sharex=True,
                                sharey=True, constrained_layout=True, squeeze=False)
        axs = axs[:, 0]
        Sc = 20 * np.log10(np.abs(F.cible_somme(fm, 'butterworth', fc, pol=-1)))
        for ax, (titre, H1, H2) in zip(axs, jeux):
            ax.plot(fm, Sc, color=ENCRE2, lw=1.4, ls='--', label='somme cible')
            ax.plot(fm, 20 * np.log10(np.abs(H1)), color=BLEU, lw=2, label='voie grave')
            ax.plot(fm, 20 * np.log10(np.abs(H2)), color=ORANGE, lw=2, label='voie médium')
            ax.plot(fm, 20 * np.log10(np.abs(H1 - H2)), color=AQUA, lw=2,
                    label='somme (médium inversé)')
            ax.set_ylim(-30, 18)
            ax.set_title(titre)
            _axes(ax, 'tension (dB)', xlim=xlim)
        axs[0].legend(loc='lower center', ncol=2, fontsize=9)
        axs[-1].set_xlabel('fréquence (Hz)', color=ENCRE2)
        finir(fig, 'fig-4-raccord.png')
    return faites


# ----------------------------------------------------------------------------------
# 10. Ligne de commande
# ----------------------------------------------------------------------------------

def main(argv=None):
    p = argparse.ArgumentParser(
        description="Controle (par Claude) des calculs du plan du 09/12/2026 : "
                    "identification du caisson, passe-bas, raccord.")
    p.add_argument('--ouverts', required=True, help='export texte REW, caisson events ouverts')
    p.add_argument('--bouches', help='export texte REW, caisson events bouches')
    p.add_argument('--mediums', help='export texte REW, bloc mediums tel que cable')
    p.add_argument('--sortie', required=True, help='dossier des sorties')
    p.add_argument('--dcr', type=float, default=DCR_DEFAUT,
                   help='resistance des bobines du filtre, ohm (defaut %g)' % DCR_DEFAUT)
    p.add_argument('--fc', type=float, default=100.0, help='frequence de raccord visee, Hz')
    p.add_argument('--bande', type=float, nargs=2, default=list(BANDE_AJUSTEMENT),
                   metavar=('F1', 'F2'), help="bande d'ajustement, Hz")
    p.add_argument('--titre', default='Fiche de résultats')
    p.add_argument('--sans-figures', action='store_true')
    a = p.parse_args(argv)

    os.makedirs(a.sortie, exist_ok=True)
    R, K = controler(a.ouverts, a.bouches, a.mediums, r=a.dcr, fc=a.fc, bande=tuple(a.bande))
    texte = fiche(R, a.titre)
    with open(os.path.join(a.sortie, 'fiche-resultats.md'), 'w', encoding='utf-8',
              newline='\n') as fh:
        fh.write(texte)
    with open(os.path.join(a.sortie, 'resultats.json'), 'w', encoding='utf-8',
              newline='\n') as fh:
        json.dump(serialisable(R), fh, ensure_ascii=False, indent=1)
        fh.write('\n')
    if not a.sans_figures:
        fab = [v['fabriquee'] for v in R['fichiers'].values()]
        mention = ('courbes fabriquées par calcul — pas une mesure' if all(fab) else
                   ('une partie des courbes est fabriquée' if any(fab) else ''))
        figures(R, K, a.sortie, mention)
    print('fiche ecrite : %s' % os.path.join(a.sortie, 'fiche-resultats.md'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
