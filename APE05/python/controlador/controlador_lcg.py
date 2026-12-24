
import csv
from pathlib import Path

from modelo.modelo_lcg import ModeloLCG
from vista.vista_lcg import VistaLCG


class ControladorLCG:

    def __init__(self):

        self.modelo = ModeloLCG()
        self.vista = VistaLCG()
        self.resultados = []

        self.raiz = Path(__file__).resolve().parents[2]

    def guardar_resultados(self):

        carpeta = (
            self.raiz / "resultados"
            / f"semilla_{self.modelo.semilla}"
        )

        carpeta.mkdir(parents=True, exist_ok=True)

        ruta = carpeta / "resultados_python.csv"

        with ruta.open(
            "w", newline="", encoding="utf-8"
        ) as archivo:

            escritor = csv.writer(archivo)
            escritor.writerow(["n", "X", "U"])
            escritor.writerows(self.resultados)

        self.vista.mostrar_mensaje(
            f"\nResultados guardados en: {ruta}"
        )

    def iniciar(self):

        while True:

            opcion = self.vista.mostrar_menu()

            if opcion == "1":

                self.resultados = self.modelo.generar()

                self.vista.mostrar_resultados(
                    self.resultados,
                    self.modelo.semilla
                )

                self.guardar_resultados()

            elif opcion == "2":

                try:
                    semilla = self.vista.solicitar_semilla()

                    self.modelo = ModeloLCG(semilla)
                    self.resultados = []

                    self.vista.mostrar_mensaje(
                        f"Semilla actualizada: {semilla}"
                    )

                except ValueError:
                    self.vista.mostrar_mensaje(
                        "Ingrese una semilla entera entre "
                        "0 y 4294967295."
                    )

            elif opcion == "3":

                if not self.resultados:

                    self.vista.mostrar_mensaje(
                        "Primero debe generar los números."
                    )

                else:

                    carpeta = self.raiz / "graficas"
                    carpeta.mkdir(exist_ok=True)

                    ruta = carpeta / (
                        f"secuencia_python_"
                        f"{self.modelo.semilla}.png"
                    )

                    self.vista.graficar(
                        self.resultados,
                        self.modelo.semilla,
                        ruta
                    )

            elif opcion == "4":

                self.vista.mostrar_mensaje(
                    "Programa finalizado."
                )

                break

            else:

                self.vista.mostrar_mensaje(
                    "Opción no válida."
                )
