"""Gráficos de la guía. Cada función devuelve los ejes para que puedas ajustarlos o guardarlos."""
from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap

from . import balance as _bal
from . import escorrentia, eto, forma, lluvia, series

AZUL, VERDE, ROJO, GRIS, CLARO, OCRE = "#102B3A", "#167C80", "#B5452B", "#A7B3B0", "#AAD3D6", "#C99A2E"
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "set", "oct", "nov", "dic"]


def estilo() -> None:
    """Aplica el estilo de HydroPacha a los gráficos de la sesión."""
    plt.rcParams.update({"figure.figsize": (9, 3.8), "figure.dpi": 100, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": AZUL, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlesize": 11,
                         "axes.axisbelow": True, "grid.color": "#E3E7E5", "legend.frameon": False, "figure.constrained_layout.use": True})


def tiempo_concentracion(pendientes=(0.02, 0.05, 0.12), ejemplo=(5000, 0.05), ax=None):
    """Ficha 1.4."""
    ax = ax or plt.subplots(figsize=(7, 3.6))[1]
    x = np.linspace(50, 5000, 100)
    for s, c in zip(pendientes, (GRIS, VERDE, AZUL)):
        ax.plot(x, forma.kirpich(x, s), color=c, lw=2, label=f"S = {s:.2f}")
    t = forma.kirpich(*ejemplo); ax.plot(ejemplo[0], t, "o", color=ROJO); ax.annotate(f"{t:.1f} min", (ejemplo[0], t), xytext=(-8, 8), textcoords="offset points", ha="right", color=ROJO)
    ax.set(xlabel="Longitud del cauce (m)", ylabel="tc (min)", title="Kirpich"); ax.grid(); ax.legend()
    return ax


def thiessen(estaciones, divisoria, lluvias=None, ax=None):
    """Ficha 2.2. Zonas de influencia de cada estación."""
    ax = ax or plt.subplots(figsize=(6, 4.6))[1]
    e, v = np.asarray(estaciones, float), np.asarray(divisoria, float)
    (x0, y0), (x1, y1) = v.min(0), v.max(0)
    x, y = np.meshgrid(np.linspace(x0, x1, 500), np.linspace(y0, y1, 500))
    z = ((x[..., None] - e[:, 0]) ** 2 + (y[..., None] - e[:, 1]) ** 2).argmin(-1).astype(float); z[~lluvia._dentro(x, y, v)] = np.nan
    ax.pcolormesh(x, y, z, cmap=ListedColormap(["#DCEFE9", "#CFE4F2", "#F4E7CF", "#E7E0F0", "#F3D3CB", "#E3E7E5"][: len(e)]), shading="nearest", rasterized=True)
    ax.plot(*np.r_[v, v[:1]].T, color=AZUL, lw=2); ax.plot(*e.T, "o", color=ROJO)
    for i, (p, w) in enumerate(zip(e, lluvia.thiessen(e, v))):
        ax.annotate(f"E{i+1}" + (f" · {lluvias[i]:.0f} mm" if lluvias is not None else "") + f"\n{w:.0%}", p, xytext=(0, 8), textcoords="offset points", ha="center", fontsize=9)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Polígonos de Thiessen")
    return ax


def ciclo_ra(latitudes=(0, -13, -50), ax=None):
    """Unidad 3. Radiación extraterrestre durante el año."""
    ax = ax or plt.subplots(figsize=(7, 3.4))[1]
    d = np.arange(1, 366)
    for la, c in zip(latitudes, (GRIS, VERDE, AZUL)):
        ax.plot(d, eto.radiacion_extraterrestre(la, d), color=c, lw=2, label=f"latitud {la}°")
    ax.set_xticks(np.linspace(15, 350, 12), MESES); ax.set(ylabel="MJ m⁻² d⁻¹", title="Radiación extraterrestre Ra"); ax.grid(axis="y"); ax.legend()
    return ax


def curvas_cn(cns=(60, 75, 85), ejemplo=(50, 75), ax=None):
    """Ficha 4.2."""
    ax = ax or plt.subplots(figsize=(7, 3.8))[1]
    p = np.linspace(0, 150, 200)
    for cn, c in zip(cns, (GRIS, VERDE, AZUL)):
        ax.plot(p, escorrentia.escorrentia_cn(p, cn), color=c, lw=2, label=f"CN = {cn}")
    q = escorrentia.escorrentia_cn(*ejemplo); ax.plot(ejemplo[0], q, "o", color=ROJO); ax.annotate(f"{q:.1f} mm", (ejemplo[0], q), xytext=(8, -12), textcoords="offset points", color=ROJO)
    ax.set(xlabel="Lluvia de la tormenta (mm)", ylabel="Escorrentía directa (mm)", title="Número de curva"); ax.grid(); ax.legend()
    return ax


def balance(p, etr, q, ds=0.0, ax=None):
    """Fichas 5.1 y 5.2. Entradas y salidas en mm."""
    ax = ax or plt.subplots(figsize=(8, 2.2))[1]
    ax.barh("Entra", p, color=CLARO); ax.text(p / 2, 0, f"P {p:.0f}", ha="center", va="center"); x = 0
    for n, v, c in (("ETR", etr, "#E7D9B5"), ("Q", q, "#CFE4F2"), ("ΔS", ds, GRIS)):
        if v > 0:
            ax.barh("Sale", v, left=x, color=c); ax.text(x + v / 2, 1, f"{n} {v:.0f}", ha="center", va="center"); x += v
    b = _bal.balance(p, etr, q, ds)
    ax.axvline(p, color=ROJO, ls="--"); ax.invert_yaxis(); ax.set(xlabel="mm/año", title=f"Error de cierre: {b['error_mm']:+.1f} mm ({b['error_pct']:+.1f} %)")
    return ax


def serie(anual, ax=None):
    """Ficha 6.2. Serie anual: rojo, atípico; línea roja, año faltante."""
    ax = ax or plt.subplots()[1]
    c = series.control_minimo(anual)
    ax.bar(anual.index, anual, color=[ROJO if a in c["atipicos"] else CLARO for a in anual.index])
    for a in c["faltantes"]:
        ax.axvline(a, color=ROJO, ls=":")
    ax.set_xticks(anual.index[::3]); ax.set(ylabel="mm/año", title="Serie anual"); ax.grid(axis="y")
    return ax
