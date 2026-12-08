"""Ayudas de Matemática EPJA Media N2, módulo 1 (finanzas). Datos inventados; todo en papel."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Papel, lápiz y, si tienes, una calculadora común. Todo se resuelve con lo escrito en la ficha: tasas, montos y plazos son inventados "
             "para practicar y no describen ningún banco, fondo ni norma real. La planilla de cálculo se representa como una tabla de celdas en papel. "
             "No es asesoría financiera ni previsional.")
build = make_build(MATERIALS)
PRIOR = ["Sé sumar, restar, multiplicar y dividir con números grandes y con decimales.",
         "Conozco por mi experiencia los descuentos, los recargos y el pago en cuotas."]


def Q(stem, ok, b1, b2, why):
    assert len({ok, b1, b2}) == 3, (stem, ok, b1, b2)
    return ("abc", stem, ok, b1, b2, why)


def T2(stem, good, bad, why):
    assert good != bad
    return ("ab", stem, good, bad, why)


def N(stem, expr, why, unit=" pesos"):
    return ("=", stem, expr, why, unit)


def C(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    build(oa, n, F, use=use, prior=PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=op, reinforce=rf, extend=ex_)
