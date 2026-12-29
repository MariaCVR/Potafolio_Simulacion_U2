"""Generación de muestras uniformes y exponenciales."""

import numpy as np
from numpy.typing import ArrayLike, NDArray


TAMANO_MUESTRA = 10_000
SEMILLA_PREDETERMINADA = 42
TASAS = (0.5, 1.0, 2.0)


def generar_uniformes(
    cantidad: int = TAMANO_MUESTRA, semilla: int = SEMILLA_PREDETERMINADA
) -> NDArray[np.float64]:
    """Genera una muestra reproducible en el intervalo abierto (0, 1)."""
    if cantidad <= 0:
        raise ValueError("La cantidad de datos debe ser positiva.")

    generador = np.random.default_rng(semilla)
    uniformes = generador.random(cantidad)

    # El generador usa [0, 1). Solo es necesario volver a muestrear los ceros.
    ceros = uniformes == 0
    while ceros.any():
        uniformes[ceros] = generador.random(int(ceros.sum()))
        ceros = uniformes == 0

    return uniformes


def validar_tasa(tasa: float) -> None:
    """Comprueba que la tasa exponencial sea finita y positiva."""
    if not np.isfinite(tasa) or tasa <= 0:
        raise ValueError("El parámetro λ debe ser finito y mayor que cero.")


def transformar_exponencial(uniformes: ArrayLike, tasa: float) -> NDArray[np.float64]:
    """Aplica la inversa de la acumulada exponencial a una muestra uniforme."""
    validar_tasa(tasa)
    valores = np.asarray(uniformes, dtype=float)
    if not np.all((valores > 0) & (valores < 1)):
        raise ValueError("Los valores uniformes deben pertenecer a (0, 1).")

    # log1p conserva la precisión cuando u es muy cercano a cero.
    with np.errstate(over="ignore"):
        exponenciales = -np.log1p(-valores) / tasa

    if not np.all(np.isfinite(exponenciales) & (exponenciales >= 0)):
        raise ValueError("La transformación debe producir valores finitos y no negativos.")

    return exponenciales
