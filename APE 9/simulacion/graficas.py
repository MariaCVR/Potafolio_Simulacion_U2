"""Figuras de la práctica y guardado en modo interactivo o sin escritorio."""

from pathlib import Path

import matplotlib
import numpy as np
from matplotlib.ticker import PercentFormatter

from .experimentos import Ejecucion, Ensayo

AZUL = "#24538A"
MORADO = "#773D8D"
VERDE = "#14835A"
ROJO = "#C7474E"
OSCURO = "#172C46"
ESTILO = {
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelcolor": OSCURO,
    "text.color": OSCURO,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#7890A9",
    "axes.axisbelow": True,
    "axes.grid": True,
    "grid.color": "#D9E2EB",
    "grid.linewidth": 0.6,
    "legend.frameon": False,
    "figure.titlesize": 16,
    "figure.titleweight": "bold",
    "savefig.dpi": 200,
}


def _histogramas(plt, ensayos: tuple[Ensayo, ...], color: str):
    objetivo = ensayos[0].objetivo
    figura, ejes = plt.subplots(1, len(ensayos), figsize=(13, 4), sharey=True, layout="constrained")
    figura.suptitle(f"Distribución {objetivo.nombre.lower()} · histograma de valores aceptados")
    intervalos = np.linspace(0, 1, 21)
    x = np.linspace(0, 1, 400)
    for eje, ensayo in zip(ejes, ensayos, strict=True):
        r = ensayo.resultado
        if r.aceptados:
            eje.hist(
                r.x[r.aceptado], bins=intervalos, density=True, color=color,
                alpha=0.65, edgecolor="white", linewidth=0.7, label="Valores aceptados"
            )
        else:
            eje.text(0.5, 0.5, "Sin valores aceptados", transform=eje.transAxes, ha="center")
        eje.plot(x, objetivo.densidad(x), color=OSCURO, linewidth=2, label=f"f(x) = {objetivo.formula}")
        eje.set(title=f"N = {r.generados:,} · Aceptados = {r.aceptados:,}".replace(",", " "),
                xlim=(0, 1), ylim=(0, None), xlabel="Valor X")
        eje.legend(loc="upper left")
    ejes[0].set_ylabel("Densidad de probabilidad")
    return figura


def _dispersion(plt, ensayos: tuple[Ensayo, ...], frontera: str):
    objetivo = ensayos[0].objetivo
    propuesta = ensayos[0].propuesta
    figura, ejes = plt.subplots(
        1, len(ensayos), figsize=(13, 4.8), sharex=True, sharey=True, layout="constrained"
    )
    figura.suptitle(f"Distribución {objetivo.nombre.lower()} · aceptación y rechazo")
    x = np.linspace(0, 1, 400)
    for eje, ensayo in zip(ejes, ensayos, strict=True):
        r = ensayo.resultado
        estilo_puntos = (
            {"s": 8, "alpha": 0.45} if r.generados <= 1000 else {"s": 4, "alpha": 0.25}
        )
        eje.scatter(r.x[r.aceptado], r.u[r.aceptado], color=VERDE, linewidths=0,
                    label="Aceptados", **estilo_puntos)
        eje.scatter(r.x[~r.aceptado], r.u[~r.aceptado], color=ROJO, linewidths=0,
                    label="Rechazados", **estilo_puntos)
        eje.plot(x, objetivo.densidad(x) / (r.m * propuesta.densidad(x)),
                 color=OSCURO, linewidth=1.8, label=frontera)
        eje.set(title=f"N = {r.generados:,}".replace(",", " "), xlim=(0, 1), ylim=(0, 1),
                aspect="equal", xlabel="Candidato X")
        eje.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncols=3,
                   handletextpad=0.3, columnspacing=0.9, fontsize=9, markerscale=1.7)
    ejes[0].set_ylabel("Uniforme U")
    return figura


def _eficiencias(plt, ejecucion: Ejecucion):
    figura, eje = plt.subplots(figsize=(9, 5), layout="constrained")
    figura.suptitle("Eficiencia con la propuesta uniforme")
    posiciones = np.arange(len(ejecucion.principal))
    for grupo, color, desplazamiento in (
        (ejecucion.principal, AZUL, -0.18),
        (ejecucion.complementaria, MORADO, 0.18),
    ):
        objetivo = grupo[0].objetivo
        teorica = grupo[0].resultado.eficiencia_teorica
        experimental = [e.resultado.eficiencia_experimental for e in grupo]
        barras = eje.bar(posiciones + desplazamiento, experimental, width=0.34, color=color,
                         label=f"Experimental · f(x) = {objetivo.formula}")
        eje.bar_label(barras, labels=[f"{valor:.2f}" for valor in experimental], padding=3, fontsize=9)
        eje.axhline(teorica, color=color, linestyle="--", linewidth=1.3, alpha=0.8,
                    label=f"Teórica · {teorica:.2f} %")
    eje.set_xticks(posiciones, [f"{e.resultado.generados:,}".replace(",", " ") for e in ejecucion.principal])
    eje.set(xlabel="Número de candidatos", ylabel="Eficiencia", ylim=(0, 65))
    eje.yaxis.set_major_formatter(PercentFormatter(100))
    eje.grid(axis="x", visible=False)
    eje.legend(ncols=2, loc="upper center")
    return figura


def _propuestas(plt, ensayos: tuple[Ensayo, ...]):
    figura, (tasas, envolventes) = plt.subplots(1, 2, figsize=(12, 5), layout="constrained")
    figura.suptitle("Influencia de la propuesta · N = 10 000 candidatos por propuesta")
    posiciones = np.arange(len(ensayos))
    for valores, desplazamiento, color, etiqueta in (
        ([e.resultado.eficiencia_experimental for e in ensayos], -0.18, AZUL, "Experimental"),
        ([e.resultado.eficiencia_teorica for e in ensayos], 0.18, "#9AB6D3", "Teórica"),
    ):
        barras = tasas.bar(posiciones + desplazamiento, valores, width=0.34, color=color, label=etiqueta)
        tasas.bar_label(barras, labels=[f"{v:.2f} %" for v in valores], padding=3, fontsize=9)
    tasas.set_xticks(posiciones, [e.propuesta.nombre for e in ensayos])
    tasas.set(title="Tasas de aceptación", ylabel="Eficiencia", ylim=(0, 100))
    tasas.yaxis.set_major_formatter(PercentFormatter(100))
    tasas.grid(axis="x", visible=False)
    tasas.legend(loc="upper left")

    x = np.linspace(0, 1, 400)
    objetivo = ensayos[0].objetivo
    envolventes.plot(x, objetivo.densidad(x), color=OSCURO, linewidth=2.6,
                      label=f"Objetivo f(x) = {objetivo.formula}")
    for ensayo, color in zip(ensayos, (AZUL, MORADO), strict=True):
        g = ensayo.propuesta.densidad(x)
        nombre = ensayo.propuesta.nombre
        envolventes.plot(x, g, color=color, linestyle=":", linewidth=2, label=f"g(x) · {nombre}")
        envolventes.plot(x, ensayo.resultado.m * g, color=color, linestyle="--", linewidth=2,
                          label=f"M g(x) · {nombre}")
    envolventes.set(title="Densidades y envolventes", xlim=(0, 1), ylim=(0, 2.65),
                     xlabel="Valor X", ylabel="Densidad")
    envolventes.legend(loc="upper left", fontsize=9)
    return figura


def generar_graficas(ejecucion: Ejecucion, salida: Path, mostrar: bool = False) -> None:
    """Guarda seis figuras PNG y abre ventanas si se solicita."""
    matplotlib.use("TkAgg" if mostrar else "Agg")
    from matplotlib import pyplot as plt

    salida.mkdir(parents=True, exist_ok=True)
    with plt.rc_context(ESTILO):
        figuras = (
            ("histograma_distribucion_principal", _histogramas(plt, ejecucion.principal, AZUL)),
            ("aceptados_rechazados_principal", _dispersion(plt, ejecucion.principal, "U = X")),
            ("histograma_distribucion_complementaria",
             _histogramas(plt, ejecucion.complementaria, MORADO)),
            ("aceptados_rechazados_complementaria",
             _dispersion(plt, ejecucion.complementaria, "U = X²")),
            ("comparacion_eficiencias", _eficiencias(plt, ejecucion)),
            ("comparacion_propuestas", _propuestas(plt, ejecucion.propuestas)),
        )
        try:
            for nombre, figura in figuras:
                figura.savefig(salida / f"{nombre}.png")
            if mostrar:
                plt.show()
        finally:
            for _, figura in figuras:
                plt.close(figura)
