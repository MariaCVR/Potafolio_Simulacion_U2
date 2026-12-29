"""Pruebas de la generación uniforme y la Transformada Inversa."""

import unittest
from unittest.mock import patch

import numpy as np

from simulacion.distribuciones import generar_uniformes, transformar_exponencial


class PruebasDistribuciones(unittest.TestCase):
    def test_muestra_uniforme_predeterminada(self):
        muestra = generar_uniformes()
        self.assertEqual(muestra.shape, (10_000,))
        self.assertTrue(np.all((muestra > 0) & (muestra < 1)))

    def test_ceros_se_vuelven_a_muestrear(self):
        with patch("simulacion.distribuciones.np.random.default_rng") as crear_generador:
            generar = crear_generador.return_value.random
            generar.side_effect = [np.array([0.0, 0.75]), np.array([0.0]), np.array([0.25])]
            np.testing.assert_array_equal(generar_uniformes(2), [0.25, 0.75])

    def test_semilla_reproducible(self):
        primera = generar_uniformes(semilla=123)
        np.testing.assert_array_equal(primera, generar_uniformes(semilla=123))
        self.assertFalse(np.array_equal(primera, generar_uniformes(semilla=124)))

    def test_inversa_con_cuantiles_conocidos(self):
        uniformes = [0.5, 0.75, 0.875]
        esperado = np.log(2) * np.array([1, 2, 3]) / 0.5
        np.testing.assert_allclose(transformar_exponencial(uniformes, 0.5), esperado)

    def test_inversa_conserva_precision_cerca_de_cero(self):
        uniforme = 1e-20
        resultado = transformar_exponencial([uniforme], 1.0)
        np.testing.assert_allclose(resultado, [uniforme], atol=0)

    def test_exponenciales_finitas_y_no_negativas(self):
        uniformes = generar_uniformes()
        for tasa in (0.5, 1.0, 2.0):
            with self.subTest(tasa=tasa):
                muestra = transformar_exponencial(uniformes, tasa)
                self.assertEqual(muestra.size, uniformes.size)
                self.assertTrue(np.all(np.isfinite(muestra) & (muestra >= 0)))

    def test_rechaza_tasas_invalidas(self):
        for tasa in (0.0, -1.0, np.inf, -np.inf, np.nan):
            with self.subTest(tasa=tasa), self.assertRaises(ValueError):
                transformar_exponencial([0.5], tasa)

    def test_rechaza_uniformes_fuera_del_intervalo_abierto(self):
        for uniforme in (-0.5, 0.0, 1.0, 1.5, np.nan, np.inf):
            with self.subTest(uniforme=uniforme), self.assertRaises(ValueError):
                transformar_exponencial([uniforme], 0.5)

    def test_rechaza_resultados_no_finitos(self):
        with self.assertRaises(ValueError):
            transformar_exponencial([0.5], 1e-320)
