"""Pruebas de reproducibilidad, eficiencia y ejecución completa."""

import json
import math
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.image import imread

from simulacion.experimentos import ejecutar

RAIZ = Path(__file__).resolve().parents[1]
GRAFICAS = (
    "histograma_distribucion_principal",
    "aceptados_rechazados_principal",
    "histograma_distribucion_complementaria",
    "aceptados_rechazados_complementaria",
    "comparacion_eficiencias",
    "comparacion_propuestas",
)


class TestExperimentos(unittest.TestCase):
    def test_semilla_reproducible_y_flujos_distintos(self):
        ejecucion = ejecutar(42)
        repeticion = ejecutar(42)
        otra_semilla = ejecutar(43)
        self.assertEqual(len({e.clave_flujo for e in ejecucion.ensayos}), 8)
        for primero, segundo, tercero in zip(
            ejecucion.ensayos, repeticion.ensayos, otra_semilla.ensayos, strict=True
        ):
            with self.subTest(ensayo=primero.id):
                np.testing.assert_array_equal(primero.resultado.x, segundo.resultado.x)
                np.testing.assert_array_equal(primero.resultado.u, segundo.resultado.u)
                np.testing.assert_array_equal(primero.resultado.aceptado, segundo.resultado.aceptado)
                self.assertFalse(np.array_equal(primero.resultado.x, tercero.resultado.x))
        inicios = {tuple(e.resultado.u[:10]) for e in ejecucion.ensayos}
        self.assertEqual(len(inicios), 8)

    def test_propiedades_y_eficiencia_de_cada_ensayo(self):
        ejecucion = ejecutar(42)
        tamanos = (1000, 5000, 10000, 1000, 5000, 10000, 10000, 10000)
        for ensayo, n in zip(ejecucion.ensayos, tamanos, strict=True):
            with self.subTest(ensayo=ensayo.id):
                r = ensayo.resultado
                self.assertEqual(r.generados, n)
                self.assertEqual(r.u.size, n)
                self.assertTrue(np.all((0 <= r.x) & (r.x <= 1)))
                self.assertTrue(np.all((0 <= r.u) & (r.u < 1)))
                self.assertTrue(np.all((0 <= r.razon) & (r.razon <= 1)))
                self.assertEqual(r.aceptados + r.rechazados, n)
                self.assertAlmostEqual(r.eficiencia_experimental, 100 * r.aceptados / n)
                p = 1 / r.m
                # La proporción binomial tiene desviación estándar sqrt(p(1-p)/N).
                tolerancia_pp = 5 * 100 * math.sqrt(p * (1 - p) / n)
                self.assertAlmostEqual(
                    r.eficiencia_experimental, 100 * p, delta=tolerancia_pp
                )

    def test_consola_crea_y_valida_los_archivos_sin_entorno_grafico(self):
        with tempfile.TemporaryDirectory() as directorio:
            salida = Path(directorio) / "salida con espacios" / "resultados"
            self.assertFalse(salida.exists())
            entorno = os.environ.copy()
            for variable in ("DISPLAY", "WAYLAND_DISPLAY"):
                entorno.pop(variable, None)
            entorno.update(MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")
            proceso = subprocess.run(
                [sys.executable, str(RAIZ / "main.py"), "--semilla", "314", "--salida", str(salida)],
                cwd=directorio, env=entorno, capture_output=True, text=True, encoding="utf-8",
                timeout=120,
            )
            self.assertEqual(proceso.returncode, 0, proceso.stderr)
            self.assertIn("Semilla 314", proceso.stdout)
            self.assertIn(str(salida), proceso.stdout)
            with (salida / "configuracion.json").open(encoding="utf-8") as archivo:
                config = json.load(archivo)
            self.assertEqual(config["semilla"], 314)
            self.assertEqual(config["tamanos_simulaciones"], [1000, 5000, 10000])
            self.assertEqual(config["generador"], "PCG64")
            self.assertEqual(len(config["ensayos"]), 8)
            self.assertEqual(config["ensayos"][-1]["m"], 4 / 3)

            muestras = pd.read_csv(salida / "muestras_generadas.csv", float_precision="round_trip")
            self.assertEqual(
                list(muestras),
                ["experimento", "objetivo", "propuesta", "candidatos", "numero_candidato",
                 "x", "u", "razon_aceptacion", "estado"],
            )
            self.assertEqual(len(muestras), 52000)
            self.assertEqual(set(muestras["estado"]), {"aceptado", "rechazado"})
            resumen = pd.concat(
                [pd.read_csv(salida / f"{nombre}.csv") for nombre in
                 ("resultados_principal", "resultados_complementaria", "comparacion_propuestas")],
                ignore_index=True,
            ).set_index("experimento")
            medidas = pd.read_csv(salida / "comparacion_estadistica.csv").set_index("experimento")
            self.assertEqual(len(resumen), 8)
            self.assertEqual(list(medidas.index), list(resumen.index))
            for ensayo in ejecutar(314).ensayos:
                with self.subTest(ensayo=ensayo.id):
                    filas = muestras[muestras["experimento"] == ensayo.id]
                    r = ensayo.resultado
                    self.assertEqual(len(filas), r.generados)
                    np.testing.assert_array_equal(filas["numero_candidato"], np.arange(1, r.generados + 1))
                    np.testing.assert_array_equal(filas["x"], r.x)
                    np.testing.assert_array_equal(filas["u"], r.u)
                    np.testing.assert_array_equal(filas["razon_aceptacion"], r.razon)
                    np.testing.assert_array_equal(
                        filas["estado"] == "aceptado", filas["u"] <= filas["razon_aceptacion"]
                    )
                    self.assertEqual(resumen.loc[ensayo.id, "aceptados"], r.aceptados)
                    self.assertEqual(resumen.loc[ensayo.id, "rechazados"], r.rechazados)
                    self.assertEqual(medidas.loc[ensayo.id, "aceptados"], r.aceptados)

            for nombre in GRAFICAS:
                with self.subTest(figura=nombre):
                    imagen = imread(salida / f"{nombre}.png")
                    self.assertGreaterEqual(imagen.shape[1], 1400)
                    self.assertGreaterEqual(imagen.shape[0], 700)
