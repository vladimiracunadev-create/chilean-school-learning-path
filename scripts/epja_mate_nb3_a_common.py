"""Ayudas del módulo 1 de Matemática EPJA Básica N3 (enteros y racionales): formato, cálculo exacto y constructor de clases."""
from __future__ import annotations

import re
from fractions import Fraction

from hc_common import make_build

MATERIALS = ("Papel, lápiz y goma. Las rectas numéricas, tablas y pantallas de calculadora están descritas por escrito; "
             "los montos, temperaturas y alturas son datos inventados de ejemplo. No se necesita calculadora real.")
build = make_build(MATERIALS)
PRIOR = ["Ya manejo en la vida diaria saldos, deudas, subidas y bajadas de una cantidad.",
         "Sé sumar, restar, multiplicar y dividir números naturales."]

_TOKEN = re.compile(r"\{(-?\d+)/(\d+)\}|(\d+(?:\.\d+)?)")


def _num(x, decimal):
    x = Fraction(x)
    sign = "−" if x < 0 else ""
    x = abs(x)
    if x.denominator == 1:
        return sign + f"{x.numerator:,}".replace(",", ".")
    if not decimal:
        return f"{sign}{x.numerator}/{x.denominator}"
    s = f"{float(x):.6f}".rstrip("0")
    assert Fraction(s) == x, x
    return sign + s.replace(".", ",")


def _pretty(expr):
    def tok(m):
        if m.group(3):
            n = m.group(3)
            if "." in n:
                return n.removesuffix(".0").replace(".", ",")
            return f"{int(n):,}".replace(",", "§")
        a = int(m.group(1))
        return f"(−{-a}¦{m.group(2)})" if a < 0 else f"{a}¦{m.group(2)}"
    s = _TOKEN.sub(tok, expr.replace(" ", ""))
    s = re.sub(r"(?<=[\d)\]])([+\-*/])", lambda m: " " + {"+": "+", "-": "−", "*": "·", "/": ":"}[m.group(1)] + " ", s)
    return s.replace("-", "−").replace("¦", "/").replace("§", ".")


def value(expr):
    py = _TOKEN.sub(lambda m: f"F('{m.group(3)}')" if m.group(3) else f"F({m.group(1)},{m.group(2)})", expr)
    return eval(py.replace("[", "(").replace("]", ")"), {"F": Fraction})


def N(q, expr, why, unit="", money=False):
    """Ejercicio de respuesta calculada de forma exacta."""
    v = value(expr)
    ans = _num(v, "." in expr)
    if money:
        ans = ans.replace("−", "−$") if v < 0 else "$" + ans
    return (q, ans + unit, f"{why} Cálculo: {_pretty(expr)} = {_num(v, '.' in expr)}.")


def R(q, a, why):
    return (q, a, why)


def Q(stem, ok, b1, b2, why):
    assert len({ok, b1, b2}) == 3, (stem, ok, b1, b2)
    return ("abc", stem, ok, b1, b2, why)


def T2(stem, good, bad, why):
    assert good != bad
    return ("ab", stem, good, bad, why)


def C(oa, n, F, use, explain, vocab, worked, mistakes, T, ctx, sc, op, rf, ex_):
    build(oa, n, F, use=use, prior=PRIOR, explain=explain, vocab=vocab, worked=worked, mistakes=mistakes, T=T, ctx=ctx, sc=sc,
          op=op, reinforce=rf, extend=ex_)
