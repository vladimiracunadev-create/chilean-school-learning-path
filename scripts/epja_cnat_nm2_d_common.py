"""Ayudante de Ciencias Naturales EPJA Media N2, módulo 4 (student_content_epja_cnat_nm2_d*).

La forma de los ejercicios es la de hc_common. «{F}» en el enunciado se reemplaza por la ficha de la clase.
"""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. Los datos, tablas y descripciones necesarios están escritos en cada ejercicio; los casos y mediciones son de ejemplo. "
    "No se hacen experimentos en la clase: los procedimientos se describen y se analizan sus datos. No necesitas internet, calculadora ni instrumentos. "
    "Nunca mires el Sol directamente ni manipules fuego, químicos o electricidad de red. No escribas datos personales reales."
)

build = make_build(MATERIALS)

O13 = "EPJA-CNAT-NM2-OAD-13"
O14 = "EPJA-CNAT-NM2-OAD-14"
O15 = "EPJA-CNAT-NM2-OAD-15"
O16 = "EPJA-CNAT-NM2-OAD-16"


def K(oa, n, F, use, prior, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    """op = (consigna, ejemplo, criterios, errores, retroalimentación)."""
    stmt, example, crit, errors, feedback = op
    evidence = ["Producción escrita en el cuaderno que muestra lo siguiente: " + "; ".join(crit),
                "Explicación breve, escrita o dicha en voz alta, de cómo llegaste a tu respuesta"]
    build(oa, n, F, use=use, prior=prior, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes,
          T=T, ctx=ctx, sc=sc, op=(stmt, example, crit, evidence, errors, feedback), reinforce=rf, extend=ex_)
