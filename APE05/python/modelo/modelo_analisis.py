
import csv
from math import gcd
from statistics import mean, pvariance

from modelo.modelo_lcg import ModeloLCG


class ModeloAnalisis:

    def leer_csv(self, ruta):

        with ruta.open(encoding="utf-8", newline="") as archivo:

            datos = [
                (int(fila["n"]), int(fila["X"]), float(fila["U"]))
                for fila in csv.DictReader(archivo)
            ]

        if len(datos) != ModeloLCG.N:
            raise ValueError("El archivo debe contener 10000 valores.")

        return datos

    def comparar(self, datos_python, datos_java):

        comparacion = []

        for n, (p, j) in enumerate(
            zip(datos_python, datos_java), 1
        ):

            coinciden = p == j and p[0] == n

            comparacion.append(
                (n, p[1], j[1], p[2], j[2], coinciden)
            )

        return comparacion

    def estadisticas(self, datos):

        valores = [dato[2] for dato in datos]

        return {
            "Media": mean(valores),
            "Varianza": pvariance(valores),
            "Minimo": min(valores),
            "Maximo": max(valores),
            "Repeticiones": len(datos) - len(
                set(dato[1] for dato in datos)
            )
        }

    def analizar_periodo(self):

        a = ModeloLCG.A
        c = ModeloLCG.C
        m = ModeloLCG.M

        condicion1 = gcd(c, m) == 1
        condicion2 = (a - 1) % 2 == 0
        condicion3 = (a - 1) % 4 == 0

        return condicion1, condicion2, condicion3, m
