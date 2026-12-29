"""Algoritmo general de aceptación-rechazo de Von Neumann."""

from dataclasses import dataclass
from numbers import Integral, Real

import numpy as np
from numpy.typing import ArrayLike, NDArray

from .distribuciones import Densidad, Objetivo, Propuesta, Vector


@dataclass(frozen=True)
class Resultado:
    """Conserva cada par (X, U), su razón y la decisión correspondiente."""

    x: Vector
    u: Vector
    razon: Vector
    aceptado: NDArray[np.bool_]
    m: float

    @property
    def generados(self) -> int:
        return self.x.size

    @property
    def aceptados(self) -> int:
        return int(np.count_nonzero(self.aceptado))

    @property
    def rechazados(self) -> int:
        return int(np.count_nonzero(~self.aceptado))

    @property
    def eficiencia_experimental(self) -> float:
        return (self.aceptados / self.generados) * 100

    @property
    def eficiencia_teorica(self) -> float:
        return (1 / self.m) * 100


def _validar_m(m: float) -> None:
    if isinstance(m, bool) or not isinstance(m, Real) or not np.isfinite(m) or m < 1:
        raise ValueError("M debe ser un número real finito mayor o igual a 1.")


def clasificar(
    x: ArrayLike, u: ArrayLike, f: Densidad, g: Densidad, m: float
) -> Resultado:
    """Aplica U ≤ f(X)/(M g(X)) a pares ya generados."""
    _validar_m(m)
    x = np.asarray(x, dtype=float)
    u = np.asarray(u, dtype=float)
    if x.ndim != 1 or x.size == 0 or x.shape != u.shape:
        raise ValueError("X y U deben ser vectores no vacíos de igual longitud.")
    if not np.all(np.isfinite(x)) or not np.all((0 <= u) & (u <= 1)):
        raise ValueError("X debe ser finito y U debe estar en [0, 1].")

    densidad_objetivo = np.broadcast_to(f(x), x.shape)
    densidad_propuesta = np.broadcast_to(g(x), x.shape)
    if not np.all(np.isfinite(densidad_objetivo) & (densidad_objetivo >= 0)):
        raise ValueError("La densidad objetivo debe ser finita y no negativa.")
    if not np.all(np.isfinite(densidad_propuesta) & (densidad_propuesta > 0)):
        raise ValueError("La densidad propuesta debe ser finita y positiva en cada candidato.")

    with np.errstate(over="ignore", under="ignore"):
        envolvente = m * densidad_propuesta
    if not np.all(np.isfinite(envolvente) & (envolvente > 0)):
        raise ValueError("No se pudo representar M g(X) como un número finito positivo.")
    if np.any(densidad_objetivo > envolvente):
        raise ValueError("Envolvente inválida: se encontró un candidato con f(X) > M g(X).")

    razon = densidad_objetivo / envolvente
    aceptado = u <= razon
    resultado = Resultado(x, u, razon, aceptado, m)
    if resultado.aceptados + resultado.rechazados != resultado.generados:
        raise RuntimeError("Los aceptados y rechazados no suman el total generado.")
    return resultado


def simular(
    n: int, objetivo: Objetivo, propuesta: Propuesta, m: float, generador: np.random.Generator
) -> Resultado:
    """Genera exactamente n candidatos y n uniformes de aceptación."""
    if isinstance(n, bool) or not isinstance(n, Integral) or n <= 0:
        raise ValueError("N debe ser un entero positivo.")
    _validar_m(m)
    x = propuesta.generar(generador, n)
    u = generador.random(n)
    return clasificar(x, u, objetivo.densidad, propuesta.densidad, m)
