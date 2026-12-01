"""Religión (Fase D): cursos propios y optativos, a partir de los programas de las autoridades religiosas.

Todo sale de `sources/religion-programas.json`: por curso y credo, los objetivos (católica: un objetivo por OA del
programa, 6 clases; evangélica: un objetivo por unidad, una clase por tema oficial) con redacción propia, sus unidades,
referencias bíblicas y la dosificación clase a clase. Agregar un nivel es solo agregar datos a ese archivo y escribir
sus cuadernos (`student_content_rel*.py`): ver `docs/RELIGION_INVENTARIO.md`.

Religión NO entra en los niveles comunes: usa cursos `religion-<nivel>` (orden 21 a 32), cobertura `religion-optativa`
y códigos propios `REL-<CAT|EVA>-<1B..8B|1M..4M>-OAR-nn`. Así las cifras de los niveles comunes no cambian y cualquier
exportación puede excluirla con un solo filtro. El texto de la fuente es una paráfrasis del proyecto; no reproduce los
programas ni traducciones bíblicas.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = ROOT / "sources/religion-programas.json"
COVERAGE = "religion-optativa"
CODE_PREFIX = "REL-"
MIN_ORDER = 21
#: límites de clases por objetivo (las unidades evangélicas más largas superan las 7 clases del currículo regular)
MIN_CLASSES, MAX_CLASSES = 2, 16

#: etiqueta de nivel -> (curso, orden, nombre del nivel, continuidad)
LEVELS = {
    **{f"{n}B": (f"religion-{n}-basico", MIN_ORDER + n - 1, f"{n}.º básico") for n in range(1, 9)},
    **{f"{n}M": (f"religion-{n}-medio", MIN_ORDER + 7 + n, f"{n}.º medio") for n in range(1, 5)},
}
ORDERS = {order for _slug, order, _name in LEVELS.values()}
TAG_BY_COURSE = {name_slug.removeprefix("religion-"): tag for tag, (name_slug, _o, _n) in LEVELS.items()}

#: etapas de las 6 clases de cada OA católico (organización pedagógica del proyecto, no del programa)
STAGES_CAT = (
    ("Experiencia y preguntas de partida", "partir de una situación conocida y reunir lo que cada estudiante ya sabe"),
    ("Lo que dice la fuente", "escuchar el relato o la enseñanza que indica la clase y ubicar su referencia"),
    ("Comprensión y vocabulario", "explicar con palabras propias los términos y las ideas del relato"),
    ("Ejemplo aplicado a la vida", "reconocer la idea en una situación propia de la edad"),
    ("Diálogo y reflexión", "conversar con respeto por quien no comparte la creencia"),
    ("Cierre y autoevaluación", "reunir lo aprendido y revisar qué falta comprender"),
)

_SOURCE = json.loads(SOURCE_PATH.read_text(encoding="utf-8")) if SOURCE_PATH.exists() else {"cursos": {}, "programas": {}}
PROGRAMS = _SOURCE.get("programas", {})
VERIFIED_AT = _SOURCE.get("verified_at", "")
RIGHTS_NOTICE = _SOURCE.get("rights_notice", "")
LEGAL_FRAME = _SOURCE.get("marco_legal", "")
OAA = _SOURCE.get("oaa", {})


def objective_code(credo: str, tag: str, number: int) -> str:
    if credo not in ("CAT", "EVA") or tag not in LEVELS or not 0 <= number <= 99:
        raise ValueError(f"código de Religión inválido: {credo} {tag} {number}")
    return f"{CODE_PREFIX}{credo}-{tag}-OAR-{number:02d}"


def course_name(tag: str) -> str:
    return f"Religión (optativa) · {LEVELS[tag][2]}"


def guide_name(course_slug: str, subject_slug: str) -> str:
    """Nombre (sin extensión) de la guía de una asignatura en docs/religion/."""
    return f"{course_slug.removeprefix('religion-')}-{subject_slug}"


def _description(credo: str, item: dict) -> str:
    program = PROGRAMS[credo]["programa"]
    text = f"Según {program}: {item['descripcion'][0].lower()}{item['descripcion'][1:]}"
    if credo == "EVA":
        goals = "; ".join(goal[0].lower() + goal[1:] for goal in item["objetivos_unidad"])
        text += f" Objetivos de la unidad, resumidos por el proyecto: {goals}."
    return text


def _axis(credo: str, level: dict, item: dict) -> str:
    if credo == "EVA":
        return f"Unidad {item['numero']}: {item['titulo']}"
    units = [u for u in level["unidades"] if item["numero"] in u["oa"]]
    label = "Unidad" if len(units) == 1 else "Unidades"
    return f"{label} {' y '.join(str(u['numero']) for u in units)} del programa católico · OA {item['numero']}"


def _entries() -> dict[str, dict]:
    found: dict[str, dict] = {}
    for course, by_credo in _SOURCE.get("cursos", {}).items():
        tag = TAG_BY_COURSE[course]
        for credo, level in by_credo.items():
            for item in level["objetivos" if credo == "CAT" else "unidades"]:
                code = objective_code(credo, tag, item["numero"])
                if code in found:
                    raise ValueError(f"código repetido: {code}")
                count = len(item["clases"])
                if credo == "CAT" and count != len(STAGES_CAT):
                    raise ValueError(f"{code}: la secuencia católica tiene {len(STAGES_CAT)} clases, no {count}")
                if not MIN_CLASSES <= count <= MAX_CLASSES:
                    raise ValueError(f"{code}: {count} clases fuera de {MIN_CLASSES} a {MAX_CLASSES}")
                found[code] = {"credo": credo, "tag": tag, "level": level, "item": item, "count": count}
    return found


ENTRIES = _entries()


def class_count(code: str) -> int | None:
    entry = ENTRIES.get(code)
    return None if entry is None else entry["count"]


def phase_plan(code: str) -> list | None:
    """Fases del catálogo (None si el código no es de Religión)."""
    entry = ENTRIES.get(code)
    if entry is None:
        return None
    if entry["credo"] == "CAT":
        return list(STAGES_CAT)
    return [("Tema oficial de la unidad", clase["titulo"]) for clase in entry["item"]["clases"]]


def records() -> list[dict]:
    """Registros con la forma del snapshot curricular: uno por curso y credo."""
    found = []
    for course, by_credo in _SOURCE.get("cursos", {}).items():
        tag = TAG_BY_COURSE[course]
        course_slug, order, _name = LEVELS[tag]
        for credo, level in by_credo.items():
            program = PROGRAMS[credo]
            objectives = [
                {
                    "code": objective_code(credo, tag, item["numero"]),
                    "description": _description(credo, item),
                    "axis": _axis(credo, level, item),
                    "prioritized": False,
                    "url": program["url"],
                }
                for item in level["objetivos" if credo == "CAT" else "unidades"]
            ]
            found.append({
                "course": course_name(tag), "course_slug": course_slug, "course_order": order, "course_url": program["url"],
                "subject": program["nombre"], "subject_slug": program["subject_slug"], "subject_url": program["url"],
                "coverage": COVERAGE, "verified_at": VERIFIED_AT,
                "approach": "conocer lo que enseña la propia tradición con respeto por quien no la comparte, sin pedir declarar creencias",
                "evidence": "explicación oral, gráfica o escrita de lo que cuenta el relato o enseña la tradición",
                "objectives": objectives,
            })
    return sorted(found, key=lambda r: (r["course_order"], r["subject"]))


def _lower(text: str) -> str:
    return text[0].lower() + text[1:]


def _refs(clase: dict) -> str:
    return "; ".join(clase["referencias"])


def _plan_steps(stage: int, clase: dict) -> tuple[str, str, str, str, str]:
    """Inicio, modelado, práctica guiada, desempeño individual y cierre de una clase, según su etapa."""
    scene, question, refs, title = clase["escena"], clase["pregunta"], _refs(clase), clase["titulo"]
    idea = clase["idea"]
    if stage == 0:
        return (
            f"Cuenta o dibuja en la pizarra esta situación: {scene}. Cada estudiante dice qué observa; se aceptan respuestas orales, señaladas o dibujadas.",
            f"Piensa en voz alta ante la pregunta «{question}»: separa lo que se ve en la situación de lo que cada uno imagina y anota las ideas sin calificarlas.",
            f"En parejas, comentan otra parte de la misma situación («{title}») y eligen una pregunta que quieran responder durante la unidad.",
            f"Cada estudiante dibuja una escena propia o inventada relacionada con «{title}» y la explica con una oración; no necesita contar nada de su casa.",
            f"Cierra con la pregunta «{question}» y registra qué dudas quedan abiertas para la clase siguiente.",
        )
    if stage == 1:
        return (
            f"Presenta {refs} como el texto de la clase y anticipa que se contará con palabras sencillas lo que allí se narra o enseña.",
            f"Narra el contenido de {refs} con tres o cuatro dibujos y deja clara la fórmula de atribución: {idea}.",
            f"En grupos pequeños ordenan los dibujos del relato y responden: «{question}», señalando la tarjeta que lo muestra.",
            f"Cada estudiante vuelve a contar el relato o la enseñanza con sus palabras y dice de qué libro de la Biblia proviene.",
            f"Ticket: responde «{question}» nombrando una acción o idea que aparece en el relato.",
        )
    if stage == 2:
        return (
            f"Recupera el relato anterior y presenta las palabras de la clase con dibujos, a partir de esta situación: {scene}.",
            f"Explica cada palabra con un ejemplo y un contraejemplo, y relaciónalas con la idea: {idea}.",
            f"Parejas juegan a unir palabra y dibujo y justifican la unión; luego conversan «{question}».",
            f"Cada estudiante elige dos palabras de la clase y las usa en una oración sobre el relato ({refs}).",
            f"Ticket: dice con sus palabras qué significa una de las palabras trabajadas en «{title}».",
        )
    if stage == 3:
        return (
            f"Plantea la situación: {scene}. Pregunta qué está pasando antes de proponer soluciones.",
            f"Muestra cómo reconocer en la situación la idea de la clase ({idea}) y compara una acción que ayuda con una que no ayuda.",
            f"En parejas representan la situación, prueban dos respuestas y deciden cuál cuida mejor a las personas: «{question}».",
            f"Cada estudiante dibuja o escribe una acción posible para un caso parecido de la sala o del patio y explica por qué ayuda.",
            f"Ticket: nombra una acción concreta relacionada con «{title}» y a quién beneficia.",
        )
    if stage == 4:
        return (
            f"Acuerda reglas de diálogo (escuchar, esperar el turno, no reírse de nadie) y presenta: {scene}.",
            f"Modela cómo decir «en la fe católica se enseña que…» y «yo pienso que…», mostrando que ambas frases se escuchan con respeto. Idea de la clase: {idea}.",
            f"En ronda voluntaria conversan «{question}»; quien no quiera hablar puede dibujar o solo escuchar.",
            f"Cada estudiante registra una idea que escuchó y una forma respetuosa de responder, crea lo mismo o algo distinto.",
            f"Ticket: dibuja o dice un gesto de respeto que vio o practicó durante el diálogo sobre «{title}».",
        )
    return (
        f"Muestra dibujos de las clases del objetivo y recuerda con la situación final: {scene}.",
        f"Reconstruye en un esquema las ideas trabajadas ({idea}) y marca de qué relato viene cada una: {refs}.",
        f"Parejas se preguntan por turnos «{question}» y completan juntos lo que falte.",
        f"Cada estudiante completa su autoevaluación: lo que puede explicar, lo que necesita repasar y una acción de respeto que practicó.",
        f"Ticket: explica una idea de «{title}» y marca cómo se siente al explicarla (puedo, con ayuda, todavía no).",
    )


def _topic_steps(clase: dict) -> tuple[str, str, str, str, str]:
    """Clase evangélica: un tema oficial completo en una sola clase."""
    scene, question, refs, title = clase["escena"], clase["pregunta"], _refs(clase), clase["titulo"]
    idea = clase["idea"]
    return (
        f"Presenta la situación: {scene}. Cada estudiante comenta lo que observa antes de conocer el texto de la clase.",
        f"Cuenta con palabras sencillas lo que dicen {refs}, con apoyo de dibujos, y atribuye cada afirmación: {idea}.",
        f"En parejas ordenan o representan lo escuchado y responden «{question}», señalando de qué parte lo saben.",
        f"Cada estudiante explica con dibujo, voz o escritura qué cuenta o enseña el texto sobre «{title}»; no necesita decir si lo cree.",
        f"Ticket: responde «{question}» y comparte una duda; todas las respuestas respetuosas se escuchan.",
    )


def _lesson(entry: dict, index: int) -> dict:
    clase = entry["item"]["clases"][index]
    credo = entry["credo"]
    program = PROGRAMS[credo]["programa"]
    title, idea, refs = clase["titulo"], clase["idea"], _refs(clase)
    if credo == "CAT":
        opening, model, guided, independent, ticket = _plan_steps(index, clase)
        stage = STAGES_CAT[index][0].lower()
        purpose = f"Según {program}, avanzar en «{_lower(entry['item']['tema'])}» mediante la etapa de {stage}: {idea}."
    else:
        opening, model, guided, independent, ticket = _topic_steps(clase)
        goals = ", ".join(str(n) for n in clase.get("objetivos", []))
        purpose = f"Según {program}, trabajar el tema «{title}» (unidad {entry['item']['numero']}, objetivo {goals}): {idea}."
    return {
        "title": title,
        "purpose": purpose,
        "goal": f"Hoy voy a trabajar el tema «{title}» y a explicar con mis palabras lo que se cuenta o se enseña.",
        "opening": opening, "model": model, "guided": guided, "independent": independent, "ticket": ticket,
        "materials": f"Cuaderno, lápices de colores y tarjetas dibujadas sobre «{title}»; el docente narra {refs} con palabras sencillas. No requiere internet ni materiales comprados.",
        "support": f"Vuelve a narrar «{title}» con tres dibujos, anticipa las palabras difíciles y permite responder señalando, dibujando o de forma oral.",
        "extension": f"Compara lo trabajado en «{title}» con otro relato de la unidad y explica en qué se parecen y en qué se diferencian.",
        "evidence": f"Explicación individual (oral, dibujada o escrita) sobre «{title}» que distingue lo que cuenta el texto de la opinión propia.",
        "criteria": [
            f"cuenta con sus palabras al menos un hecho o una idea de «{title}»",
            "usa una frase que atribuye la enseñanza (el relato cuenta, en esta tradición se enseña)",
            "escucha y responde con respeto a quien piensa o cree distinto",
        ],
        "next_step": f"Si confunde el orden o el sentido de «{title}», vuelve a narrar con dibujos; si lo explica con claridad, avanza al tema siguiente.",
        "short_version": f"En 45 minutos conserva la situación inicial, la narración de {refs}, una conversación breve y el ticket de salida.",
        "home_task": f"Dibuja una escena de «{title}» y explícala a quien quieras; no necesitas contar nada personal ni de tu familia.",
        "complementary": [
            f"Ordenar tarjetas dibujadas sobre «{title}» y contar la secuencia.",
            "Elaborar un diccionario ilustrado con las palabras de la clase.",
        ],
        "difficulty_actions": [
            {"signal": f"No logra contar lo ocurrido en «{title}»", "action": "Dar dos dibujos en orden y pedir que complete el tercero.", "check": "Narra la secuencia señalando cada dibujo."},
            {"signal": "Se incomoda al hablar de creencias o de su familia", "action": "Cambiar a un personaje inventado y recordar que participar escuchando también vale.", "check": "Trabaja con el personaje sin exponer datos personales."},
        ],
        "specialist_coordination": "La clase de Religión es optativa: la conduce la persona docente autorizada para el credo, que acuerda con el establecimiento una actividad alternativa para quien no la curse; los apoyos de acceso no deciden contenidos de fe.",
    }


def build_sequence(code: str) -> dict | None:
    entry = ENTRIES.get(code)
    if entry is None:
        return None
    credo, item, level = entry["credo"], entry["item"], entry["level"]
    program = PROGRAMS[credo]
    lessons = [_lesson(entry, index) for index in range(entry["count"])]
    if credo == "CAT":
        units = [
            f"Unidad {u['numero']} del programa católico: «{u['titulo']}» (actitudes que la acompañan: "
            + "; ".join(f"OAA {n}, {OAA['CAT'][str(n)]}" for n in u["oaa"]) + f"; páginas {u['paginas']} del PDF impreso)"
            for u in level["unidades"] if item["numero"] in u["oa"]
        ]
        indicators = [f"{clase['titulo']}." for clase in (item["clases"][1], item["clases"][3], item["clases"][5])]
        origin = f"El OA {item['numero']} y su unidad son del programa; las seis etapas y los títulos de clase son organización pedagógica del proyecto."
    else:
        units = [f"Unidad {item['numero']} del programa evangélico: «{item['titulo']}» ({item['semanas']} semanas; páginas {item['paginas']} del PDF)"]
        indicators = [f"{goal}." for goal in item["objetivos_unidad"][:3]]
        notes = [f"{clase['titulo']}: {clase['nota']}" for clase in item["clases"] if clase.get("nota")]
        origin = "Los temas y su orden son del programa (una clase por tema); los títulos y objetivos están resumidos con redacción propia."
        if notes:
            units += [f"Nota sobre las referencias. {note}" for note in notes]
    previous = "lo que cada estudiante ya conoce por su experiencia"
    if item is not level["objetivos" if credo == "CAT" else "unidades"][0]:
        previous = "los objetivos anteriores de la asignatura y la experiencia de cada estudiante"
    return {
        "topic": item["tema"],
        "pedagogical_explanation": (
            f"{item['tema']} se trabaja según {program['programa']} en {entry['count']} clases. Todo se presenta como lo que cuenta el relato "
            "o enseña esa tradición, no como un hecho comprobado; no se pide declarar creencias y se respeta a quien no cree o cree distinto."
        ),
        "prerequisites": f"Retoma {previous}. No se exige haber participado antes en una comunidad religiosa.",
        "vocabulary": item["vocabulario"],
        "official_alignment": {
            "heading": "Alineación con el programa de la autoridad religiosa",
            "units": units,
            "unit_origin": origin,
            "indicators": indicators,
            "indicator_origin": "Focos resumidos por el proyecto a partir del programa; no son los indicadores de evaluación oficiales.",
            "source": program["url"],
            "source_label": f"Programa de {program['nombre']} (PDF publicado por la institución religiosa)",
        },
        "lessons": lessons,
    }
