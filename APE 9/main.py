"""Ejecuta la práctica de aceptación-rechazo desde la terminal."""

import argparse
from pathlib import Path

import pandas as pd

from simulacion.experimentos import (
    SEMILLA_PREDETERMINADA,
    Ejecucion,
    ejecutar,
    exportar_tablas,
    preparar_tablas,
)
from simulacion.graficas import generar_graficas

COLUMNAS_EFICIENCIA = {
    "candidatos": "Número de candidatos",
    "aceptados": "Aceptados",
    "rechazados": "Rechazados",
    "eficiencia_experimental_pct": "Eficiencia experimental (%)",
    "eficiencia_teorica_pct": "Eficiencia teórica (%)",
    "diferencia_absoluta_pp": "Diferencia absoluta (pp)",
}
COLUMNAS_ESTADISTICAS = {
    "experimento": "Experimento",
    "aceptados": "Aceptados",
    "media_experimental": "Media exp.",
    "media_teorica": "Media teór.",
    "error_media_pct": "Error media (%)",
    "varianza_experimental": "Varianza exp.",
    "varianza_teorica": "Varianza teór.",
    "error_varianza_pct": "Error varianza (%)",
    "ks_d": "KS D",
    "ks_p": "Valor p",
}


def _leer_semilla(texto: str) -> int:
    try:
        semilla = int(texto)
    except ValueError as error:
        raise argparse.ArgumentTypeError("La semilla debe ser un entero no negativo.") from error
    if semilla < 0:
        raise argparse.ArgumentTypeError("La semilla debe ser un entero no negativo.")
    return semilla


def _presentar_tabla(tabla: pd.DataFrame, columnas: dict[str, str], decimales: int) -> None:
    legible = tabla[list(columnas)].rename(columns=columnas)
    print(legible.to_string(index=False, float_format=lambda n: f"{n:.{decimales}f}", na_rep="—"))


def _presentar(ejecucion: Ejecucion, tablas: dict[str, pd.DataFrame]) -> None:
    print("Práctica N.º 09 · Simulación")
    print("Generación de variables aleatorias mediante aceptación-rechazo de Von Neumann")
    tamanos = ", ".join(str(e.resultado.generados) for e in ejecucion.principal)
    print(f"Semilla {ejecucion.semilla} · PCG64 con un flujo por ensayo · N = {tamanos}")
    print("Las dos densidades objetivo se definen en [0, 1] y valen cero fuera del intervalo.")
    print("La decisión se toma con U ≤ f(X)/(M g(X)).")
    for grupo, nombre in (
        (ejecucion.principal, "resultados_principal"),
        (ejecucion.complementaria, "resultados_complementaria"),
    ):
        ensayo = grupo[-1]
        r = ensayo.resultado
        print(f"\nDistribución {ensayo.objetivo.nombre.lower()} · f(x) = {ensayo.objetivo.formula}")
        print(f"Propuesta uniforme g(x) = 1 · M = {r.m:g} · Eficiencia teórica {r.eficiencia_teorica:.2f} %")
        _presentar_tabla(tablas[nombre], COLUMNAS_EFICIENCIA, 2)
        primeros = r.x[r.aceptado][:10]
        texto = " ".join(f"{x:.6f}" for x in primeros) if primeros.size else "—"
        print(f"Primeros {primeros.size} valores aceptados con N = {r.generados}")
        print(texto)

    print("\nExperimento complementario · Influencia de la propuesta para f(x) = 2x")
    print("Uniforme g(x) = 1, M = 2 · Alternativa g(x) = 0.5 + x, M = 4/3")
    _presentar_tabla(tablas["comparacion_propuestas"], {"propuesta": "Propuesta", **COLUMNAS_EFICIENCIA}, 2)

    print("\nComparación estadística de las muestras aceptadas")
    _presentar_tabla(tablas["comparacion_estadistica"], COLUMNAS_ESTADISTICAS, 4)
    print("KS D mide la distancia máxima entre la acumulada empírica y la teórica.")
    print("El valor p mide cuán inusual es esa distancia bajo el modelo teórico.")
    print("Un valor p alto indica compatibilidad con el modelo dentro del alcance de la prueba.")
    print("\nInterpretación")
    print("Con la propuesta uniforme, la densidad cuadrática requiere una M mayor y tiene menor aceptación.")
    uniforme, alternativa = ejecucion.propuestas
    diferencia = (
        alternativa.resultado.eficiencia_experimental - uniforme.resultado.eficiencia_experimental
    )
    print(f"La alternativa permite M = 4/3 y cambia la aceptación observada en {diferencia:+.2f} pp.")
    print("El tiempo de ejecución también depende del costo de generar cada candidato.")
    print("Las tasas experimentales fluctúan. La eficiencia teórica depende de M.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--semilla", type=_leer_semilla, default=SEMILLA_PREDETERMINADA,
        help="entero no negativo para reproducir los ensayos (predeterminado: %(default)s)",
    )
    parser.add_argument("--mostrar", action="store_true", help="abre las gráficas con Tk")
    parser.add_argument(
        "--salida", type=Path, default=Path("resultados"),
        help="carpeta para tablas, configuración y gráficas (predeterminado: %(default)s)",
    )
    args = parser.parse_args()

    ejecucion = ejecutar(args.semilla)
    tablas = preparar_tablas(ejecucion)
    exportar_tablas(ejecucion, tablas, args.salida)
    _presentar(ejecucion, tablas)
    print(f"\nArchivos de resultados en {args.salida.resolve()}", flush=True)
    try:
        generar_graficas(ejecucion, args.salida, args.mostrar)
    except ImportError as error:
        if not args.mostrar:
            raise
        parser.error(f"--mostrar requiere Tk y una sesión gráfica. Detalle de Matplotlib: {error}")


if __name__ == "__main__":
    main()
