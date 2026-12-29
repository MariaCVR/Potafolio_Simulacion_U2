"""Pruebas de las medidas descriptivas y las referencias teóricas."""

import unittest

from simulacion.distribuciones import generar_uniformes, transformar_exponencial
from simulacion.estadisticas import comparar_exponencial, error_porcentual, resumir_muestra


class PruebasEstadisticas(unittest.TestCase):
    def test_media_y_varianza_poblacional(self):
        self.assertEqual(resumir_muestra([1, 3, 5, 7]), (4.0, 5.0))

    def test_error_porcentual_absoluto(self):
        self.assertAlmostEqual(error_porcentual(1.8, 2.0), 10.0)
        self.assertAlmostEqual(error_porcentual(-2.2, -2.0), 10.0)
        self.assertEqual(error_porcentual(2.0, 2.0), 0.0)
        with self.assertRaises(ValueError):
            error_porcentual(1.0, 0.0)

    def test_comparacion_con_muestra_conocida(self):
        fila = comparar_exponencial([1, 2, 3, 6], 0.5)
        self.assertEqual(fila["Media experimental"], 3.0)
        self.assertEqual(fila["Varianza experimental"], 3.5)
        self.assertEqual(fila["Error porcentual de la media"], 50.0)
        self.assertEqual(fila["Error porcentual de la varianza"], 12.5)

    def test_estadisticas_experimentales_y_teoricas(self):
        uniformes = generar_uniformes()
        media, varianza = resumir_muestra(uniformes)
        self.assertAlmostEqual(media, 0.5, delta=0.015)
        self.assertAlmostEqual(varianza, 1 / 12, delta=0.005)

        for tasa, media_teorica, varianza_teorica in ((0.5, 2, 4), (1.0, 1, 1), (2.0, 0.5, 0.25)):
            with self.subTest(tasa=tasa):
                fila = comparar_exponencial(transformar_exponencial(uniformes, tasa), tasa)
                self.assertEqual(fila["Media teórica"], media_teorica)
                self.assertEqual(fila["Varianza teórica"], varianza_teorica)
                # Márgenes relativos amplios para una muestra de 10 000 observaciones.
                self.assertLess(fila["Error porcentual de la media"], 5.0)
                self.assertLess(fila["Error porcentual de la varianza"], 15.0)
