"""Ayudas de Matemática EPJA Media N2, módulo 2 (función exponencial). Datos inventados; todo en papel."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Papel, lápiz y goma. Una calculadora común ayuda, pero no es obligatoria: los valores difíciles vienen en la ficha. "
             "La planilla de cálculo se trabaja leyendo y escribiendo fórmulas de ejemplo en papel; los gráficos se reemplazan por tablas. "
             "Todos los datos son inventados.")
_build = make_build(MATERIALS)
PRIOR = ["Ya calculo porcentajes, aumentos y descuentos en compras o cuentas.",
         "Sé leer una tabla de datos y calcular potencias simples, como 2³ = 8."]


def Q(stem, ok, b1, b2, why):
    assert len({ok, b1, b2}) == 3, (stem, ok, b1, b2)
    return ("abc", stem, ok, b1, b2, why)


def D(stem, good, bad, why):
    assert good != bad
    return ("ab", stem, good, bad, why)


def N(q, expr, why, unit=""):
    return ("=", q, expr, why, unit)


def L(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    _build(oa, n, F, use=use, prior=PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx,
           sc=sc, op=op, reinforce=rf, extend=ex_)
