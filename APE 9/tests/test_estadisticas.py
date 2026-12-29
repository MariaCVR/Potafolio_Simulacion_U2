"""Pruebas deterministas de momentos y Kolmogórov-Smirnov."""

import unittest

import numpy as np

from simulacion.distribuciones import COMPLEMENTARIA, PRINCIPAL
from simulacion.estadisticas import calcular_medidas


class TestEstadisticas(unittest.TestCase):
    def test_momentos_experimentales_y_errores_porcentuales(self):
        principal = calcular_medidas([0.25, 0.75], PRINCIPAL)
        self.assertEqual(principal.media_experimental, 0.5)
        self.assertEqual(principal.varianza_experimental, 0.0625)
        self.assertEqual(principal.media_teorica, 2 / 3)
        self.assertEqual(principal.varianza_teorica, 1 / 18)
        self.assertAlmostEqual(principal.error_media_pct, 25)
        self.assertAlmostEqual(principal.error_varianza_pct, 12.5)
        complementaria = calcular_medidas([0.5, 1], COMPLEMENTARIA)
        self.assertEqual(complementaria.media_teorica, 0.75)
        self.assertEqual(complementaria.varianza_experimental, 0.0625)
        self.assertEqual(complementaria.varianza_teorica, 3 / 80)
        self.assertEqual(complementaria.error_media_pct, 0)
        self.assertAlmostEqual(complementaria.error_varianza_pct, 200 / 3)

    def test_kolmogorov_smirnov_con_cuantiles_conocidos(self):
        m = calcular_medidas([0.5, np.sqrt(0.75)], PRINCIPAL)
        self.assertAlmostEqual(m.ks_d, 0.25)
        self.assertAlmostEqual(m.ks_p, 1)

    def test_muestra_vacia_y_muestra_unitaria(self):
        vacia = calcular_medidas([], COMPLEMENTARIA)
        self.assertIsNone(vacia.media_experimental)
        self.assertIsNone(vacia.varianza_experimental)
        self.assertIsNone(vacia.error_media_pct)
        self.assertIsNone(vacia.error_varianza_pct)
        self.assertIsNone(vacia.ks_d)
        self.assertIsNone(vacia.ks_p)
        unitaria = calcular_medidas([0.75], COMPLEMENTARIA)
        self.assertEqual(unitaria.media_experimental, 0.75)
        self.assertEqual(unitaria.varianza_experimental, 0)
        self.assertEqual(unitaria.error_varianza_pct, 100)
        self.assertIsNone(unitaria.ks_d)
        self.assertIsNone(unitaria.ks_p)
