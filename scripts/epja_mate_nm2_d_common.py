"""Ayudantes del módulo 4 de Matemática EPJA Media N2 (cuartiles, quintiles, diagramas de cajón e histogramas). Todo en papel; datos inventados."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = "Papel (ojalá cuadriculado), lápiz, goma y regla. Calculadora básica opcional. La planilla de cálculo es opcional: sus celdas y fórmulas se muestran escritas. Todos los datos son de ejemplo (inventados)."
build = make_build(MATERIALS)

PRIOR = ["Ya sé ordenar números de menor a mayor y calcular un promedio y un porcentaje sencillo.",
         "He visto tablas y gráficos en boletas, noticias o informes del trabajo."]


def K(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_, prior=None):
    """op = (consigna, ejemplo, criterios, evidencia, errores, retroalimentación)."""
    build(oa, n, F, use=use, prior=prior or PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=op, reinforce=rf, extend=ex_)
