"""Ayudas del módulo 3 de Matemática EPJA Media N2 (vistas de objetos 3D, circunferencia, cilindros y geometría analítica)."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = ("Papel cuadriculado o una hoja con cuadrados dibujados a mano, lápiz, goma y, si se tiene, una regla y una caja o un envase vacío para mirar. "
             "Todos los datos y medidas están escritos en la ficha de la clase y son de ejemplo. No se necesita calculadora.")
build = make_build(MATERIALS)

PRIOR = ["Ya sé calcular perímetros y áreas de rectángulos y reconozco círculos, cajas y tarros de uso diario.",
         "Sé ubicar un dato en una tabla y hacer cuentas a mano con números amigables."]


def K(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_, prior=None):
    """op = (consigna, ejemplo, criterios, evidencia, errores, retroalimentación)."""
    build(oa, n, F, use=use, prior=prior or PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=op, reinforce=rf, extend=ex_)
