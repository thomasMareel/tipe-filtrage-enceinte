"""Tests de controle.py, le script de CONTROLE de Claude pour le plan du 09/12/2026.

Ce qu'ils protegent :

  (k1) le circuit a huit composants : egal au modele deja teste du depot, et aux
       valeurs de controle donnees a Thomas dans matlab/LISEZMOI.md ;
  (k2) le reseau de correction tire des composants : exact a la precision machine ;
  (k3) les nombres de la presentation du 03/12/2026, recalcules par un script
       reecrit de zero (les originaux ont ete perdus avec leur conteneur) ;
  (k4) l'identification : sur les courbes publiques, et sur l'ESSAI A L'AVEUGLE dont
       la reponse scellee est decodee ICI, a l'execution, SANS JAMAIS ETRE AFFICHEE ;
  (k5) le diagnostic "bobine a pertes" : le circuit a huit composants doit etre
       denonce par ses residus quand la bobine n'est pas une inductance pure ;
  (k6) le critere : a niveau libre il couronne un passe-haut absurde -- c'est le
       defaut qui a fait changer la definition le 16/12/2026 ;
  (k7) les courbes fabriquees : relancer le generateur redonne les memes fichiers.

AUCUNE MESURE DE L'ENCEINTE DU PROJET N'EXISTE a ce jour : toutes les courbes lues
ici sont fabriquees par calcul.
"""

import base64
import hashlib
import json
import os
import re
import sys
import tempfile
import unittest

_ICI = os.path.dirname(os.path.abspath(__file__))
for _d in (_ICI, os.path.dirname(_ICI)):
    if _d not in sys.path:
        sys.path.insert(0, _d)

import numpy as np  # noqa: E402

import controle as CT  # noqa: E402
import fabriquer_courbes as FC  # noqa: E402
import filtre as F  # noqa: E402
import modele_hp as MH  # noqa: E402

RACINE = os.path.dirname(os.path.dirname(_ICI))
AVEUGLE = os.path.join(RACINE, 'matlab', 'essai-aveugle')
REPETITION = os.path.join(RACINE, 'analyse', 'repetition')

# le modele public, avec les valeurs ARRONDIES imprimees dans matlab/LISEZMOI.md § 4
C_ARRONDI = np.array([5.4, 1.9e-3, 100.0, 65.2e-3, 243e-6, 21.7e-3, 951e-6, 0.68])


def _reponse_scellee():
    """Les huit valeurs cachees, en SI. Ne JAMAIS les afficher ni les mettre dans un
    message d'echec : les assertions ci-dessous ne citent que des ecarts relatifs."""
    with open(os.path.join(AVEUGLE, 'reponse-scellee.txt'), encoding='utf-8') as fh:
        lignes = fh.read().split('\n')
    i = max(k for k, l in enumerate(lignes) if l.strip() == '' and k < len(lignes) - 2)
    code = ''.join(l.strip() for l in lignes[i + 1:] if l.strip())
    clair = base64.b64decode(code)
    empreinte = hashlib.sha256(clair).hexdigest()
    assert any(empreinte in l for l in lignes), 'empreinte SHA-256 de la reponse scellee'
    v = dict(re.findall(r'(\w+) = ([0-9.]+)', clair.decode('utf-8').split('\n')[1]))
    return np.array([float(v['Re_ohm']), float(v['Le_mH']) * 1e-3, float(v['Res_ohm']),
                     float(v['Lces_mH']) * 1e-3, float(v['Cmes_uF']) * 1e-6,
                     float(v['Lceb_mH']) * 1e-3, float(v['Cmep_uF']) * 1e-6,
                     float(v['Rel_ohm'])])


class TestCircuit(unittest.TestCase):
    """(k1)"""

    def test_egal_au_modele_du_depot(self):
        f = CT.grille(10.0, 1000.0, 24)
        Z1 = CT.circuit8(f, FC.circuit_public())
        Z2 = MH.Z_bassreflex8(f, 5.4, 1.9e-3, 100.0, 40.0, 6.1, 3.0, 35.0, 7.0)
        self.assertLess(np.max(np.abs(Z1 / Z2 - 1.0)), 1e-12)

    def test_valeurs_de_controle_du_lisezmoi(self):
        attendu = {20.0: (13.91, -47.8), 50.0: (7.71, 34.3), 100.0: (22.38, -57.6),
                   200.0: (5.77, -15.3)}
        for f0, (mod, phi) in attendu.items():
            z = CT.circuit8(np.array([f0]), C_ARRONDI)[0]
            self.assertAlmostEqual(abs(z), mod, delta=0.006)
            self.assertAlmostEqual(np.degrees(np.angle(z)), phi, delta=0.06)
        z = CT.circuit8(np.array([100.0]), C_ARRONDI, bouche=True)[0]
        self.assertAlmostEqual(abs(z), 18.59, delta=0.006)
        self.assertAlmostEqual(np.degrees(np.angle(z)), -58.8, delta=0.06)

    def test_parametres_equivalents(self):
        e = CT.parametres_equivalents(FC.circuit_public())
        for cle, v in (('fs_Hz', 40.0), ('Qms', 6.1), ('alpha', 3.0), ('fb_Hz', 35.0),
                       ('Ql', 7.0), ('fC_theorique_Hz', 80.0)):
            self.assertAlmostEqual(e[cle], v, places=9)

    def test_exposant_un_est_l_inductance_pure(self):
        f = CT.grille(10.0, 1000.0, 12)
        c = FC.circuit_public()
        self.assertLess(np.max(np.abs(CT.circuit8(f, c, n=1.0 - 1e-12) / CT.circuit8(f, c)
                                      - 1.0)), 1e-9)
        # a 1 kHz la bobine a pertes garde le module de 2.pi.f.Le
        z = CT.circuit8(np.array([1000.0]), c, n=0.7)[0] - CT.circuit8(
            np.array([1000.0]), c)[0]
        zb = 2j * np.pi * 1000.0 * c[1]
        self.assertAlmostEqual(abs(z + zb), abs(zb), places=9)


class TestReseauDeCorrection(unittest.TestCase):
    """(k2)"""

    def test_reseau_conjugue_exact(self):
        f = CT.grille(5.0, 5000.0, 24)
        for c in (FC.circuit_public(), C_ARRONDI * np.array([1.3, 0.7, 0.5, 1.2, 0.9,
                                                              1.4, 0.8, 2.0])):
            Z = CT.parallele(CT.circuit8(f, c), CT.Z_reseau_conjugue(f, CT.reseau_conjugue(c)))
            self.assertLess(np.max(np.abs(Z / c[0] - 1.0)), 1e-10)

    def test_valeurs_du_reseau_sur_le_modele_public(self):
        rz = CT.reseau_conjugue(FC.circuit_public())
        k = 5.4 ** 2
        self.assertAlmostEqual(rz['R1'], k / 100.0, places=12)
        self.assertAlmostEqual(rz['Cz'], 1.9e-3 / k, places=12)
        self.assertAlmostEqual(rz['R2'] * 1e0, k / FC.circuit_public()[7], places=9)

    def test_piege_a_la_main(self):
        c = FC.circuit_public()
        f = CT.grille(10.0, 1000.0, 96)
        pg = CT.piege_depuis_pic(f, CT.circuit8(f, c), c[0])
        self.assertAlmostEqual(pg['f0_Hz'], 85.87, delta=0.05)
        self.assertAlmostEqual(pg['f1_Hz'], 70.93, delta=0.05)
        self.assertAlmostEqual(pg['f2_Hz'], 103.69, delta=0.05)
        self.assertAlmostEqual(pg['Q'], 9.01, delta=0.03)
        self.assertEqual((pg['R_E12_ohm'], round(pg['L_E12_mH'], 3), round(pg['C_E12_uF'], 3)),
                         (5.6, 8.2, 390.0))

    def test_e12_proche(self):
        for x, v in ((5.9, 5.6), (8.34e-3, 8.2e-3), (412e-6, 390e-6), (209e-6, 220e-6),
                     (12.15e-3, 12e-3), (0.95, 1.0)):
            self.assertAlmostEqual(CT.e12_proche(x) / v, 1.0, places=9)

    def test_butterworth(self):
        L, C = CT.butterworth(8.0, 100.0)
        self.assertAlmostEqual(L * 1e3, 18.0063, places=3)
        self.assertAlmostEqual(C * 1e6, 140.674, places=2)


class TestNombresDu0312(unittest.TestCase):
    """(k3) -- la presentation du 03/12 jugeait la forme A NIVEAU LIBRE."""

    @classmethod
    def setUpClass(cls):
        cls.f = MH.grille_log(10.0, 1000.0, 96)
        cls.Z = CT.circuit8(cls.f, FC.circuit_public())

    def _bilan(self, L, C, Z=None, **kw):
        return CT.bilan_passe_bas(self.f, L, C, self.Z if Z is None else Z, 1.5,
                                  niveau='libre', **kw)

    def _verifie(self, b, ecart, maxi, zin, rendement):
        self.assertAlmostEqual(b['ecart_cible_dB'], ecart, delta=0.006)
        self.assertAlmostEqual(b['max_dB'], maxi, delta=0.06)
        self.assertAlmostEqual(b['min_Zin_ohm'], zin, delta=0.006)
        self.assertAlmostEqual(b['rendement'], rendement, delta=0.006)

    def test_reference_8_ohm(self):
        self._verifie(self._bilan(18e-3, 150e-6, 8.0), 0.33, -1.5, 8.98, 0.79)

    def test_catalogue(self):
        b = self._bilan(18e-3, 150e-6)
        self._verifie(b, 4.34, 10.1, 3.16, 0.66)
        self.assertAlmostEqual(b['f_du_max_Hz'], 89.0, delta=1.0)

    def test_butterworth_pour_Re_sans_correction(self):
        self._verifie(self._bilan(12e-3, 220e-6), 3.98, 9.6, 2.31, 0.52)

    def test_adapte(self):
        self._verifie(self._bilan(18e-3, 10e-6), 3.63, 4.6, 7.81, 0.82)

    def test_balayage(self):
        b = CT.balayage_e12(self.f, self.Z, 1.5, niveau='libre')
        self.assertEqual((b['n_couples'], b['n_admissibles'], b['n_proches_du_meilleur']),
                         (576, 351, 52))
        m = b['meilleur_admissible']
        self.assertEqual((round(m['L_mH'], 3), round(m['C_uF'], 3)), (18.0, 10.0))
        s = b['meilleur_sans_contrainte']
        self.assertEqual((round(s['L_mH'], 3), round(s['C_uF'], 3)), (2.7, 820.0))
        self.assertAlmostEqual(s['ecart_cible_dB'], 1.53, delta=0.006)
        self.assertAlmostEqual(s['min_Zin_ohm'], 1.58, delta=0.006)

    def test_piege(self):
        Zp = CT.parallele(self.Z, CT.Z_piege(self.f, 5.6, 8.2e-3, 390e-6))
        self._verifie(self._bilan(12e-3, 220e-6, Zp, Z_hp=self.Z), 0.64, 0.5, 4.88, 0.26)
        self._verifie(self._bilan(12e-3, 270e-6, Zp, Z_hp=self.Z), 0.24, 0.6, 4.72, 0.25)

    def test_puissance_dans_la_resistance_du_piege(self):
        fg = CT.grille(10.0, 1000.0, 96)
        co = CT.etude_correction(fg, CT.circuit8(fg, FC.circuit_public()),
                                 FC.circuit_public(), 1.5)
        self.assertAlmostEqual(co['avec_piege']['puissance_resistance_piege_mW_par_V2'],
                               86.0, delta=1.0)


class TestIdentification(unittest.TestCase):
    """(k4)"""

    def test_courbe_publique(self):
        f, Z, meta = CT.lire_courbe(os.path.join(REPETITION, 'z-events-ouverts.txt'))
        self.assertTrue(meta['fabriquee'])
        self.assertEqual(f.size, 320)
        idn = CT.identifier(f, Z)
        e = np.abs(idn['c'] / FC.circuit_public() - 1.0)
        self.assertLess(e.max(), 0.02, 'les huit composants a 2 %')
        self.assertLess(np.delete(e, [2, 7]).max(), 0.005, 'les six bien determines a 0,5 %')
        self.assertLess(idn['simplexe']['ecart_max_avec_lm'], 1e-3,
                        'simplexe et Levenberg-Marquardt au meme minimum')
        self.assertLess(idn['simplexe']['nfev'], 1600,
                        'moins que la limite par defaut de fminsearch (200 x 8)')
        self.assertEqual(idn['autres_departs']['retombent'], idn['autres_departs']['n'])
        self.assertLess(abs(idn['residus']['autocorrelation_module']), 0.3)
        self.assertLess(idn['derive_max_composants_mecaniques'], 0.02)

    def test_essai_a_l_aveugle(self):
        cache = _reponse_scellee()
        f, Z, _ = CT.lire_courbe(os.path.join(AVEUGLE, 'z-events-ouverts.txt'))
        idn = CT.identifier(f, Z)
        e = float(np.max(np.abs(idn['c'] / cache - 1.0)))
        self.assertLess(e, 0.01, 'ecart relatif maximal aux valeurs cachees')
        es = float(np.max(np.abs(idn['simplexe']['c'] / cache - 1.0)))
        self.assertLess(es, 0.01, 'meme chose par le simplexe')
        f2, Z2, _ = CT.lire_courbe(os.path.join(AVEUGLE, 'z-events-bouches.txt'))
        vb = CT.valider_events_bouches(f, Z, f2, Z2, idn['c'])
        self.assertLess(vb['residus']['relatif_moyen_pct'], 1.5)
        self.assertLess(abs(vb['residus']['autocorrelation_module']), 0.3)
        fb = CT.parametres_equivalents(cache)['fb_Hz']
        # 1 % de bruit deplace les pics de ~0,3 %, que la methode multiplie par ~6
        self.assertLess(abs(vb['fb_trois_frequences_Hz'] / fb - 1.0), 0.03)
        self.assertGreater(vb['amplification_erreur_de_pic'], 3.0)

    def test_trois_frequences_sur_le_modele_exact(self):
        c = FC.circuit_public()
        f = CT.grille(10.0, 1000.0, 96)
        ro = CT.reperes_courbe(f, CT.circuit8(f, c))
        rb = CT.reperes_courbe(f, CT.circuit8(f, c, bouche=True))
        fb = CT.trois_frequences(ro['pics'][0]['f_Hz'], ro['pics'][1]['f_Hz'],
                                 rb['pics'][-1]['f_Hz'])
        self.assertAlmostEqual(fb / 35.0, 1.0, delta=0.01)       # +0,4 % sur le modele
        self.assertAlmostEqual(ro['creux']['f_Hz'] / 35.0, 0.98, delta=0.01)  # biais -2 %

    def test_une_seule_bosse_est_refusee(self):
        f = CT.grille(10.0, 1000.0, 48)
        with self.assertRaises(ValueError):
            CT.depart_depuis_courbe(f, CT.circuit8(f, FC.circuit_public(), bouche=True))


class TestBobineAPertes(unittest.TestCase):
    """(k5)"""

    def test_le_diagnostic_denonce_le_circuit_a_huit_composants(self):
        f, Z, _ = CT.lire_courbe(os.path.join(AVEUGLE, 'z-events-ouverts-bobine-a-pertes.txt'))
        idn = CT.identifier(f, Z)
        self.assertGreater(idn['residus']['relatif_moyen_pct'], 5.0)
        self.assertGreater(idn['residus']['autocorrelation_module'], 0.9)
        self.assertGreater(idn['derive_max_composants_mecaniques'], 0.10)
        v = idn['variantes_bobine']['bobine à pertes (exposant n libre)']
        self.assertAlmostEqual(v['n'], FC.EXPOSANT_BOBINE_A_PERTES, delta=0.01)
        self.assertLess(v['residus']['relatif_moyen_pct'], 1.5)
        self.assertLess(np.max(np.abs(v['c'] / FC.circuit_public() - 1.0)), 0.02)


class TestCritere(unittest.TestCase):
    """(k6)"""

    @classmethod
    def setUpClass(cls):
        cls.f = CT.grille(10.0, 1000.0, 48)
        cls.Zm = FC.Z_bloc_mediums(cls.f)

    def test_a_niveau_libre_le_passe_haut_retenu_est_absurde(self):
        b = CT.balayage_e12(self.f, self.Zm, 1.5, voie='medium', niveau='libre')
        self.assertLess(b['meilleur_admissible']['max_dB'], -6.0,
                        'un "filtre" qui perd plus de 6 dB partout')

    def test_la_cible_avec_son_niveau_donne_un_vrai_passe_haut(self):
        b = CT.balayage_e12(self.f, self.Zm, 1.5, voie='medium')
        m = b['meilleur_admissible']
        self.assertGreater(m['max_dB'], -1.0)
        f0 = 1.0 / (2 * np.pi * np.sqrt(m['L_mH'] * 1e-3 * m['C_uF'] * 1e-6))
        self.assertTrue(50.0 < f0 < 200.0, 'frequence propre a moins d une octave de 100 Hz')

    def test_sur_8_ohm_le_balayage_rend_des_valeurs_de_butterworth(self):
        for voie in ('grave', 'medium'):
            b = CT.balayage_e12(self.f, 8.0, 1.5, voie=voie, Re=8.0)['meilleur_admissible']
            self.assertTrue(15.0 <= b['L_mH'] <= 22.0 and 120.0 <= b['C_uF'] <= 180.0,
                            (voie, b['L_mH'], b['C_uF']))

    def test_raccord_sur_8_ohm(self):
        un = np.ones_like(self.f, dtype=complex)
        r = CT.bilan_raccord(self.f, F.H_pb(self.f, 18e-3, 150e-6, 8.0 * un, 0.0),
                             F.H_ph(self.f, 150e-6, 18e-3, 8.0 * un, 0.0))
        self.assertAlmostEqual(r['croisements_Hz'][0], 96.86, delta=0.02)
        self.assertLess(r['somme_sans_inversion_min_dB'], -20.0)
        self.assertLess(abs(r['dephasage_entre_voies_au_croisement_deg']), 0.5)


class TestChaineComplete(unittest.TestCase):
    """(k7) et l'enchainement de bout en bout sur les courbes publiques."""

    def test_le_generateur_redonne_les_memes_fichiers(self):
        with tempfile.TemporaryDirectory() as d:
            FC.fabriquer(racine=d, bavard=False)
            for rel, _, _, _ in FC.COURBES:
                with open(os.path.join(d, rel), 'rb') as a, \
                        open(os.path.join(RACINE, rel), 'rb') as b:
                    self.assertEqual(a.read(), b.read(), rel)

    def test_fiche_complete(self):
        R, K = CT.controler(os.path.join(REPETITION, 'z-events-ouverts.txt'),
                            os.path.join(REPETITION, 'z-events-bouches.txt'),
                            os.path.join(AVEUGLE, 'z-bloc-mediums.txt'))
        texte = CT.fiche(R, 'essai')
        self.assertIn('COURBES FABRIQUÉES', texte)
        self.assertNotIn('nan', texte.lower())
        for titre in ('## 1.', '## 2.', '## 3.', '## 4.', '## 5.', '## 6.'):
            self.assertIn(titre, texte)
        for ligne in texte.split('\n'):                 # tableaux bien formes
            if ligne.startswith('|') and not ligne.startswith('|---'):
                self.assertTrue(ligne.rstrip().endswith('|'), ligne)
        json.dumps(CT.serialisable(R))
        self.assertGreater(R['passe_bas']['bosse_dB'], 5.0)
        self.assertEqual(len(R['raccord']['catalogue']['croisements_Hz']), 1)
        # la fiche versionnee est bien celle que le script produit aujourd'hui
        versionnee = os.path.join(REPETITION, 'fiche-resultats.md')
        if os.path.exists(versionnee):
            with open(versionnee, encoding='utf-8') as fh:
                self.assertEqual(fh.read().split('\n')[2:], CT.fiche(R).split('\n')[2:])


if __name__ == '__main__':
    unittest.main(verbosity=2)
