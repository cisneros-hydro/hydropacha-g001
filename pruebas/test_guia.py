"""Cada prueba reproduce una cifra impresa en la guía G001 (tolerancia: el redondeo publicado)."""
import numpy as np
import pytest
from pytest import approx

from cuenca import balance as b, escorrentia as q, eto, forma as f, lluvia as l, series


def test_1_2_poligono():
    assert f.poligono([(0, 0), (4, 0), (4, 3), (0, 3)]) == (12, 14)


def test_1_3_forma():
    assert f.compacidad(100, 50) == approx(1.41, abs=.005) and f.factor_forma(100, 15) == approx(.44, abs=.005)
    r = np.sqrt(100 / np.pi)
    assert f.compacidad(100, 2 * np.pi * r) == approx(1)
    with pytest.raises(ValueError):
        f.compacidad(100, 20)


def test_1_4_kirpich():
    assert f.kirpich(5000, .05) == approx(43.6, abs=.05)
    assert f.kirpich(1000, .1) / f.kirpich(1000, .05) == approx(.77, abs=.005)
    with pytest.warns(UserWarning):
        f.kirpich(5000, .05, area_ha=25000)
    with pytest.raises(ValueError):
        f.kirpich(5000, 5)


def test_2_1_volumen():
    assert l.lamina_a_volumen(25, 2) == 50000


def test_2_2_thiessen():
    c = l.cuenca_ejemplo()
    w = l.thiessen(c["estaciones"], c["divisoria"])
    assert w == approx([.30, .35, .20, .15], abs=.005) and w.sum() == approx(1)
    assert l.media_ponderada(c["lluvias"], [.30, .35, .20, .15]) == approx(672.5) and c["lluvias"].mean() == 712.5
    assert l.thiessen([(.25, .5), (.75, .5)], [(0, 0), (1, 0), (1, 1), (0, 1)]) == approx([.5, .5])


def test_2_3_gradiente():
    assert l.gradiente([2500, 3000, 3500], [500, 600, 700])["mm_por_100_m"] == approx(20)


def test_3_ra_fao56():
    # FAO-56, ejemplo 8: 20° S, 3 de setiembre (día 246), Ra = 32,2 MJ m⁻² d⁻¹
    assert eto.radiacion_extraterrestre(-20, 246) == approx(32.2, abs=.05)


def test_3_2_hargreaves():
    assert eto.hargreaves(21, 6, 38) == approx(4.3, abs=.05)
    assert eto.hargreaves(18, 2, 15 / eto.MJ_A_MM) == approx(3.8, abs=.05)
    with pytest.raises(ValueError):
        eto.hargreaves(5, 6, 38)


def test_4_2_numero_de_curva():
    assert q.retencion(75) == approx(84.67, abs=.005)
    r = q.reparto(50, 75)
    assert [round(v, 1) for v in r.values()] == [16.9, 23.8, 9.3] and sum(r.values()) == approx(50)
    assert q.escorrentia_cn(15, 75) == 0


def test_5_balance():
    lam = b.caudal_a_lamina(2, 250)
    r = b.balance(720, 460, lam)
    assert lam == approx(252.3, abs=.05) and r["error_mm"] == approx(7.7, abs=.05) and r["error_pct"] == approx(1.1, abs=.05)
    assert r["coef_escorrentia"] == approx(.35, abs=.005) and b.balance(800, 500, 330)["error_pct"] == approx(-3.75)
    assert b.caudal_a_lamina(1, 100) == approx(315, abs=.5) and b.lamina_a_caudal(lam, 250) == approx(2)


def test_5_3_pampas():
    lam = b.caudal_a_lamina(152.2, 23236.37)
    assert lam == approx(207, abs=.5) and 2 * lam == approx(413, abs=.5) and lam / 375 == approx(.55, abs=.005)


def test_6_2_control():
    c = series.control_minimo(series.ejemplo_anual())
    assert c == {"faltantes": [2008], "negativos": [], "atipicos": {2012: 1420.0}}
    assert np.isnan(series.total_anual([100] * 11 + [None])) and series.total_anual([10] * 12) == 120


def test_ejercicios():
    assert f.compacidad(180, 72) == approx(1.51, abs=.005) and f.factor_forma(180, 22) == approx(.37, abs=.005)
    assert f.kirpich(2400, .12) == approx(17.7, abs=.05)
    assert l.media_ponderada([450, 600, 820], [.5, .3, .2]) == approx(569)
    assert q.escorrentia_cn(65, 82) == approx(26.5, abs=.05) and b.caudal_a_lamina(.85, 120) == approx(223, abs=.5)
