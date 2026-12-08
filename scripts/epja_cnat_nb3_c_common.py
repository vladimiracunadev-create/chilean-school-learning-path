"""Ayudante de los cuadernos de Ciencias Naturales, EPJA Educación Básica Nivel 3, módulo 3 (student_content_epja_cnat_nb3_c*).

Forma de los ejercicios (la de hc_common): ("abc", stem, correcta, mala1, mala2, why) · ("=", q, expr, why[, unidad]) · (q, a, why).
Todo dato de investigación es de ejemplo: no se manipulan sustancias ni se hacen experimentos reales.
"""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. No se hace ningún experimento ni medición real: todo se resuelve con las fichas, tablas y datos de ejemplo escritos en cada clase. "
    "No necesitas internet, calculadora científica ni materiales especiales. No abras aparatos, enchufes ni tableros eléctricos para este cuaderno."
)
build = make_build(MATERIALS)

PRIOR = ["Leo una tabla sencilla y comparo cantidades.", "Distingo entre lo que observo y lo que opino."]


def _mix(items, seed):
    """Rota la posición de la respuesta correcta de forma determinista."""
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


def K(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    """op = (consigna, ejemplo de respuesta, criterios, evidencia, retroalimentación)."""
    stmt, example, crit, ev, fb = op
    seed = oa + n
    build(f"EPJA-CNAT-NB3-OAD-{oa:02d}", n, F, use=use, prior=PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes,
          T=_mix(T, seed), ctx=_mix([ctx], seed + 1)[0], sc=sc,
          op=(stmt, example, crit, ev, [m[0] for m in mistakes], fb), reinforce=rf, extend=ex_)
