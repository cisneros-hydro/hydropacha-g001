"""cuenca: código de la guía HydroPacha G001, Introducción práctica a la hidrología.

Cada módulo corresponde a una unidad de la guía y cada función indica su ficha.
"""
from . import balance, escorrentia, eto, forma, graficos, lluvia, series

__version__ = "1.0.0"
__all__ = ["forma", "lluvia", "eto", "escorrentia", "balance", "series", "graficos"]
