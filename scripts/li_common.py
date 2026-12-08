"""Ayudantes de los cuadernos de Lengua Indígena de 7.º y 8.º básico (LI07 OF, LI08 OF).

Regla central: ninguna palabra en lengua originaria se escribe a mano. Se obtiene con `voz()` o `cita()`,
que la copian de los diccionarios del repositorio (repertorios de los programas oficiales marcados como
dominio público). Si la palabra no está en el diccionario, la generación falla.
"""
from __future__ import annotations

import functools
import re
from pathlib import Path

from student_lessons import arith, ex, register  # noqa: F401

ROOT = Path(__file__).resolve().parents[1]
LENGUAS = {"mapuzugun": "mapuzugun", "quechua": "quechua", "rapa-nui": "rapa nui", "aymara": "aymara"}
ROW = re.compile(r"^\| \*\*(.+?)\*\* \| (.+?) \| (.+?) \| (.+?) \|$", re.M)

AVISO = (" Aviso: este cuaderno no ha sido revisado por hablantes, por educadoras o educadores tradicionales ni por "
         "ninguna comunidad indígena. Las comunidades, las personas y los textos de los ejercicios son inventados, "
         "salvo las palabras que citan su fuente.")
CONSULT = (" La lengua, los relatos y las prácticas de cada pueblo los enseñan la educadora o el educador tradicional "
           "y la comunidad: consúltales antes de dar por cerrado tu trabajo.")
FEEDBACK_ADD = " Si surge una duda cultural o lingüística, no resolverla desde la sala: consultar al educador/a tradicional o a la comunidad."
CUIDADO = " Criterio de cuidado: la respuesta no inventa lengua y no suplanta saberes comunitarios."


@functools.lru_cache(maxsize=None)
def diccionario(curso: int, lengua: str) -> tuple[tuple[str, str, str, str], ...]:
    """Filas (palabra, significado, unidad, página) del diccionario de 7.º u 8.º básico."""
    path = ROOT / "docs" / "diccionarios" / f"{curso}-basico" / f"{lengua}.md"
    return tuple(ROW.findall(path.read_text(encoding="utf-8")))


def voz(curso: int, lengua: str, palabra: str) -> tuple[str, str, str]:
    """(palabra, significado, página) tal como están en el diccionario; falla si no existe."""
    for word, meaning, _unit, page in diccionario(curso, lengua):
        if word == palabra:
            return word, meaning, page
    raise KeyError(f"«{palabra}» no está en el diccionario {curso}.º {lengua}")


def cita(curso: int, lengua: str, palabra: str) -> str:
    """Texto citable: la palabra, su significado y la fuente exacta."""
    word, meaning, page = voz(curso, lengua, palabra)
    return (f"«{word}» ({LENGUAS[lengua]}): «{meaning.rstrip('.')}» (Mineduc, Programa de Lengua Indígena "
            f"{curso}.º básico, {LENGUAS[lengua]}, pág. {page} del PDF)")


def T(statement, example, criteria, evidence, errors, feedback):
    return {"statement": statement + CONSULT, "example": example + CUIDADO, "criteria": criteria, "evidence": evidence,
            "errors": errors, "feedback": feedback + FEEDBACK_ADD}


def W(title, problem, steps, answer):
    return {"title": title, "problem": problem, "steps": steps, "answer": answer}


def M(wrong, why, fix):
    return {"wrong": wrong, "why": why, "fix": fix}


def L(oa, n, *, materials, use, prior, explain, vocab, worked, mistakes, R, C, A, Z, D, context, selfcheck, task,
      reinforce, extend):
    register(
        oa, n, materials=materials, use=use + AVISO, prior=prior, explain=explain, vocab=vocab, worked=worked,
        mistakes=mistakes, tiers={"recovery": R, "understand": C, "apply": A, "reason": Z, "challenge": D},
        context=context, selfcheck=selfcheck, open_task=task, reinforce=reinforce, extend=extend,
    )
