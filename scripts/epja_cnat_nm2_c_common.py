"""Ayudante de los cuadernos de Ciencias Naturales, EPJA Educación Media Nivel 2, módulo 3, desempeños 09 a 12 (student_content_epja_cnat_nm2_c*).

Forma de los ejercicios (la de hc_common): ("ab", stem, correcta, incorrecta, why) · ("abc", stem, correcta, mala1, mala2, why) · ("=", q, expr, why[, unidad]).
«{F}» se reemplaza por la ficha de la clase. Todo dato, lugar y caso es de ejemplo e inventado; no se hace ningún experimento real.
"""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. No se hace ningún experimento, medición ni manipulación eléctrica: todo se resuelve con las fichas de ejemplo, "
    "cuyos lugares, cifras y precios son inventados para este cuaderno. No hace falta internet. Nunca abras ni repares enchufes, cables o tableros: "
    "ante una falla, pide apoyo a una persona instaladora autorizada."
)
build = make_build(MATERIALS)

OA = {n: f"EPJA-CNAT-NM2-OAD-{n:02d}" for n in (9, 10, 11, 12)}

PRIOR = [
    "Puedo contar situaciones del clima, el agua o la electricidad que he vivido en mi casa, trabajo o barrio.",
    "Leo tablas simples y comparo números con sus unidades.",
]


def _mix(items, seed):
    """Rota la posición de la respuesta correcta (A, B o C) de forma determinista y equilibrada."""
    out = []
    for i, it in enumerate(items):
        if it[0] == "abc":
            _, stem, good, b1, b2, why = it
            p = (i + seed) % 3
            opts = [b1, b2]
            opts.insert(p, good)
            out.append((f"{stem} A) {opts[0]} B) {opts[1]} C) {opts[2]}", f"{'ABC'[p]}) {good}", why))
        else:
            out.append(it)
    return out


def K(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_, prior=None):
    """op = (consigna, ejemplo de respuesta, criterios, evidencia, retroalimentación)."""
    stmt, example, crit, ev, fb = op
    seed = oa + n
    build(OA[oa], n, F, use=use, prior=prior or PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes,
          T=_mix(T, seed), ctx=_mix([ctx], seed + 1)[0], sc=sc,
          op=(stmt, example, crit, ev, [m[0] for m in mistakes], fb), reinforce=rf, extend=ex_)
