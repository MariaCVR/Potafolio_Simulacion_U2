"""Modelo matemático del generador congruencial lineal."""
import numpy as np
from hashlib import sha256

A, C, M = 1664525, 1013904223, 2**32
SEMILLA_INICIAL, N_INICIAL = 12345, 10_000
N_MIN, N_MAX = 50, 1_000_000


def generar(semilla: int, n: int):
    if not isinstance(semilla, int) or not 0 <= semilla < M:
        raise ValueError("La semilla debe ser un entero entre 0 y 2^32-1.")
    if not isinstance(n, int) or not N_MIN <= n <= N_MAX:
        raise ValueError(f"N debe estar entre {N_MIN} y {N_MAX}.")
    estados = np.empty(n, dtype=np.uint64)
    valores = np.empty(n, dtype=np.float64)
    x = semilla
    for i in range(n):
        x = (A*x + C) % M
        estados[i] = x
        valores[i] = x / M
    return estados, valores


def huella(estados):
    """SHA-256 de los estados como enteros de 8 bytes big-endian."""
    return sha256(estados.astype(">u8").tobytes()).hexdigest()


def estimar_pi(u):
    """Monte Carlo por pares consecutivos; usa N//2 puntos."""
    pares = u[:2*(len(u)//2)].reshape(-1, 2)
    dentro = np.count_nonzero(pares[:, 0]**2 + pares[:, 1]**2 <= 1)
    pi = 4.0 * dentro / len(pares)
    return pi, abs(pi - np.pi)
