"""Histogramas normalizados y curvas de densidad."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.colors import to_rgba
from matplotlib.figure import Figure
from numpy.typing import NDArray


COLOR_UNIFORME = "#18716d"
COLORES_EXPONENCIALES = ("#285991", "#18716d", "#b34d15")
COLOR_TEORICO = "#222d3a"


def configurar_backend(mostrar: bool) -> None:
    """Selecciona el backend de ventanas o el de renderizado sin pantalla."""
    plt.switch_backend("TkAgg" if mostrar else "Agg")


def crear_grafica(titulo: str, eje_x: str) -> tuple[Figure, Axes]:
    """Crea una figura con el formato compartido por los histogramas."""
    figura, ejes = plt.subplots(figsize=(8.4, 4.6), layout="constrained")
    ejes.set(title=titulo, xlabel=eje_x, ylabel="Densidad de probabilidad")
    ejes.set_axisbelow(True)
    ejes.grid(axis="y", color="#dce3eb", linewidth=0.7)
    ejes.spines[["top", "right"]].set_visible(False)
    return figura, ejes


def histograma_uniforme(muestra: NDArray[np.float64], ruta: Path) -> None:
    """Guarda el histograma uniforme junto con su densidad teórica."""
    figura, ejes = crear_grafica("Distribución uniforme U(0, 1)", "Valor uniforme u")
    ejes.hist(
        muestra, bins=25, range=(0, 1), density=True, color=COLOR_UNIFORME,
        edgecolor="white", linewidth=0.6, alpha=0.78, label="Muestra uniforme",
    )
    ejes.hlines(
        1, 0, 1, colors=COLOR_TEORICO, linestyles="--", linewidth=1.8,
        label="Densidad teórica",
    )
    ejes.set(xlim=(0, 1), ylim=(0, ejes.get_ylim()[1] * 1.14))
    ejes.legend(loc="upper right")
    figura.savefig(ruta, dpi=180)


def histograma_exponencial(muestra: NDArray[np.float64], tasa: float, ruta: Path) -> None:
    """Guarda el histograma exponencial con la curva teórica de la tasa."""
    figura, ejes = crear_grafica(f"Distribución exponencial con λ = {tasa:.1f}", "Valor exponencial x")
    maximo = float(muestra.max())
    puntos = np.linspace(0, maximo, 500)

    ejes.hist(
        muestra, bins=40, range=(0, maximo), density=True, color=COLORES_EXPONENCIALES[0],
        edgecolor="white", linewidth=0.6, alpha=0.78, label="Muestra transformada",
    )
    ejes.plot(
        puntos, tasa * np.exp(-tasa * puntos), color=COLOR_TEORICO,
        linestyle="--", linewidth=1.8, label="Densidad teórica",
    )
    ejes.set(xlim=(0, maximo), ylim=(0, None))
    ejes.legend(loc="upper right")
    figura.savefig(ruta, dpi=180)


def comparar_histogramas(muestras: dict[float, NDArray[np.float64]], ruta: Path) -> None:
    """Superpone los histogramas exponenciales con los mismos intervalos."""
    figura, ejes = crear_grafica("Efecto de λ en la distribución exponencial", "Valor exponencial x")
    maximo = max(float(muestra.max()) for muestra in muestras.values())
    intervalos = np.linspace(0, maximo, 61)

    for (tasa, muestra), color in zip(muestras.items(), COLORES_EXPONENCIALES, strict=True):
        ejes.hist(
            muestra, bins=intervalos, density=True, histtype="stepfilled",
            facecolor=to_rgba(color, 0.18), edgecolor=color, linewidth=1.6,
            label=f"λ = {tasa:.1f}",
        )

    ejes.set(xlim=(0, maximo), ylim=(0, None))
    ejes.legend(loc="upper right")
    figura.savefig(ruta, dpi=180)


def finalizar_graficas(mostrar: bool) -> None:
    """Abre las ventanas si se solicitaron y libera las figuras al terminar."""
    if mostrar:
        plt.show()
    plt.close("all")
