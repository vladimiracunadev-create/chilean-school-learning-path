"""Ayudas del módulo 3 de Matemática EPJA Básica N3 (álgebra, prismas, cilindros y Pitágoras)."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Cuaderno o papel cuadriculado, lápiz, goma y, si se tiene, una regla. Todos los datos y medidas están escritos en la ficha de la clase y son de ejemplo. "
             "Las cuentas usan números amigables y se pueden hacer a mano.")
build = make_build(MATERIALS)


def K(oa, n, F, use, prior, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    """op = (consigna, ejemplo, criterios, evidencia, errores, retroalimentación)."""
    build(oa, n, F, use=use, prior=prior, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=op, reinforce=rf, extend=ex_)
