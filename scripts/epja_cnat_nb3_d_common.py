"""Ayudante de Ciencias Naturales EPJA Básica N3, módulo 4 (student_content_epja_cnat_nb3_d*).

«{F}» dentro del enunciado se reemplaza por la ficha de la clase. op = (consigna, ejemplo, criterios, errores, retroalimentación).
"""
from __future__ import annotations

from hc_common import make_build

build = make_build(
    "Lápiz, goma, regla y cuaderno. Todos los datos, tablas y descripciones están escritos en la clase y son de ejemplo. "
    "No necesitas internet, instrumentos ni experimentos: los procedimientos se describen y tú analizas lo que muestran. "
    "No escribas datos personales reales."
)

O13, O14, O15, O16 = (f"EPJA-CNAT-NB3-OAD-{n}" for n in (13, 14, 15, 16))


def K(prior, oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    stmt, example, crit, errors, feedback = op
    evidence = ["Respuesta escrita en el cuaderno que muestra: " + crit[0], "Explicación breve, escrita o en voz alta, de cómo llegaste a tu respuesta"]
    build(oa, n, F, use=use, prior=prior, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes,
          T=T, ctx=ctx, sc=sc, op=(stmt, example, crit, evidence, errors, feedback), reinforce=rf, extend=ex_)
