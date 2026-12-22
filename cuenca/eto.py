"""Unidad 3 · Evapotranspiración."""
from __future__ import annotations

import numpy as np

MJ_A_MM = 0.408  # 1 MJ m⁻² d⁻¹ equivale a 0,408 mm/día (FAO-56)


def radiacion_extraterrestre(latitud, dia_del_anio):
    """Ra en MJ m⁻² d⁻¹ (FAO-56, ecuaciones 21 a 25). La latitud sur es negativa.

    Reemplaza la búsqueda en tablas de la ficha 3.2.
    """
    j, f = np.asarray(dia_del_anio, float), np.radians(latitud)
    dr = 1 + 0.033 * np.cos(2 * np.pi * j / 365)
    d = 0.409 * np.sin(2 * np.pi * j / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(f) * np.tan(d), -1, 1))
    return 24 * 60 / np.pi * 0.0820 * dr * (ws * np.sin(f) * np.sin(d) + np.cos(f) * np.cos(d) * np.sin(ws))


def hargreaves(tmax, tmin, ra_mj):
    """Ficha 3.2. ETo en mm/día (FAO-56, ec. 52). ``ra_mj`` va en MJ m⁻² d⁻¹; aquí se convierte."""
    tx, tn = np.asarray(tmax, float), np.asarray(tmin, float)
    if np.any(tn > tx):
        raise ValueError("Tmín es mayor que Tmáx: revisa el dato.")
    return 0.0023 * ((tx + tn) / 2 + 17.8) * np.sqrt(tx - tn) * np.asarray(ra_mj, float) * MJ_A_MM
