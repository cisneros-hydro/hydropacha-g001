"""Unidad 4 · Infiltración y escorrentía."""
from __future__ import annotations

import numpy as np


def retencion(cn):
    """Ficha 4.2. S = 25 400/CN − 254, en mm."""
    if np.any((np.asarray(cn) < 30) | (np.asarray(cn) > 100)):
        raise ValueError("CN va de 30 a 100.")
    return 25400 / np.asarray(cn, float) - 254


def escorrentia_cn(p_mm, cn):
    """Ficha 4.2. Escorrentía directa de una tormenta, en mm, con Ia = 0,2·S.

    Es un método de tormenta: no lo apliques a la lluvia del año.
    """
    p, s = np.asarray(p_mm, float), retencion(cn)
    return np.where(p > 0.2 * s, (p - 0.2 * s) ** 2 / (p + 0.8 * s), 0.0)[()]


def reparto(p_mm: float, cn: float) -> dict:
    """Ficha 4.2. Cómo se reparte la tormenta: abstracción inicial, infiltración y escorrentía."""
    ia, q = min(p_mm, 0.2 * float(retencion(cn))), float(escorrentia_cn(p_mm, cn))
    return {"abstraccion_inicial": ia, "infiltracion": p_mm - ia - q, "escorrentia": q}
