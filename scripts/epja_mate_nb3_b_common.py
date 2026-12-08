"""Ayudas de Matemática EPJA Básica N3, módulo 2 (patrones y reglas). Datos inventados; todo en papel."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Papel, lápiz y goma. Todo se resuelve con lo escrito en la ficha; los precios, medidas y cifras son inventados. "
             "Las tablas y gráficos van descritos en el texto; una calculadora o planilla es opcional y no se necesita.")
build = make_build(MATERIALS)
PRIOR = ["Ya calculo vueltos, precios por varias unidades y repartos en situaciones diarias.",
         "Sé sumar, restar, multiplicar y dividir, también con algunos decimales."]


def Q(stem, ok, b1, b2, why):
    assert len({ok, b1, b2}) == 3, (stem, ok, b1, b2)
    return ("abc", stem, ok, b1, b2, why)


def N(stem, expr, why, unit=""):
    return ("=", stem, expr, why, unit)


def C(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    build(oa, n, F, use=use, prior=PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=op, reinforce=rf, extend=ex_)
