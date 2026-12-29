"""Medidas descriptivas y comparación con los valores teóricos."""

import numpy as np
from numpy.typing import ArrayLike

from simulacion.distribuciones import validar_tasa


def resumir_muestra(muestra: ArrayLike) -> tuple[float, float]:
    """Devuelve la media y la varianza descriptiva con divisor N."""
    return float(np.mean(muestra)), float(np.var(muestra, ddof=0))


def error_porcentual(experimental: float, teorico: float) -> float:
    """Calcula el error porcentual absoluto respecto al valor teórico."""
    if teorico == 0:
        raise ValueError("El error porcentual requiere un valor teórico distinto de cero.")
    return abs(experimental - teorico) / abs(teorico) * 100


def comparar_exponencial(muestra: ArrayLike, tasa: float) -> dict[str, float]:
    """Devuelve las medidas y los errores de una muestra exponencial."""
    validar_tasa(tasa)
    media, varianza = resumir_muestra(muestra)
    media_teorica = 1 / tasa
    varianza_teorica = media_teorica * media_teorica
    return {
        "Lambda": tasa,
        "Media teórica": media_teorica,
        "Media experimental": media,
        "Varianza teórica": varianza_teorica,
        "Varianza experimental": varianza,
        "Error porcentual de la media": error_porcentual(media, media_teorica),
        "Error porcentual de la varianza": error_porcentual(varianza, varianza_teorica),
    }
