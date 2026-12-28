"""Gráficas exportadas en PNG sin requerir una pantalla."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def guardar(ruta, semilla, chi, ks):
    ruta.mkdir(parents=True, exist_ok=True)
    n = len(ks.ordenados)
    ident = f"s{semilla}_n{n}"
    fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
    ax.bar(np.arange(10)/10, chi.observadas, width=0.098, align="edge",
           color="#3979B7", edgecolor="white", label="Frecuencia observada")
    ax.axhline(chi.esperada, color="#D65C32", linestyle="--", lw=2,
               label=f"Esperada = {chi.esperada:g}")
    ax.set(xlim=(0, 1), xticks=np.linspace(0, 1, 11), xlabel="Intervalo de U",
           ylabel="Frecuencia", title=f"Chi-cuadrado | semilla {semilla}, N={n:,}")
    ax.set_ylim(0, max(float(chi.esperada), float(chi.observadas.max()))*1.20)
    ax.legend(loc="upper right"); ax.grid(axis="y", alpha=.2)
    fig.savefig(ruta/f"chi_{ident}.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
    x = np.r_[0, ks.ordenados, 1]
    y = np.r_[0, np.arange(1, n+1)/n, 1]
    ax.step(x, y, where="post", color="#3979B7", label="ECDF", lw=1.5)
    ax.plot([0, 1], [0, 1], "--", color="#D65C32", label="F(x) = x", lw=1.5)
    dp = np.arange(1, n+1)/n-ks.ordenados
    dm = ks.ordenados-np.arange(n)/n
    i = int(np.argmax(dp if ks.d_mas >= ks.d_menos else dm))
    xi = ks.ordenados[i]
    fy = (i+1)/n if ks.d_mas >= ks.d_menos else i/n
    ax.vlines(xi, min(xi,fy), max(xi,fy), color="#222222", lw=3, label=f"D = {ks.d:.6f}")
    ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="Valor U", ylabel="Probabilidad acumulada",
           title=f"Kolmogorov-Smirnov | semilla {semilla}, N={n:,}")
    ax.legend(loc="lower right"); ax.grid(alpha=.2)
    fig.savefig(ruta/f"ks_{ident}.png", dpi=160); plt.close(fig)
