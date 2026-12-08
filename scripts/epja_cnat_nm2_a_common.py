"""Ayudante común de Ciencias Naturales EPJA Media N2, módulo 1 (OAD-01 a OAD-04)."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Papel, lápiz y goma. Todo se resuelve con los datos de ejemplo escritos en la ficha de la clase: no se hace ningún experimento ni se necesitan "
             "muestras, internet o materiales especiales. Las fichas son inventadas para practicar y no sirven para diagnosticar ni decidir tratamientos: "
             "las dudas de salud se consultan en un centro de salud.")
build = make_build(MATERIALS)


def make_k(code, prior):
    def K(n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
        if len(op) == 5:
            op = (*op[:4], [m[0] for m in mistakes], op[4])
        build(code, n, F, use=use, prior=prior, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc, op=op, reinforce=rf, extend=ex_)
    return K
