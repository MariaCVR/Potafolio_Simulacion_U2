"""Prueba integral de la ejecución predeterminada y sus archivos."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import matplotlib.image as mpimg
import numpy as np
import pandas as pd


class PruebasEjecucion(unittest.TestCase):
    def test_ejecucion_y_resultados_en_carpeta_limpia(self):
        proyecto = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as temporal:
            destino = Path(temporal)
            shutil.copy2(proyecto / "main.py", destino)
            shutil.copytree(
                proyecto / "simulacion", destino / "simulacion",
                ignore=shutil.ignore_patterns("__pycache__"),
            )
            entorno = os.environ.copy()
            entorno.pop("DISPLAY", None)
            entorno.pop("WAYLAND_DISPLAY", None)
            entorno["MPLBACKEND"] = "TkAgg"
            entorno["MPLCONFIGDIR"] = str(destino / "matplotlib")
            entorno["PYTHONIOENCODING"] = "utf-8"
            ejecucion = subprocess.run(
                [sys.executable, "main.py"], cwd=destino, env=entorno,
                capture_output=True, encoding="utf-8", check=False, timeout=60,
            )
            self.assertEqual(ejecucion.returncode, 0, ejecucion.stderr)
            self.assertIn("Semilla 42", ejecucion.stdout)
            self.assertIn("Primeros 10 valores exponenciales", ejecucion.stdout)
            self.assertIn("Datos por tasa  10000", ejecucion.stdout)

            resultados = destino / "resultados"
            for nombre in ("histograma_uniforme.png", "histograma_exponencial.png", "comparacion_lambda.png"):
                with self.subTest(grafica=nombre):
                    imagen = mpimg.imread(resultados / nombre)
                    self.assertGreaterEqual(imagen.shape[0], 700)
                    self.assertGreaterEqual(imagen.shape[1], 1200)
                    self.assertGreater(float(imagen.std()), 0.01)

            comparacion = pd.read_csv(resultados / "comparacion_estadistica.csv")
            self.assertEqual(comparacion.columns.tolist(), [
                "Lambda", "Media teórica", "Media experimental", "Varianza teórica",
                "Varianza experimental", "Error porcentual de la media",
                "Error porcentual de la varianza",
            ])
            np.testing.assert_array_equal(comparacion["Lambda"], [0.5, 1.0, 2.0])
            np.testing.assert_array_equal(comparacion["Media teórica"], [2.0, 1.0, 0.5])
            np.testing.assert_array_equal(comparacion["Varianza teórica"], [4.0, 1.0, 0.25])

            muestras = pd.read_csv(resultados / "muestras_generadas.csv", float_precision="round_trip")
            self.assertEqual(muestras.shape, (10_000, 4))
            self.assertEqual(muestras.columns.tolist(), [
                "uniforme", "exponencial_lambda_0.5", "exponencial_lambda_1.0",
                "exponencial_lambda_2.0",
            ])
            uniforme = muestras["uniforme"].to_numpy()
            self.assertTrue(np.all((uniforme > 0) & (uniforme < 1)))
            for fila, tasa in zip(comparacion.to_dict("records"), (0.5, 1.0, 2.0), strict=True):
                with self.subTest(tasa=tasa):
                    exponencial = muestras[f"exponencial_lambda_{tasa:.1f}"].to_numpy()
                    np.testing.assert_allclose(exponencial, -np.log1p(-uniforme) / tasa, atol=0)
                    self.assertAlmostEqual(exponencial.mean(), fila["Media experimental"])
                    self.assertAlmostEqual(exponencial.var(ddof=0), fila["Varianza experimental"])
