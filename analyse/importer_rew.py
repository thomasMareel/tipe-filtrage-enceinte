#!/usr/bin/env python3
"""importer_rew.py -- range un export texte REW dans mesures/ au format 2.

Usage (depuis la racine du depot) :

    python analyse/importer_rew.py CHEMIN_EXPORT.txt \\
        --dipole "sub 18 pouces en caisse" --date 2026-12-20 \\
        --u-module-pct 2 --u-phase-deg 2 \\
        --origine "A7 du 20/12/2026 : biais moyen 1,2 %, |dphi| max 1,5 deg"

Ce que fait le script : il lit l'export (separateur et decimale detectes, refus
explicite de tout ce qui est ambigu), verifie que la premiere colonne est une
frequence croissante et que la phase est presente, puis ecrit
analyse/mesures/AAAA-MM-JJ_<dipole>.csv avec l'empreinte SHA-256 de l'export.
L'export lui-meme se range a part, dans analyse/mesures/rew/, sans retouche.

Ce qu'il ne fait pas : inventer les incertitudes. Elles viennent de la porte
d'etalonnage (livret, A2 a A7) et se donnent avec leur origine.

La serie importee est ensuite prise par `python analyse/tout_refaire.py` des
lors que son dipole contient "sub" ou "grave" (io_mesures.choisir_serie_principale).
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io_mesures as IO                            # noqa: E402


def principal(arguments=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('export', help='export texte REW (File > Export > Export measurement as text)')
    p.add_argument('--dipole', required=True,
                   help='ce qui a ete mesure, ex. "sub 18 pouces en caisse", "bloc mediums cable"')
    p.add_argument('--date', required=True, help='date de la MANIP, AAAA-MM-JJ')
    p.add_argument('--u-module-pct', type=float, required=True,
                   help='incertitude-type relative sur |Z|, en %% (issue de l etalonnage)')
    p.add_argument('--u-phase-deg', type=float, required=True,
                   help='incertitude-type sur la phase, en degres (issue de l etalonnage)')
    p.add_argument('--origine', required=True, help='d ou viennent ces deux incertitudes')
    p.add_argument('--r-sense', type=float, default=100.0, help='R_sense du jig, en ohm')
    p.add_argument('--re-dc', type=float, default=None, help='R_e lue en continu avant la mesure, en ohm')
    p.add_argument('--niveau', default=None, help='niveau du balayage, ex. "V_A = 0,62 V"')
    p.add_argument('--f-min', type=float, default=None)
    p.add_argument('--f-max', type=float, default=None)
    p.add_argument('--sortie', default=None, help='chemin du CSV (defaut : mesures/DATE_dipole.csv)')
    a = p.parse_args(arguments)

    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', a.date):
        p.error('--date attend AAAA-MM-JJ')
    if a.sortie is None:
        nom = re.sub(r'[^a-z0-9]+', '_', a.dipole.lower()).strip('_')
        a.sortie = os.path.join(IO.DOSSIER_MESURES, '%s_%s.csv' % (a.date, nom))
    if os.path.exists(a.sortie):
        p.error('%s existe deja : une mesure ne se reecrit pas (choisir --sortie)' % a.sortie)
    autres = {}
    if a.re_dc is not None:
        autres['Re_DC_avant_ohm'] = '%g' % a.re_dc
    if a.niveau:
        autres['niveau'] = a.niveau
    chemin, meta = IO.importer_rew(
        a.export, a.sortie, dipole=a.dipole, date=a.date,
        u_module_relative_pct=a.u_module_pct, u_phase_deg=a.u_phase_deg,
        origine_incertitudes=a.origine, R_sense_ohm=a.r_sense,
        f_min=a.f_min, f_max=a.f_max, **autres)
    d, meta = IO.lire_mesure(chemin)
    erreurs, avertissements = IO.valider_mesure(d, meta)
    print('ecrit : %s' % chemin)
    print('  %d points de %.4g a %.4g Hz ; separateur detecte : %s'
          % (len(d), d['f_Hz'].min(), d['f_Hz'].max(), meta.get('separateur_detecte')))
    diag = IO.diagnostiquer_caisse(d['f_Hz'], d['module_Z_ohm'])
    print('  pics de |Z| : %s Hz ; creux : %s Hz'
          % (', '.join('%.1f' % x for x in diag['f_pics']) or 'aucun',
             ', '.join('%.1f' % x for x in diag['f_creux']) or 'aucun'))
    for e in erreurs:
        print('  ERREUR : %s' % e)
    for w in avertissements:
        print('  note   : %s' % w)
    return 1 if erreurs else 0


if __name__ == '__main__':
    sys.exit(principal())
