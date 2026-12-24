
import matplotlib.pyplot as plt


class VistaLCG:

    def mostrar_menu(self):
        print("\n======================================")
        print("    GENERADOR CONGRUENCIAL LINEAL")
        print("              PYTHON")
        print("======================================")
        print("1. Generar números pseudoaleatorios")
        print("2. Cambiar semilla")
        print("3. Mostrar gráfica")
        print("4. Salir")
        print("======================================")

        return input("Seleccione una opción: ")

    def solicitar_semilla(self):
        return int(input("Ingrese la nueva semilla: "))

    def mostrar_resultados(self, resultados, semilla):

        print(f"\nSemilla utilizada: {semilla}")
        print(f"Valores generados: {len(resultados)}")

        print("\nPrimeras 20 observaciones")
        print("-" * 45)
        print(f"{'N':<6}{'X':<18}{'U':<18}")
        print("-" * 45)

        for n, x, u in resultados[:20]:
            print(f"{n:<6}{x:<18}{u:.10f}")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def graficar(self, resultados, semilla, ruta):

        observaciones = [dato[0] for dato in resultados]
        valores = [dato[2] for dato in resultados]

        plt.figure(figsize=(12, 5))

        plt.scatter(
            observaciones,
            valores,
            color="royalblue",
            s=3,
            alpha=0.6
        )

        plt.title(f"Generador LCG - Semilla {semilla}")
        plt.xlabel("Número de observación")
        plt.ylabel("Valor normalizado")
        plt.ylim(0, 1)
        plt.grid(alpha=0.3)
        plt.tight_layout()

        plt.savefig(ruta, dpi=200)
        plt.show()
        plt.close()
