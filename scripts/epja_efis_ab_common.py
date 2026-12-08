"""Ayudante de los cuadernos EPJA de Educación Física y Salud, OAD-01 a 08 (módulos student_content_epja_efis_a* y b*)."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Papel, lápiz y goma. Todo se resuelve en papel con fichas de ejemplo (personas ficticias); no necesitas hacer ejercicio. "
             "Si decides moverte, hazlo según tu condición y, si hay dudas o molestias, consulta en tu centro de salud.")
build = make_build(MATERIALS)


def K(oa, n, prior, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ext):
    build(oa, n, F, use=use, prior=prior, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes,
          T=T, ctx=ctx, sc=sc, op=op, reinforce=rf, extend=ext)
