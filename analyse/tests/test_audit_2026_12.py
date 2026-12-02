"""Tests ajoutes par l'audit du 02/12/2026 : la porte d'entree des VRAIES mesures.

Jusqu'a cette date, la chaine ne savait lire que le releve point par point a
l'oscilloscope (format 1), alors que la mesure principale du projet est, depuis
l'arbitrage du 23/09/2026, l'export REW de la carte son. Ces tests couvrent ce qui
mordra des la premiere seance :

  (r1) le decoupage d'un export texte, quels que soient separateur et decimale ;
  (r2) l'import REW -> format 2 -> validation -> ajustement, de bout en bout ;
  (r3) le choix de la serie principale : une mesure reelle passe devant l'exemple
       synthetique ;
  (s1) le montage A du livret (CH2 = V_tot) : soustraction de PHASEURS ;
  (c1) le garde-fou de caisse sous bruit, sur grille fine, et pour un pic haut
       au-dessus de 100 Hz.

Chaque valeur attendue vient d'une reference INDEPENDANTE du code teste (formule
analytique ou tableau ecrit a la main), jamais d'un aller-retour du code sur lui-meme.

AUCUNE MESURE DE L'ENCEINTE DU PROJET N'EXISTE a ce jour : les "exports REW" de ce
fichier sont fabriques par les tests.
"""

import os
import sys
import unittest
import warnings

_ICI = os.path.dirname(os.path.abspath(__file__))
for _d in (_ICI, os.path.dirname(_ICI)):
    if _d not in sys.path:
        sys.path.insert(0, _d)

import numpy as np  # noqa: E402
import contexte  # noqa: E402
import io_mesures as IO  # noqa: E402
import modele_hp as MH  # noqa: E402
import ts_fit as TS  # noqa: E402

BR = dict(Re=5.4, Le=1.9e-3, Res=100.0, fs=40.0, Qms=6.1, alpha=3.0, fb=35.0, Ql=7.0)


def _z_br(f, **kw):
    p = dict(BR, **kw)
    return MH.Z_bassreflex8(f, p['Re'], p['Le'], p['Res'], p['fs'], p['Qms'],
                            p['alpha'], p['fb'], p['Ql'])


def _export_rew(chemin, f, Z, sep=' ', decimale='.', entete=True):
    """Ecrit un faux export texte REW (en-tete en '*', trois colonnes)."""
    def nb(x):
        return ('%.6f' % x).replace('.', decimale)
    with open(chemin, 'w', encoding='utf-8') as fh:
        if entete:
            fh.write('* Impedance measurement data saved by REW\n')
            fh.write('* Dated: 20-Dec-2026 10:15:30\n*\n')
            fh.write('* Freq(Hz) Z(Ohms) Phase(degrees)\n')
        for x, z in zip(f, Z):
            fh.write(sep.join((nb(x), nb(abs(z)), nb(np.degrees(np.angle(z))))) + '\n')
    return chemin


class TestDecoupageExports(unittest.TestCase):
    """(r1) Un export se lit juste, ou il est refuse : jamais lu de travers."""

    F = np.array([10.0, 20.5, 100.25, 1000.0])
    Z = np.array([6.2, 54.321, 22.4, 12.0])
    P = np.array([12.1, -3.5, -57.6, 40.0])

    def _lignes(self, sep, decimale):
        def nb(x):
            return ('%.4f' % x).replace('.', decimale)
        return [sep.join(nb(x) for x in t) + '\n' for t in zip(self.F, self.Z, self.P)]

    def test_r1_toutes_les_combinaisons_separateur_decimale(self):
        """Dix variantes d'un meme tableau ecrit a la main : meme resultat."""
        for sep in (' ', '\t', ';', ',', ', ', '   '):
            for decimale in ('.', ','):
                if sep == ', ' and decimale == ',':
                    continue                      # illisible meme pour un humain
                with self.subTest(sep=repr(sep), decimale=decimale):
                    data, _ = IO._tableau_numerique(self._lignes(sep, decimale), 'essai')
                    self.assertEqual(data.shape, (4, 3))
                    np.testing.assert_allclose(data[:, 0], self.F, rtol=0, atol=1e-9)
                    np.testing.assert_allclose(data[:, 1], self.Z, rtol=0, atol=1e-9)
                    np.testing.assert_allclose(data[:, 2], self.P, rtol=0, atol=1e-9)

    def test_r1_decimale_virgule_et_separateur_espace(self):
        """Le cas qui trompait l'ancien lecteur (defaut n 7 de l'audit du 15/11) :
        "20,5000 54,3210 -3,5000" compte une virgule par nombre, et passait pour un
        fichier a separateur virgule."""
        data, sep = IO._tableau_numerique(self._lignes(' ', ','), 'essai')
        self.assertEqual(sep, ' ')
        np.testing.assert_allclose(data[1], [20.5, 54.321, -3.5], atol=1e-9)

    def test_r1_colonnes_irregulieres_refusees(self):
        with self.assertRaises(IO.ErreurFormatMesure):
            IO._tableau_numerique(['10 6.2 12.1\n', '20 54.3\n'], 'essai')

    def test_r1_champ_non_numerique_refuse(self):
        with self.assertRaises(IO.ErreurFormatMesure):
            IO._tableau_numerique(['10 6.2 abc\n'], 'essai')

    def test_r1_frequences_non_croissantes_refusees(self):
        """Des colonnes mal decoupees se voient a la premiere colonne."""
        with contexte.dossier_jetable() as d:
            chemin = os.path.join(d, 'faux.txt')
            with open(chemin, 'w', encoding='utf-8') as fh:
                fh.write('20 6.2 12.1\n10 54.3 -3.5\n')
            with self.assertRaises(IO.ErreurFormatMesure):
                IO.lire_rew(chemin)


class TestImportRew(unittest.TestCase):
    """(r2), (r3) Un export REW va jusqu'a l'ajustement, et passe devant le synthetique."""

    def setUp(self):
        self.f = MH.grille_log(10.0, 1000.0, 48)
        self.Z = _z_br(self.f)

    def _importer(self, dossier, sep=' ', decimale='.', nom='sub.txt', dipole='sub 18 pouces en caisse'):
        export = _export_rew(os.path.join(dossier, nom), self.f, self.Z, sep, decimale)
        csv = os.path.join(dossier, '2026-12-20_%s.csv' % nom[:-4])
        return IO.importer_rew(export, csv, dipole=dipole, date='2026-12-20',
                               u_module_relative_pct=2.0, u_phase_deg=1.5,
                               origine_incertitudes='essai unitaire')[0]

    def test_r2_aller_retour_exact(self):
        """Ce qui sort du CSV est ce qui etait dans l'export, a la precision ecrite."""
        for sep, decimale in ((' ', '.'), ('\t', ','), (';', ','), (',', '.')):
            with self.subTest(sep=repr(sep), decimale=decimale):
                with contexte.dossier_jetable() as d:
                    csv = self._importer(d, sep, decimale)
                    t, meta = IO.lire_mesure(csv)
                    self.assertEqual(IO.version_de(meta), IO.VERSION_FORMAT_IMPEDANCE)
                    np.testing.assert_allclose(t['f_Hz'], self.f, rtol=1e-6)
                    np.testing.assert_allclose(t['module_Z_ohm'], np.abs(self.Z), rtol=1e-6, atol=2e-6)
                    np.testing.assert_allclose(t['phase_deg'], np.degrees(np.angle(self.Z)), atol=2e-6)
                    np.testing.assert_allclose(t['u_module_alea_ohm'], 0.02 * np.abs(self.Z), rtol=1e-6)
                    erreurs, _ = IO.valider_mesure(t, meta)
                    self.assertEqual(erreurs, [])

    def test_r2_incertitudes_obligatoires(self):
        """Pas d'incertitude fabriquee d'office : sans origine, l'import refuse."""
        with contexte.dossier_jetable() as d:
            export = _export_rew(os.path.join(d, 'sub.txt'), self.f, self.Z)
            with self.assertRaises(IO.ErreurFormatMesure):
                IO.importer_rew(export, os.path.join(d, 's.csv'), dipole='sub', date='2026-12-20',
                                u_module_relative_pct=2.0, u_phase_deg=1.5, origine_incertitudes=' ')

    def test_r2_export_sans_phase_refuse(self):
        with contexte.dossier_jetable() as d:
            chemin = os.path.join(d, 'sans_phase.txt')
            with open(chemin, 'w', encoding='utf-8') as fh:
                for x, z in zip(self.f, self.Z):
                    fh.write('%.4f %.4f\n' % (x, abs(z)))
            with self.assertRaises(IO.ErreurFormatMesure):
                IO.importer_rew(chemin, os.path.join(d, 's.csv'), dipole='sub', date='2026-12-20',
                                u_module_relative_pct=2.0, u_phase_deg=1.5, origine_incertitudes='x')

    def test_r2_la_serie_importee_s_ajuste(self):
        """De l'export a l'identification : les parametres du generateur sont retrouves.

        (Donnees sans bruit issues du meme modele : c'est un test de TUYAUTERIE, pas
        de robustesse -- la robustesse au reel est l'objet de l'audit, section code.)"""
        with contexte.dossier_jetable() as d:
            csv = self._importer(d)
            with warnings.catch_warnings():
                warnings.simplefilter('ignore')
                res = TS.identifier_fichier(csv, modele='auto', bavard=False, rapide=True)
            self.assertEqual(res['modele'], 'bassreflex8')
            theta = dict(zip(res['noms'], res['theta']))
            for nom, attendu in (('Re', 5.4), ('fs', 40.0), ('fb', 35.0), ('alpha', 3.0)):
                self.assertAlmostEqual(theta[nom] / attendu, 1.0, delta=5e-3, msg=nom)

    def test_r3_une_mesure_reelle_passe_devant_le_synthetique(self):
        """Defaut n 6 de l'audit du 15/11 : l'exemple synthetique gagnait toujours."""
        with contexte.dossier_jetable() as d:
            dd, meta = contexte.mesure_synthetique()
            meta = dict(meta, statut_donnees='SYNTHETIQUE -- aucune mesure')
            IO.ecrire_mesure(os.path.join(d, 'exemple_synthetique_sub.csv'), dd, meta)
            chemin, motif = IO.choisir_serie_principale(d) if os.path.dirname(IO.CHEMIN_EXEMPLE) == d \
                else (None, 'dossier jetable : pas d exemple de repli')
            self._importer(d, nom='mediums.txt', dipole='bloc mediums cable')
            with self.assertRaises(IO.ErreurFormatMesure):
                IO.choisir_serie_principale(d)        # ni sub reel, ni exemple du depot
            csv_sub = self._importer(d)
            chemin, motif = IO.choisir_serie_principale(d)
            self.assertEqual(os.path.abspath(chemin), os.path.abspath(csv_sub))
            self.assertIn('REELLE', motif)


class TestMontageA(unittest.TestCase):
    """(s1) CH2 = V_tot (montage A du livret) : Z = R.V_d/(V_tot - V_d), en phaseurs."""

    R = 100.0

    def test_s1_convertir_montage_A_contre_la_loi_des_mailles(self):
        """Charge connue Z : on fabrique V_d, V_tot et dt_tot par la loi des mailles,
        et on doit retrouver Z. Recopier V_tot dans V_Rref donnerait Z/(1+Z/R)."""
        f = np.array([20.0, 85.9, 100.0, 400.0])
        Z = np.array([6.0 + 2.0j, 60.0 + 20.0j, 12.0 - 19.0j, 8.0 + 6.0j])
        i = 1e-3                                           # courant de reference (phase 0)
        Vd, Vt = Z * i, (Z + self.R) * i
        dt_tot = -(np.angle(Vt) - np.angle(Vd)) / (2 * np.pi * f)   # t(V_tot) - t(V_d)
        V_R, dt = IO.convertir_montage_A(f, np.abs(Vd), np.abs(Vt), dt_tot)
        np.testing.assert_allclose(self.R * np.abs(Vd) / V_R, np.abs(Z), rtol=1e-12)
        np.testing.assert_allclose(360.0 * f * dt, np.degrees(np.angle(Z)), atol=1e-9)
        faux = self.R * np.abs(Vd) / np.abs(Vt)            # l'erreur que le correctif evite
        self.assertGreater(np.max(np.abs(faux / np.abs(Z) - 1.0)), 0.3)

    def test_s1_depouiller_scope_ch2_total(self):
        """Signaux temporels synthetiques : meme Z par les deux conventions."""
        f0, Z = 85.9, 60.0 + 20.0j
        t = np.arange(0, 0.25, 1.0 / 20000.0)
        i = 2e-3 * np.exp(2j * np.pi * f0 * t)
        v_d, v_R, v_tot = (Z * i).real, (self.R * i).real, ((Z + self.R) * i).real
        m_c, p_c, _, _ = IO.depouiller_scope(t, v_d, v_R, f0, self.R)
        m_a, p_a, _, _ = IO.depouiller_scope(t, v_d, v_tot, f0, self.R, ch2='total')
        for m, p in ((m_c, p_c), (m_a, p_a)):
            self.assertAlmostEqual(m, abs(Z), delta=1e-6)
            self.assertAlmostEqual(p, np.degrees(np.angle(Z)), delta=1e-6)
        with self.assertRaises(ValueError):
            IO.depouiller_scope(t, v_d, v_tot, f0, self.R, ch2='autre')


class TestGardeFouSousBruit(unittest.TestCase):
    """(c1) Compter les pics : ni faux bass-reflex sous bruit, ni pic haut oublie."""

    def _n_pics(self, f, Z, bruit, graine):
        rng = np.random.default_rng(graine)
        mod = np.abs(Z) * (1.0 + bruit * rng.standard_normal(f.size))
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            return TS.garde_fou_caisse(f, mod, modele=None, bavard=False)['n_pics']

    def test_c1_un_pic_reste_un_pic_sur_grille_fine_bruitee(self):
        """Avant le 02/12/2026 : sub clos, 1/48 d'octave, 1 % de bruit -> classe
        bass-reflex 40 fois sur 40 (comptage lisse sur 3 points sans proeminence)."""
        f = MH.grille_log(10.0, 500.0, 48)
        Z = MH.Z_ts(f, 5.4, 1.9e-3, 100.0, 55.0, 6.1)
        for bruit in (0.003, 0.01, 0.02):
            for graine in range(20):
                with self.subTest(bruit=bruit, graine=graine):
                    self.assertEqual(self._n_pics(f, Z, bruit, graine), 1)

    def test_c1_un_bass_reflex_garde_ses_deux_pics(self):
        for ppo in (12, 48):
            f = MH.grille_log(10.0, 500.0, ppo)
            for graine in range(20):
                with self.subTest(ppo=ppo, graine=graine):
                    self.assertGreaterEqual(self._n_pics(f, _z_br(f), 0.01, graine), 2)

    def test_c1_pic_haut_au_dessus_de_100_Hz(self):
        """alpha = 6 met le pic haut vers 111 Hz (REFERENCE-TECHNIQUE § 01.10) : avec
        l'ancienne bande 10-100 Hz il sortait du comptage, et la caisse passait pour
        close. La bande est desormais 10-200 Hz."""
        f = MH.grille_log(10.0, 500.0, 48)
        Z = _z_br(f, alpha=6.0)
        mod = np.abs(Z)
        i_h = int(np.argmax(np.where(f > 60.0, mod, 0.0)))
        self.assertGreater(f[i_h], 100.0)                  # le pic haut est bien > 100 Hz
        self.assertGreaterEqual(self._n_pics(f, Z, 0.0, 0), 2)
        self.assertEqual(TS.BANDE_AIGUILLAGE, (10.0, 200.0))


if __name__ == '__main__':
    unittest.main()
