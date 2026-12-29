"""Ejecuta las cinco actividades de la práctica de simulación."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from simulacion import graficas
from simulacion.distribuciones import (
    SEMILLA_PREDETERMINADA,
    TAMANO_MUESTRA,
    TASAS,
    generar_uniformes,
    transformar_exponencial,
)
from simulacion.estadisticas import comparar_exponencial, resumir_muestra


def mostrar_tabla(tabla: pd.DataFrame) -> None:
    """Imprime la comparación con encabezados breves para la terminal."""
    tabla_terminal = tabla.rename(columns={
        "Error porcentual de la media": "Error media (%)",
        "Error porcentual de la varianza": "Error varianza (%)",
    })
    print(tabla_terminal.to_string(
        index=False, float_format="{:.6f}".format, formatters={"Lambda": "{:.1f}".format}
    ))


def main() -> None:
    """Genera las muestras, compara sus estadísticas y guarda los resultados."""
    parser = argparse.ArgumentParser(
        description="Práctica 08 de Simulación — método de la Transformada Inversa."
    )
    parser.add_argument(
        "--semilla", type=int, default=SEMILLA_PREDETERMINADA,
        help=f"entero no negativo para el generador (predeterminado: {SEMILLA_PREDETERMINADA})",
    )
    parser.add_argument("--mostrar", action="store_true", help="abre las gráficas en ventanas")
    argumentos = parser.parse_args()
    if argumentos.semilla < 0:
        parser.error("--semilla debe ser un entero no negativo.")

    try:
        graficas.configurar_backend(argumentos.mostrar)
    except ImportError as error:
        parser.error(f"No se pudieron habilitar las ventanas. Comprueba Tk y la sesión gráfica. {error}")

    resultados = Path("resultados")
    resultados.mkdir(exist_ok=True)
    uniforme_png = resultados / "histograma_uniforme.png"
    exponencial_png = resultados / "histograma_exponencial.png"
    comparacion_png = resultados / "comparacion_lambda.png"
    estadistica_csv = resultados / "comparacion_estadistica.csv"
    muestras_csv = resultados / "muestras_generadas.csv"
    tasa_inicial, *otras_tasas = TASAS

    print("Práctica N.º 08 de Simulación")
    print("Generación de variables aleatorias mediante el método de Transformada Inversa")
    tasas_configuradas = ", ".join(f"{tasa:.1f}" for tasa in TASAS)
    print(f"Muestra de {TAMANO_MUESTRA} datos · Semilla {argumentos.semilla} · λ = {tasas_configuradas}")

    print("\n1. Generación de variables uniformes")
    uniformes = generar_uniformes(semilla=argumentos.semilla)
    media_uniforme, varianza_uniforme = resumir_muestra(uniformes)
    print(f"Media experimental {media_uniforme:.6f} | teórica {0.5:.6f}")
    print(f"Varianza experimental {varianza_uniforme:.6f} | teórica {1 / 12:.6f}")
    graficas.histograma_uniforme(uniformes, uniforme_png)

    print(f"\n2. Transformada Inversa con λ = {tasa_inicial:.1f}")
    exponencial = transformar_exponencial(uniformes, tasa_inicial)
    primeros_valores = np.array2string(
        exponencial[:10], separator=", ", formatter={"float_kind": "{:.6f}".format}
    )
    print(f"Primeros 10 valores exponenciales\n{primeros_valores}")
    print(f"Cantidad total de valores exponenciales para λ = {tasa_inicial:.1f}  {exponencial.size}")

    print("\n3. Histograma exponencial y densidad teórica")
    graficas.histograma_exponencial(exponencial, tasa_inicial, exponencial_png)
    print(f"Gráfica guardada en {exponencial_png.as_posix()}")

    print("\n4. Comparación de medidas estadísticas")
    estadistica_inicial = comparar_exponencial(exponencial, tasa_inicial)
    mostrar_tabla(pd.DataFrame([estadistica_inicial]))
    print("Varianza poblacional (ddof=0) con divisor N para describir los datos generados.")

    print("\n5. Experimentación con diferentes valores de λ")
    muestras = {tasa_inicial: exponencial}
    estadisticas = [estadistica_inicial]
    for tasa in otras_tasas:
        muestra = transformar_exponencial(uniformes, tasa)
        muestras[tasa] = muestra
        estadisticas.append(comparar_exponencial(muestra, tasa))
    comparacion = pd.DataFrame(estadisticas)
    mostrar_tabla(comparacion)
    print(f"Datos por tasa  {uniformes.size}")
    graficas.comparar_histogramas(muestras, comparacion_png)

    datos = pd.DataFrame({
        "uniforme": uniformes,
        **{f"exponencial_lambda_{tasa:.1f}": muestra for tasa, muestra in muestras.items()},
    })
    comparacion.to_csv(estadistica_csv, index=False, encoding="utf-8", lineterminator="\n")
    datos.to_csv(muestras_csv, index=False, encoding="utf-8", lineterminator="\n")

    print("\nInterpretación")
    print(
        f"Para λ = {tasa_inicial:.1f}, el error de la media es "
        f"{estadistica_inicial['Error porcentual de la media']:.4f} % "
        f"y el de la varianza es {estadistica_inicial['Error porcentual de la varianza']:.4f} %."
    )
    print("Con una tasa mayor, los valores se concentran cerca de cero y disminuyen la media y la varianza.")
    print("Al reutilizar U, el escalado conserva el error porcentual de cada medida entre tasas.")

    print("\nArchivos generados")
    for ruta in (uniforme_png, exponencial_png, comparacion_png, estadistica_csv, muestras_csv):
        print(f"  {ruta.as_posix()}")
    graficas.finalizar_graficas(argumentos.mostrar)


if __name__ == "__main__":
    main()
