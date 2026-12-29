"""Pruebas de las densidades y sus funciones acumuladas."""

import unittest

import numpy as np

from simulacion.distribuciones import (
    ALTERNATIVA,
    COMPLEMENTARIA,
    PRINCIPAL,
    UNIFORME,
    acumulada_alternativa,
    inversa_alternativa,
)
from simulacion.experimentos import M_ALTERNATIVA, M_COMPLEMENTARIA, M_PRINCIPAL


class TestDistribuciones(unittest.TestCase):
    def test_densidades_con_limites_y_valores_fuera_del_soporte(self):
        x = [-1, 0, 0.25, 0.5, 1, 2]
        casos = (
            (PRINCIPAL, [0, 0, 0.5, 1, 2, 0]),
            (COMPLEMENTARIA, [0, 0, 0.1875, 0.75, 3, 0]),
            (UNIFORME, [0, 1, 1, 1, 1, 0]),
            (ALTERNATIVA, [0, 0.5, 0.75, 1, 1.5, 0]),
        )
        for distribucion, esperado in casos:
            with self.subTest(distribucion=distribucion.nombre):
                np.testing.assert_array_equal(distribucion.densidad(x), esperado)
                self.assertEqual(distribucion.densidad(0.5), esperado[3])

    def test_acumuladas_con_extremos(self):
        x = [-np.inf, 0, 0.5, 1, np.inf]
        np.testing.assert_array_equal(PRINCIPAL.acumulada(x), [0, 0, 0.25, 1, 1])
        np.testing.assert_array_equal(COMPLEMENTARIA.acumulada(x), [0, 0, 0.125, 1, 1])
        np.testing.assert_array_equal(acumulada_alternativa(x), [0, 0, 0.375, 1, 1])

    def test_normalizacion_e_inversa_de_la_propuesta_alternativa(self):
        np.testing.assert_array_equal(inversa_alternativa([0, 0.375, 1]), [0, 0.5, 1])
        v = np.linspace(0, 1, 201)
        np.testing.assert_allclose(acumulada_alternativa(inversa_alternativa(v)), v, atol=1e-15)
        self.assertAlmostEqual(np.trapezoid(ALTERNATIVA.densidad(v), v), 1)
        rng = np.random.default_rng(42)
        v_generado = np.random.default_rng(42).random(100)
        np.testing.assert_array_equal(ALTERNATIVA.generar(rng, 100), inversa_alternativa(v_generado))

    def test_envolventes_validas_y_ajustadas(self):
        x = np.linspace(0, 1, 10001)
        combinaciones = (
            (PRINCIPAL, UNIFORME, M_PRINCIPAL),
            (COMPLEMENTARIA, UNIFORME, M_COMPLEMENTARIA),
            (PRINCIPAL, ALTERNATIVA, M_ALTERNATIVA),
        )
        for objetivo, propuesta, m in combinaciones:
            with self.subTest(objetivo=objetivo.nombre, propuesta=propuesta.nombre):
                f = objetivo.densidad(x)
                envolvente = m * propuesta.densidad(x)
                self.assertTrue(np.all(f <= envolvente))
                self.assertEqual(f[-1], envolvente[-1])
