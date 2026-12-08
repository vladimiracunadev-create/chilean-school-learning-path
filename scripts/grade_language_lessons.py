"""Idiomas (Fase E): cursos propios y optativos de otros idiomas, empezando por Francés.

Todo sale de `sources/idiomas-programas.json`: por curso e idioma, las unidades del programa, sus módulos
(objetivo comunicativo, expresiones, gramática, pronunciación y cultura) y la dosificación clase a clase.
Agregar un nivel es agregar datos a ese archivo y escribir sus cuadernos (`student_content_fra*.py`);
agregar un idioma es sumar una entrada en `idiomas`: ver `docs/IDIOMAS_INVENTARIO.md`.

Los idiomas NO entran en los niveles comunes: usan cursos `idiomas-<nivel>` (orden 41 a 52), cobertura
`idiomas-optativo` y códigos `IDI-<FRA…>-<5B…4M>-OAM-nn` (nn = módulo dentro del curso).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = ROOT / "sources/idiomas-programas.json"
COVERAGE = "idiomas-optativo"
CODE_PREFIX = "IDI-"
MIN_ORDER, MAX_ORDER = 41, 52
MIN_CLASSES, MAX_CLASSES = 2, 10
AREA = "Idiomas (optativo)"

#: etiqueta de nivel -> (curso, orden, nombre del nivel)
LEVELS = {
    **{f"{n}B": (f"idiomas-{n}-basico", MIN_ORDER + n - 1, f"{n}.º básico") for n in range(1, 9)},
    **{f"{n}M": (f"idiomas-{n}-medio", MIN_ORDER + 7 + n, f"{n}.º medio") for n in range(1, 5)},
}
TAG_BY_LEVEL = {slug.removeprefix("idiomas-"): tag for tag, (slug, _o, _n) in LEVELS.items()}

_SOURCE = json.loads(SOURCE_PATH.read_text(encoding="utf-8")) if SOURCE_PATH.exists() else {"cursos": {}, "idiomas": {}}
LANGUAGES = _SOURCE.get("idiomas", {})
PLAN = _SOURCE.get("plan", {})
VERIFIED_AT = _SOURCE.get("verified_at", "")
RIGHTS_NOTICE = _SOURCE.get("rights_notice", "")


def is_order(order: int) -> bool:
    return MIN_ORDER <= order <= MAX_ORDER


def course_name(tag: str) -> str:
    return f"{AREA} · {LEVELS[tag][2]}"


def guide_name(course_slug: str, subject_slug: str) -> str:
    """Nombre (sin extensión) de la guía de un curso en docs/idiomas/."""
    return f"{course_slug.removeprefix('idiomas-')}-{subject_slug}"


def program_url(language: str, tag: str) -> str:
    data = LANGUAGES[language]
    return data.get("url_media", data["url"]) if tag.endswith("M") else data["url"]


def program_document(language: str, tag: str) -> str:
    data = LANGUAGES[language]
    return data.get("documento_media", data["documento"]) if tag.endswith("M") else data["documento"]


def _entries() -> dict[str, dict]:
    found: dict[str, dict] = {}
    for level, by_language in _SOURCE.get("cursos", {}).items():
        tag = TAG_BY_LEVEL[level]
        for language, course in by_language.items():
            number = 0
            for unit in course["unidades"]:
                for module in unit["modulos"]:
                    number += 1
                    code = f"{CODE_PREFIX}{LANGUAGES[language]['codigo']}-{tag}-OAM-{number:02d}"
                    count = len(module["clases"])
                    if not MIN_CLASSES <= count <= MAX_CLASSES:
                        raise ValueError(f"{code}: {count} clases fuera de {MIN_CLASSES} a {MAX_CLASSES}")
                    found[code] = {"language": language, "tag": tag, "unit": unit, "module": module, "count": count, "number": number}
    return found


ENTRIES = _entries()


def phase_plan(code: str) -> list | None:
    entry = ENTRIES.get(code)
    if entry is None:
        return None
    return [(clase["habilidad"], clase["foco"]) for clase in entry["module"]["clases"]]


def records() -> list[dict]:
    """Registros con la forma del snapshot curricular: uno por curso e idioma."""
    grouped: dict[tuple[str, str], list[str]] = {}
    for code, entry in ENTRIES.items():
        grouped.setdefault((entry["tag"], entry["language"]), []).append(code)
    found = []
    for (tag, language), codes in grouped.items():
        course_slug, order, _name = LEVELS[tag]
        data, url = LANGUAGES[language], program_url(language, tag)
        objectives = []
        for code in codes:
            entry = ENTRIES[code]
            unit, module = entry["unit"], entry["module"]
            objectives.append({
                "code": code,
                "description": f"Según {data['programa']}, trabajado con redacción propia: aprender a {module['objetivo']}.",
                "axis": f"Unidad {unit['numero']}: {unit['titulo']} · módulo {module['numero']}",
                "prioritized": False,
                "url": url,
            })
        found.append({
            "course": course_name(tag), "course_slug": course_slug, "course_order": order, "course_url": url,
            "subject": data["nombre"], "subject_slug": language, "subject_url": url,
            "coverage": COVERAGE, "verified_at": VERIFIED_AT,
            "approach": f"comunicar en {data['gentilicio']} con textos propios, apoyo en español y práctica sin audio obligatorio",
            "evidence": f"intercambio oral o escrito breve en {data['gentilicio']}",
            "objectives": objectives,
        })
    return sorted(found, key=lambda r: (r["course_order"], r["subject"]))


def _steps(skill: str, focus: str, phrases: str, gentilicio: str) -> tuple[str, str, str, str, str]:
    """Inicio, modelado, práctica guiada, desempeño individual y cierre según la habilidad principal."""
    if skill == "Comprensión auditiva":
        return (
            f"Antes de escuchar: muestra gestos o dibujos de la situación y pide predicciones en español sobre lo que se va a oír. Foco: {focus}.",
            f"Lee en voz alta, dos veces y con ritmo natural, un diálogo corto del cuaderno que use {phrases}; en la segunda lectura señala quién habla.",
            "Escuchan otra vez por partes: levantan tarjetas, señalan dibujos u ordenan las frases a medida que las reconocen.",
            "Con el cuaderno cerrado, cada estudiante escucha un mensaje nuevo con las mismas expresiones y marca o dibuja lo que entendió.",
            f"Dice en español qué entendió y repite en {gentilicio} una expresión que reconoció.",
        )
    if skill == "Comprensión lectora":
        return (
            f"Antes de leer: mira título, forma del texto y palabras parecidas al español, y formula una hipótesis. Foco: {focus}.",
            "Lee en voz alta el texto del cuaderno mientras la clase sigue con el dedo, para unir sonido y escritura.",
            f"En parejas subrayan las expresiones {phrases}, validan la hipótesis y ordenan la información.",
            "Cada estudiante responde las preguntas de lectura y cita la palabra o frase del texto que lo demuestra.",
            "Explica en español de qué trata el texto y copia una frase que lo pruebe.",
        )
    if skill == "Expresión oral":
        return (
            f"Recupera con un juego breve las expresiones {phrases}. Foco: {focus}.",
            f"Modela el intercambio completo: marca el grupo de sílabas, la sílaba final fuerte y la entonación del {gentilicio}; la clase repite en coro.",
            "En parejas ensayan el diálogo guiado, cambian los datos con personajes inventados y se corrigen con una sola observación amable.",
            "Cada pareja representa un intercambio sin leer todo; quien lo necesite usa tarjetas con dibujos.",
            f"Cada estudiante dice una réplica en {gentilicio} de forma comprensible.",
        )
    return (
        f"Presenta un modelo escrito y pregunta qué partes se pueden cambiar. Foco: {focus}.",
        f"Construye en la pizarra una frase con {phrases}, mostrando mayúsculas, apóstrofos y tildes.",
        "En parejas ordenan palabras y completan frases; comparan letra por letra con el modelo.",
        "Cada estudiante escribe su propio texto breve a partir del modelo y lo revisa con la lista de control.",
        "Entrega una frase correcta y señala una letra o tilde que revisó.",
    )


def _lesson(entry: dict, index: int) -> dict:
    module, unit = entry["module"], entry["unit"]
    clase = module["clases"][index]
    data = LANGUAGES[entry["language"]]
    gentilicio, title, skill, focus = data["gentilicio"], clase["titulo"], clase["habilidad"], clase["foco"]
    phrases = ", ".join(f"«{fr}»" for fr, _es in module["expresiones"][:3])
    opening, model, guided, independent, ticket = _steps(skill, focus, phrases, gentilicio)
    return {
        "title": title,
        "purpose": f"{skill}: {focus}. Pertenece al módulo «{module['titulo']}» de la unidad «{unit['titulo']}», donde se aprende a {module['objetivo']}.",
        "goal": f"Hoy voy a {focus}.",
        "opening": opening, "model": model, "guided": guided, "independent": independent, "ticket": ticket,
        "materials": "Cuaderno, lápiz y tarjetas hechas a mano. No requiere internet, audio grabado ni materiales comprados: la persona docente lee los textos en voz alta.",
        "support": "Entrega las expresiones con dibujo y traducción, permite responder señalando o en español primero, y repite la lectura más lento sin cortar los grupos de palabras.",
        "extension": f"Amplía el intercambio de «{title}» con una expresión de un módulo anterior y un dato nuevo del personaje.",
        "evidence": f"Respuesta individual (oral, señalada o escrita) en {gentilicio} sobre «{title}».",
        "criteria": [
            f"comprende o usa al menos dos expresiones del módulo «{module['titulo']}»",
            f"cumple la tarea de {skill.lower()} de la clase",
            "intenta pronunciar o escribir con atención y corrige después de una observación",
        ],
        "next_step": f"Si confunde las expresiones de «{title}», vuelve a presentarlas con gestos y dibujos; si las usa solo, avanza a la clase siguiente.",
        "short_version": "En 45 minutos conserva la anticipación, el modelo en voz alta, una práctica en parejas y el ticket de salida.",
        "home_task": f"Repite tres veces en voz alta las expresiones de «{title}» tapando primero la traducción y luego el francés. No necesitas internet.",
        "complementary": [
            f"Hacer tarjetas con dibujo por un lado y {gentilicio} por el otro.",
            "Inventar un diálogo de cuatro réplicas con dos personajes.",
        ],
        "difficulty_actions": [
            {"signal": "No se atreve a pronunciar en voz alta", "action": "Practicar en coro y luego en pareja, sin corregir delante del curso.", "check": "Dice una réplica corta a su pareja."},
            {"signal": "Lee el francés como si fuera español", "action": "Tapar la escritura, escuchar y repetir, y luego marcar las letras que no suenan.", "check": "Vuelve a leer la frase respetando las letras mudas."},
        ],
        "specialist_coordination": "La persona docente de francés conduce la clase; si el establecimiento no tiene una, una persona adulta con la pronunciación preparada puede acompañar sin presentarse como especialista.",
        "key_phrases": [list(pair) for pair in module["expresiones"]],
    }


def build_sequence(code: str) -> dict | None:
    entry = ENTRIES.get(code)
    if entry is None:
        return None
    module, unit, data = entry["module"], entry["unit"], LANGUAGES[entry["language"]]
    return {
        "topic": module["titulo"],
        "pedagogical_explanation": (
            f"El módulo enseña a {module['objetivo']} en {entry['count']} clases. Gramática en contexto: {module['gramatica']} "
            f"Pronunciación: {module['fonetica']} Cultura: {module['cultura']}"
        ),
        "prerequisites": ("No se exige haber estudiado francés antes." if entry["tag"] == "5B" else "Retoma lo aprendido en el curso anterior de francés.") if entry["number"] == 1 else "Retoma las expresiones de los módulos anteriores (aprendizaje en espiral).",
        "vocabulary": ", ".join(fr for fr, _es in module["expresiones"]),
        "official_alignment": {
            "heading": "Alineación con el programa de Francés del Mineduc (2002)",
            "units": [f"Unidad pedagógica {unit['numero']}: «{unit['titulo']}» ({unit['titulo_es']}), módulo {module['numero']}", data["advertencia"]],
            "unit_origin": "Las unidades, sus objetivos comunicativos y la cantidad de lecciones por módulo son del programa; los títulos, textos y actividades son redacción propia del proyecto.",
            "indicators": [f"{clase['habilidad']}: {clase['foco']}." for clase in module["clases"]],
            "indicator_origin": "Focos definidos por el proyecto a partir de las habilidades del programa; no son sus aprendizajes esperados literales.",
            "source": program_url(entry["language"], entry["tag"]),
            "source_label": program_document(entry["language"], entry["tag"]),
        },
        "lessons": [_lesson(entry, index) for index in range(entry["count"])],
    }
