"""Ayudante de Educación Física y Salud EPJA Media N1 y N2, módulos 3 y 4 (OAD-09 a 16).

Ejercicios: (enunciado, correcta, mala1, mala2, por qué) = tres opciones; (pregunta, respuesta, por qué) = breve;
("=", pregunta, expresión, por qué, unidad) = calculada.
"""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Papel, lápiz y goma. Personas, lugares, horarios y fichas son de ejemplo (inventados). Todo se resuelve por escrito; "
             "no se exige hacer ejercicio. Si decides moverte, hazlo según tu condición y, si hay dudas o molestias, consulta en tu centro de salud.")
_build = make_build(MATERIALS)


def _item(x):
    return ("abc",) + tuple(x) if len(x) == 5 and x[0] != "=" else x


def maker(code, prior):
    def K(n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, reinforce, extend):
        _build(code, n, F, use=use, prior=prior, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes,
               T=[_item(x) for x in T], ctx=_item(ctx), sc=[_item(x) for x in sc], op=op, reinforce=reinforce, extend=extend)
    return K
