"""Unidad 5 · Balance hídrico."""
from __future__ import annotations

SEGUNDOS_ANIO = 31_536_000  # 365 días


def caudal_a_lamina(q_m3s, area_km2, segundos: float = SEGUNDOS_ANIO):
    """Ficha 5.1. Caudal medio (m³/s) a lámina (mm) en el periodo indicado."""
    return q_m3s * segundos / (area_km2 * 1e6) * 1000


def lamina_a_caudal(mm, area_km2, segundos: float = SEGUNDOS_ANIO):
    """Operación inversa: lámina (mm) a caudal medio (m³/s)."""
    return mm / 1000 * area_km2 * 1e6 / segundos


def balance(p, etr, q, ds: float = 0.0) -> dict:
    """Fichas 5.1 y 5.2. Todos los términos en mm. Error de cierre y coeficiente de escorrentía."""
    e = p - etr - q - ds
    lectura = "sale más de lo que entra" if e < 0 else "entra más de lo que sale"
    return {"error_mm": e, "error_pct": 100 * e / p, "coef_escorrentia": q / p, "lectura": lectura}
