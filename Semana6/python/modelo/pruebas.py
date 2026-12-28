"""Pruebas de bondad de ajuste; estadísticos calculados explícitamente."""
from dataclasses import dataclass
import math
import numpy as np
from scipy.stats import chi2, kstwo

ALFA, K = 0.05, 10


def decision(p):
    return "Rechazar H0" if p < ALFA else "No rechazar H0"


def validar(u):
    u = np.asarray(u, dtype=float)
    if u.ndim != 1 or len(u) < 50 or not np.all(np.isfinite(u) & (u >= 0) & (u < 1)):
        raise ValueError("Se requieren al menos 50 valores finitos en [0,1).")
    return u


@dataclass
class ChiResultado:
    observadas: np.ndarray
    esperada: float
    aportes: np.ndarray
    estadistico: float
    gl: int
    p: float


@dataclass
class KSResultado:
    ordenados: np.ndarray
    d_mas: float
    d_menos: float
    d: float
    p: float
    p_aprox: float


def chi_cuadrado(u):
    u = validar(u)
    # Intervalos [j/10, (j+1)/10); 1 no pertenece al soporte LCG.
    indices = np.searchsorted(np.arange(1, K)/K, u, side="right")
    obs = np.bincount(indices, minlength=K)
    e = len(u)/K
    aportes = (obs-e)**2/e
    x = float(aportes.sum())
    return ChiResultado(obs, e, aportes, x, K-1, float(chi2.sf(x, K-1)))


def p_ks_aprox(n, d):
    """Cola asintótica con corrección de tamaño finito; común a Java."""
    if d <= 0:
        return 1.0
    z = (math.sqrt(n) + 0.12 + 0.11/math.sqrt(n))*d
    if z < 1.18:
        # Identidad de Jacobi: serie estable de la CDF para z pequeño.
        suma = 0.0
        for j in range(1, 1000):
            t = math.exp(-((2*j-1)**2)*math.pi**2/(8*z*z))
            suma += t
            if t < 1e-16:
                break
        p = 1 - math.sqrt(2*math.pi)/z*suma
    else:
        suma = 0.0
        for j in range(1, 1000):
            t = math.exp(-2*j*j*z*z)
            suma += t if j % 2 else -t
            if t < 1e-16:
                break
        p = 2*suma
    return max(0.0, min(1.0, p))


def kolmogorov_smirnov(u):
    x = np.sort(validar(u))
    n = len(x)
    i = np.arange(1, n+1, dtype=float)
    dp = float(np.max(i/n-x))
    dm = float(np.max(x-(i-1)/n))
    d = max(dp, dm)
    return KSResultado(x, dp, dm, d, float(kstwo.sf(d, n)), p_ks_aprox(n, d))
