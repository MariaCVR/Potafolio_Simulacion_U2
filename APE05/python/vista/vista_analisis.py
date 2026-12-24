
class VistaAnalisis:

    def mostrar_menu(self):

        print("\n========================================")
        print("        ANALISIS DEL GENERADOR LCG")
        print("========================================")
        print("1. Comparar Python y Java")
        print("2. Comparar diferentes semillas")
        print("3. Analizar periodo")
        print("4. Salir")
        print("========================================")

        return input("Seleccione una opcion: ")

    def solicitar_semilla(self):

        return int(input("Ingrese la semilla: "))

    def mostrar_comparacion(self, datos):

        print("\nCOMPARACION PYTHON Y JAVA")
        print("=" * 55)

        print(f"{'N':<5}{'Python':<16}{'Java':<16}{'Coinciden'}")

        print("-" * 55)

        for n, xp, xj, up, uj, coincide in datos[:20]:

            estado = "Si" if coincide else "No"

            print(f"{n:<5}{xp:<16}{xj:<16}{estado}")

        coincidencias = sum(fila[5] for fila in datos)

        print("=" * 55)
        print(f"Total de observaciones: {len(datos)}")
        print(f"Coincidencias: {coincidencias}")
        print(f"Diferencias: {len(datos) - coincidencias}")
        print(f"Porcentaje: {coincidencias / len(datos):.2%}")

    def mostrar_semillas(self, datos1, datos2, s1, s2):

        print("\nCOMPARACION ENTRE SEMILLAS")
        print("=" * 55)

        print(f"{'N':<5}{str(s1):<20}{str(s2):<20}")

        print("-" * 55)

        for a, b in zip(datos1[:20], datos2[:20]):

            print(f"{a[0]:<5}{a[2]:<20.10f}{b[2]:<20.10f}")

        coincidencias = sum(
            a[1] == b[1] for a, b in zip(datos1, datos2)
        )

        print("=" * 55)
        print(f"Observaciones por semilla: {len(datos1)}")
        print(f"Coincidencias: {coincidencias}")
        print(f"Diferencias: {len(datos1) - coincidencias}")

    def mostrar_estadisticas(self, e1, e2, s1, s2):

        print("\nCOMPARACION ESTADISTICA")
        print("=" * 60)

        print(f"{'Estadistica':<20}{str(s1):<20}{str(s2):<20}")

        print("-" * 60)

        for nombre in e1:

            if nombre == "Repeticiones":

                print(f"{nombre:<20}{e1[nombre]:<20}{e2[nombre]:<20}")

            else:

                print(
                    f"{nombre:<20}"
                    f"{e1[nombre]:<20.10f}"
                    f"{e2[nombre]:<20.10f}"
                )

        print("=" * 60)
        print("Media teorica: 0.5")
        print("Varianza teorica: 0.0833333333")

    def mostrar_periodo(self, resultado):

        c1, c2, c3, m = resultado

        print("\nANALISIS DEL PERIODO")
        print("=" * 55)
        print("Teorema de Hull-Dobell")

        print(f"1. MCD(c, m) = 1: {'Cumple' if c1 else 'No cumple'}")

        print(
            "2. (a - 1) divisible por 2: "
            f"{'Cumple' if c2 else 'No cumple'}"
        )

        print(
            "3. (a - 1) divisible por 4: "
            f"{'Cumple' if c3 else 'No cumple'}"
        )

        if c1 and c2 and c3:

            print("\nEl generador tiene periodo completo.")
            print(f"Periodo teorico: {m:,}")
            print("Observaciones generadas: 10000")
            print(f"Porcentaje del periodo: {100 * 10000 / m:.9f}%")

        else:

            print("No se garantiza un periodo completo.")

        print("=" * 55)

    def mostrar_mensaje(self, mensaje):

        print(mensaje)
