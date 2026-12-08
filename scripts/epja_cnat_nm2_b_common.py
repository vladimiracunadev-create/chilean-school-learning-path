"""Ayudante de los cuadernos de Ciencias Naturales EPJA Media N2, módulo 2 (student_content_epja_cnat_nm2_b*).

Forma de los ejercicios (la de hc_common): (q, a, why) · ("ab", ...) · ("abc", ...) · ("=", q, expr, why[, unidad]).
«{F}» en el enunciado se reemplaza por la ficha de la clase. No se hace ningún experimento real: todos los datos son de ejemplo.
"""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. No se hace ningún experimento ni se abre, huele, mezcla o aplica ningún producto químico: todo se resuelve leyendo "
    "las fichas, tablas y etiquetas de ejemplo de este cuaderno. No hace falta calculadora científica, internet ni materiales especiales."
)
build = make_build(MATERIALS)

PRIOR = [
    "Ya uso en mi casa o trabajo materiales y productos distintos, como sal, metales, plásticos o limpiadores.",
    "Leo tablas, etiquetas y cifras con unidades en situaciones de la vida diaria.",
]


def K(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    """op = (consigna, ejemplo de respuesta, criterios, evidencia, retroalimentación)."""
    stmt, example, crit, ev, fb = op
    worked = [(t, p.replace("{F}", F), st, a) for t, p, st, a in worked]
    build(oa, n, F, use=use, prior=PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=(stmt, example, crit, ev, [m[0] for m in mistakes], fb), reinforce=rf, extend=ex_)
