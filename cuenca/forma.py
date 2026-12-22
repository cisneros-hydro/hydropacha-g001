"""Unidad 1 · El agua en la cuenca (fichas 1.2 a 1.4)."""
from __future__ import annotations

import warnings

import numpy as np


def poligono(vertices) -> tuple[float, float]:
    """Ficha 1.2. Área y perímetro de una divisoria dada por sus vértices (x, y), en orden.

    Usa coordenadas proyectadas (por ejemplo UTM en km). Con grados el resultado no tiene sentido.
    """
    v = np.asarray(vertices, float)
    s = np.roll(v, -1, axis=0)
    area = abs((v[:, 0] * s[:, 1] - s[:, 0] * v[:, 1]).sum()) / 2
    return float(area), float(np.hypot(*(s - v).T).sum())


def compacidad(area_km2, perimetro_km):
    """Ficha 1.3. Kc = P / (2·√(π·A)). Nunca es menor que 1."""
    kc = perimetro_km / (2 * np.sqrt(np.pi * area_km2))
    if np.any(kc < 0.999):
        raise ValueError("Kc menor que 1 es imposible: revisa las unidades de área y perímetro.")
    return kc


def factor_forma(area_km2, longitud_km):
    """Ficha 1.3. Kf = A / L²."""
    return area_km2 / longitud_km**2


def kirpich(longitud_m, pendiente, area_ha=None):
    """Ficha 1.4. tc en minutos = 0,0195·L^0,77·S^−0,385, con L en metros y S en m/m.

    La fórmula viene de cuencas de unas 0,5 a 45 ha. Si das ``area_ha`` y la supera, avisa.
    """
    if np.any(np.asarray(pendiente) >= 1):
        raise ValueError("La pendiente va en m/m: 5 % se escribe 0.05.")
    if area_ha is not None and not 0.5 <= area_ha <= 45:
        warnings.warn("Kirpich se calibró con cuencas de 0,5 a 45 ha: aquí es una extrapolación.")
    return 0.0195 * np.asarray(longitud_m, float) ** 0.77 * np.asarray(pendiente, float) ** -0.385
