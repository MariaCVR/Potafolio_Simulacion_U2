"""Densidades, funciones acumuladas y generadores de las propuestas."""

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike, NDArray

Vector = NDArray[np.float64]
Densidad = Callable[[ArrayLike], Vector]


def densidad_principal(x: ArrayLike) -> Vector:
    """Densidad 2x en el intervalo unitario."""
    x = np.asarray(x, dtype=float)
    return np.where((0 <= x) & (x <= 1), 2 * np.clip(x, 0, 1), 0.0)


def densidad_complementaria(x: ArrayLike) -> Vector:
    """Densidad 3x² en el intervalo unitario."""
    x = np.asarray(x, dtype=float)
    return np.where((0 <= x) & (x <= 1), 3 * np.clip(x, 0, 1) ** 2, 0.0)


def acumulada_principal(x: ArrayLike) -> Vector:
    """Acumulada x² en [0, 1], extendida por 0 y 1."""
    return np.clip(np.asarray(x, dtype=float), 0, 1) ** 2


def acumulada_complementaria(x: ArrayLike) -> Vector:
    """Acumulada x³ en [0, 1], extendida por 0 y 1."""
    return np.clip(np.asarray(x, dtype=float), 0, 1) ** 3


def densidad_uniforme(x: ArrayLike) -> Vector:
    """Densidad uniforme en [0, 1]."""
    x = np.asarray(x, dtype=float)
    return np.where((0 <= x) & (x <= 1), 1.0, 0.0)


def densidad_alternativa(x: ArrayLike) -> Vector:
    """Densidad 0,5 + x en el intervalo unitario."""
    x = np.asarray(x, dtype=float)
    return np.where((0 <= x) & (x <= 1), 0.5 + np.clip(x, 0, 1), 0.0)


def acumulada_alternativa(x: ArrayLike) -> Vector:
    """Acumulada (x + x²)/2 en [0, 1], extendida por 0 y 1."""
    x = np.clip(np.asarray(x, dtype=float), 0, 1)
    return (x + x**2) / 2


def inversa_alternativa(v: ArrayLike) -> Vector:
    """Transformada inversa de la propuesta 0,5 + x."""
    v = np.asarray(v, dtype=float)
    return (np.sqrt(1 + 8 * v) - 1) / 2


def generar_uniforme(generador: np.random.Generator, n: int) -> Vector:
    """Genera n candidatos uniformes en [0, 1)."""
    return generador.random(n)


def generar_alternativa(generador: np.random.Generator, n: int) -> Vector:
    """Genera n candidatos mediante la inversa aplicada a uniformes V."""
    return inversa_alternativa(generador.random(n))


@dataclass(frozen=True)
class Objetivo:
    """Densidad que deben seguir los valores aceptados."""

    nombre: str
    formula: str
    densidad: Densidad
    acumulada: Densidad
    media: float
    varianza: float


@dataclass(frozen=True)
class Propuesta:
    """Densidad y mecanismo de generación de candidatos."""

    nombre: str
    formula: str
    densidad: Densidad
    generar: Callable[[np.random.Generator, int], Vector]


PRINCIPAL = Objetivo("Principal", "2x", densidad_principal, acumulada_principal, 2 / 3, 1 / 18)
COMPLEMENTARIA = Objetivo(
    "Complementaria", "3x²", densidad_complementaria, acumulada_complementaria, 3 / 4, 3 / 80
)
UNIFORME = Propuesta("Uniforme", "1", densidad_uniforme, generar_uniforme)
ALTERNATIVA = Propuesta("Alternativa", "0.5 + x", densidad_alternativa, generar_alternativa)
