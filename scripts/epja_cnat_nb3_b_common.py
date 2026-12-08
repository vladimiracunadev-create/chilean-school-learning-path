"""Ayudante de los cuadernos de Ciencias Naturales EPJA Básica N3, módulo 2 (student_content_epja_cnat_nb3_b*).

Forma de los ejercicios: la de hc_common. «{F}» se reemplaza por la ficha de la clase.
"""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. No se hace ningún experimento ni medición sobre personas: todo se resuelve con los datos, tablas y textos de ejemplo "
    "escritos en cada ficha, inventados para este cuaderno. No hace falta calculadora, microscopio ni internet. "
    "Los temas de salud son información general, no una indicación para tu caso: ante dudas, consulta en tu centro de salud."
)
build = make_build(MATERIALS)
EV = "un registro en el cuaderno con los datos usados, la explicación y lo que quieres repasar"


def K(oa, n, F, use, prior, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    """op = (consigna, ejemplo de respuesta, criterios, errores, retroalimentación)."""
    stmt, example, crit, err, fb = op
    build(oa, n, F, use=use, prior=prior, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=(stmt, example, crit, EV, err, fb), reinforce=rf, extend=ex_)
