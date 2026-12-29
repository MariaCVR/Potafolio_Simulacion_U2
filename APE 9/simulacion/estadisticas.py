"""Validación descriptiva y prueba de Kolmogórov-Smirnov."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike
from scipy.stats import kstest

from .distribuciones import Objetivo


@dataclass(frozen=True)
class Medidas:
    """Un indicador ausente se representa con None."""

    media_experimental: float | None
    media_teorica: float
    error_media_pct: float | None
    varianza_experimental: float | None
    varianza_teorica: float
    error_varianza_pct: float | None
    ks_d: float | None
    ks_p: float | None


def calcular_medidas(valores: ArrayLike, objetivo: Objetivo) -> Medidas:
    """Contrasta los valores aceptados con la distribución teórica."""
    valores = np.asarray(valores, dtype=float)
    media = error_media = varianza = error_varianza = ks_d = ks_p = None
    if valores.size:
        media = float(np.mean(valores))
        error_media = abs(media - objetivo.media) / objetivo.media * 100
        varianza = float(np.var(valores, ddof=0))
        error_varianza = abs(varianza - objetivo.varianza) / objetivo.varianza * 100
    if valores.size >= 2:
        prueba = kstest(valores, objetivo.acumulada, method="exact")
        ks_d, ks_p = float(prueba.statistic), float(prueba.pvalue)
    return Medidas(
        media, objetivo.media, error_media, varianza, objetivo.varianza, error_varianza, ks_d, ks_p
    )
