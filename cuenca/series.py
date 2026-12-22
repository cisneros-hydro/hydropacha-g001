"""Unidad 6 · Datos en el Perú (ficha 6.2). La guía G003 desarrolla el tema completo."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parent.parent / "datos"


def ejemplo_anual() -> pd.Series:
    """Serie anual FICTICIA de 20 años con tres problemas: atípico, faltante y salto."""
    return pd.read_csv(DATOS / "serie_ficticia_anual.csv", index_col="anio")["pp_mm"]


def control_minimo(anual: pd.Series, k: float = 3.0) -> dict:
    """Ficha 6.2. Faltantes, valores imposibles y atípicos (fuera de los cuartiles ± k·RIC)."""
    s = anual.dropna()
    q1, q3 = s.quantile([.25, .75])
    fuera = s[(s > q3 + k * (q3 - q1)) | (s < q1 - k * (q3 - q1))]
    return {"faltantes": [int(a) for a in anual.index[anual.isna()]], "negativos": [int(a) for a in s.index[s < 0]],
            "atipicos": {int(a): float(v) for a, v in fuera.items()}}


def total_anual(mensuales) -> float:
    """Ficha 6.2. Suma de doce meses. Con un mes vacío devuelve NaN: un faltante no es cero."""
    s = pd.Series(mensuales, dtype=float)
    if len(s) != 12:
        raise ValueError("Se esperan doce meses.")
    return float(s.sum(min_count=12))
