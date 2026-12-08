"""Ciencias Naturales EPJA Básica N3, módulo 1 (OAD-01 a OAD-04): materiales y fábrica del registrador por desempeño."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Papel, lápiz y goma. Todo se resuelve con las fichas escritas de cada clase: casos y datos inventados «de ejemplo». No se hace ningún experimento "
             "ni se pide información personal. Para dudas de salud propias, consulta en tu centro de salud.")
build = make_build(MATERIALS)


def make_k(code, prior):
    """K(n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_) fijado al código del desempeño."""
    def K(n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
        op = (*op[:4], [m[0] for m in mistakes], op[4])
        build(code, n, F, use=use, prior=prior, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc, op=op, reinforce=rf, extend=ex_)
    return K
