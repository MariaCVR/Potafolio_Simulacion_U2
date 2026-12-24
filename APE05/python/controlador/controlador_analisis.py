
from pathlib import Path

from modelo.modelo_analisis import ModeloAnalisis
from vista.vista_analisis import VistaAnalisis


class ControladorAnalisis:

    def __init__(self):

        self.modelo = ModeloAnalisis()
        self.vista = VistaAnalisis()

        self.raiz = Path(__file__).resolve().parents[2]

    def obtener_datos(self, semilla, lenguaje):

        ruta = (
            self.raiz / "resultados"
            / f"semilla_{semilla}"
            / f"resultados_{lenguaje}.csv"
        )

        return self.modelo.leer_csv(ruta)

    def comparar_lenguajes(self):

        semilla = self.vista.solicitar_semilla()

        datos_python = self.obtener_datos(semilla, "python")
        datos_java = self.obtener_datos(semilla, "java")

        comparacion = self.modelo.comparar(
            datos_python, datos_java
        )

        self.vista.mostrar_comparacion(comparacion)

    def comparar_semillas(self):

        self.vista.mostrar_mensaje("\nPrimera semilla")
        s1 = self.vista.solicitar_semilla()

        self.vista.mostrar_mensaje("\nSegunda semilla")
        s2 = self.vista.solicitar_semilla()

        datos1 = self.obtener_datos(s1, "python")
        datos2 = self.obtener_datos(s2, "python")

        self.vista.mostrar_semillas(
            datos1, datos2, s1, s2
        )

        estadisticas1 = self.modelo.estadisticas(datos1)
        estadisticas2 = self.modelo.estadisticas(datos2)

        self.vista.mostrar_estadisticas(
            estadisticas1, estadisticas2, s1, s2
        )

    def iniciar(self):

        while True:

            opcion = self.vista.mostrar_menu()

            try:

                if opcion == "1":

                    self.comparar_lenguajes()

                elif opcion == "2":

                    self.comparar_semillas()

                elif opcion == "3":

                    resultado = self.modelo.analizar_periodo()

                    self.vista.mostrar_periodo(resultado)

                elif opcion == "4":

                    self.vista.mostrar_mensaje(
                        "Programa finalizado."
                    )

                    break

                else:

                    self.vista.mostrar_mensaje(
                        "Opcion no valida."
                    )

            except FileNotFoundError:

                self.vista.mostrar_mensaje(
                    "Error: primero debe generar los resultados "
                    "con la semilla indicada."
                )

            except (ValueError, OSError, KeyError) as error:

                self.vista.mostrar_mensaje(
                    f"Error: {error}"
                )
