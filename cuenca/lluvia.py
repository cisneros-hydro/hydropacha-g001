"""Unidad 2 · Precipitación."""
from __future__ import annotations

import numpy as np


def lamina_a_volumen(mm, area_km2):
    """Ficha 2.1. 1 mm sobre 1 km² son 1 000 m³."""
    return mm * area_km2 * 1000


def media_ponderada(lluvias, areas) -> float:
    """Ficha 2.2. Σ(Pi·Ai) / ΣAi. Las áreas pueden ir en km² o como fracción."""
    p, a = np.asarray(lluvias, float), np.asarray(areas, float)
    if np.isnan(p).any():
        raise ValueError("Hay una estación sin dato: quítala y vuelve a trazar los polígonos.")
    return float((p * a).sum() / a.sum())


def _dentro(x, y, v):
    """Punto dentro de polígono, por cruces de aristas."""
    r = np.zeros(x.shape, bool)
    for (x1, y1), (x2, y2) in zip(v, np.roll(v, -1, axis=0)):
        if y1 != y2:
            r ^= ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / (y2 - y1) + x1)
    return r


def thiessen(estaciones, divisoria, celdas: int = 600) -> np.ndarray:
    """Ficha 2.2. Fracción de la cuenca más cercana a cada estación.

    Divide la cuenca en una malla y asigna cada celda a su estación más próxima: equivale
    a trazar mediatrices. El error es de una décima de punto porcentual con 600 celdas por lado.
    """
    e, v = np.asarray(estaciones, float), np.asarray(divisoria, float)
    (x0, y0), (x1, y1) = v.min(0), v.max(0)
    x, y = np.meshgrid(x0 + (np.arange(celdas) + .5) * (x1 - x0) / celdas, y0 + (np.arange(celdas) + .5) * (y1 - y0) / celdas)
    ok = _dentro(x, y, v)
    cerca = ((x[ok][:, None] - e[:, 0]) ** 2 + (y[ok][:, None] - e[:, 1]) ** 2).argmin(1)
    return np.bincount(cerca, minlength=len(e)) / ok.sum()


def gradiente(altitudes, lluvias) -> dict:
    """Ficha 2.3. Recta lluvia-altitud. Sirve para ver el sesgo de una red baja, no para extrapolar lejos."""
    z, p = np.asarray(altitudes, float), np.asarray(lluvias, float)
    b, a = np.polyfit(z, p, 1)
    return {"mm_por_100_m": float(b * 100), "a": float(a), "b": float(b), "r": float(np.corrcoef(z, p)[0, 1])}


def cuenca_ejemplo() -> dict:
    """Cuenca ilustrativa de la ficha 2.2: divisoria, estaciones E1 a E4 y sus lluvias (mm). Coordenadas arbitrarias."""
    a = np.arange(120) / 120 * 2 * np.pi
    r = 1 + 0.18 * np.sin(2 * a + 0.6) + 0.08 * np.cos(3 * a - 0.4)
    return {"divisoria": np.c_[240 + 170 * r * np.cos(a), -(200 + 130 * r * np.sin(a))],
            "estaciones": np.array([(383.85, -239.87), (215.3, -220.75), (151.64, -178.2), (119.9, -117.26)]),
            "lluvias": np.array([520.0, 640.0, 780.0, 910.0])}
