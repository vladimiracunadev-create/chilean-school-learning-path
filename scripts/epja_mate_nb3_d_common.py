"""Ayudante del módulo 4 de Matemática EPJA Básica N3 (razones, porcentajes y probabilidad). Todo en papel; datos inventados."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = "Papel, lápiz y goma. Los datos de cada ficha son de ejemplo (inventados). Los experimentos se leen como registros escritos; si quieres repetirlos, basta una moneda o papelitos, sin apuestas. La calculadora es opcional."
build = make_build(MATERIALS)

PRIOR = ["Ya sé operar con números naturales, fracciones y decimales sencillos.", "He visto descuentos, tablas y registros en boletas, avisos o en el trabajo."]


def K(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    """op = (consigna, ejemplo, criterios, evidencia, errores, retroalimentación)."""
    build(oa, n, F, use=use, prior=PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=op, reinforce=rf, extend=ex_)
