"""Comprueba la regla de aceptación y los límites del algoritmo."""

import unittest

import numpy as np

from simulacion.aceptacion_rechazo import clasificar, simular
from simulacion.distribuciones import ALTERNATIVA, COMPLEMENTARIA, PRINCIPAL, UNIFORME


class TestAceptacionRechazo(unittest.TestCase):
    def test_criterio_inclusivo_y_particion(self):
        x = np.array([0, 0.25, 0.25, 0.5, 0.75, 1])
        u = np.array([0, 0.25, 0.2501, 0.49, 0.9, 1])
        r = clasificar(x, u, PRINCIPAL.densidad, UNIFORME.densidad, 2)
        np.testing.assert_array_equal(r.razon, x)
        np.testing.assert_array_equal(r.aceptado, [True, True, False, True, False, True])
        np.testing.assert_array_equal(r.x[r.aceptado], [0, 0.25, 0.5, 1])
        np.testing.assert_array_equal(r.x[~r.aceptado], [0.25, 0.75])
        np.testing.assert_array_equal(r.u[r.aceptado], [0, 0.25, 0.49, 1])
        np.testing.assert_array_equal(r.u[~r.aceptado], [0.2501, 0.9])
        self.assertEqual((r.generados, r.aceptados, r.rechazados), (6, 4, 2))
        self.assertAlmostEqual(r.eficiencia_experimental, 100 * 4 / 6)
        self.assertEqual(r.eficiencia_teorica, 50)

    def test_criterios_cuadratico_y_alternativo(self):
        cuadratico = clasificar(
            [0.5, 0.5], [0.25, 0.4], COMPLEMENTARIA.densidad, UNIFORME.densidad, 3
        )
        np.testing.assert_array_equal(cuadratico.razon, [0.25, 0.25])
        np.testing.assert_array_equal(cuadratico.aceptado, [True, False])
        alternativo = clasificar(
            [0.5, 0.5, 0.25], [0.75, 0.751, 0.49], PRINCIPAL.densidad, ALTERNATIVA.densidad, 4 / 3
        )
        np.testing.assert_array_equal(alternativo.razon, [0.75, 0.75, 0.5])
        np.testing.assert_array_equal(alternativo.aceptado, [True, False, True])
        self.assertEqual(alternativo.eficiencia_teorica, 75)

    def test_genera_dos_bloques_de_exactamente_n_uniformes(self):
        n = 17
        generador = np.random.default_rng(14)
        referencia = np.random.default_rng(14)
        r = simular(n, PRINCIPAL, UNIFORME, 2, generador)
        np.testing.assert_array_equal(r.x, referencia.random(n))
        np.testing.assert_array_equal(r.u, referencia.random(n))
        self.assertEqual(generador.random(), referencia.random())
        self.assertEqual(r.generados, n)

    def test_n_o_m_invalidos(self):
        generador = np.random.default_rng(0)
        for n in (0, -1, 1.5, True, "4"):
            with self.subTest(n=n), self.assertRaisesRegex(ValueError, "N debe"):
                simular(n, PRINCIPAL, UNIFORME, 2, generador)
        for m in (0, -1, 0.5, float("nan"), float("inf"), True, "2"):
            with self.subTest(m=m), self.assertRaisesRegex(ValueError, "M debe"):
                simular(4, PRINCIPAL, UNIFORME, m, generador)

    def test_detecta_envolvente_invalida_sin_recortar_razones(self):
        for m in (1.8, np.nextafter(2.0, 1.0)):
            with self.subTest(m=m), self.assertRaisesRegex(ValueError, "Envolvente inválida"):
                clasificar([0.1, 1], [0.4, 0.1], PRINCIPAL.densidad, UNIFORME.densidad, m)
        with self.assertRaisesRegex(ValueError, "densidad propuesta"):
            clasificar([1.2], [0.5], PRINCIPAL.densidad, UNIFORME.densidad, 2)

    def test_uniformes_invalidos_o_longitudes_inconsistentes(self):
        for u in ([], [0.2, 0.3], [-0.1], [1.1], [np.nan]):
            with self.subTest(u=u), self.assertRaises(ValueError):
                clasificar([0.5], u, PRINCIPAL.densidad, UNIFORME.densidad, 2)

    def test_todos_los_candidatos_pueden_ser_rechazados(self):
        r = clasificar([0.1, 0.2], [0.3, 0.4], PRINCIPAL.densidad, UNIFORME.densidad, 2)
        self.assertEqual((r.aceptados, r.rechazados, r.eficiencia_experimental), (0, 2, 0))
