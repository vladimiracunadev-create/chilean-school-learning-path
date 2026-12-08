"""Diccionarios de lenguas originarias, copiados de los programas de estudio con licencia reutilizable.

Datos: scripts/dict_data_originarias.json. Cada entrada es texto de un programa del Mineduc, con su página.
Nunca se agregan palabras, significados ni pronunciaciones que no estén en la fuente.
"""
from __future__ import annotations

import json
import unicodedata
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "dict_data_originarias.json"

LANGUAGES = {
    "mapuzugun": ("Mapuzugun", "Pueblo Mapuche"),
    "aymara": ("Aymara", "Pueblo Aymara"),
    "quechua": ("Quechua", "Pueblo Quechua"),
    "rapa-nui": ("Rapa nui", "Pueblo Rapa Nui"),
    "kunza": ("Kunza (ckunsa)", "Pueblo Lickanantay"),
    "kawesqar": ("Kawésqar", "Pueblo Kawésqar"),
    "yagan": ("Yagán", "Pueblo Yagán"),
}
LEVEL_NAMES = {f"{n}-basico": f"{n}.º básico" for n in range(1, 9)}
SPELLING = {
    "aymara": "El programa declara el «Grafemario unificado de la lengua aymara».",
    "quechua": "El programa declara la variante usada en la zona de Ollagüe y el grafemario aprobado en 2008 por el Consejo Lingüístico Quechua.",
}
DEFAULT_SPELLING = ("Se copia la escritura tal como aparece en el programa; este proyecto no la unifica "
                    "ni la convierte a otro grafemario. Puede variar según el territorio y entre programas.")
LI_MAPUZUGUN = "El programa declara el grafemario azümchefe."


def fold(text: str) -> str:
    text = unicodedata.normalize("NFD", text.lower().replace("ñ", "n~"))
    return "".join(c for c in text if c.isalnum() or c in " ~")


def esc(text: str) -> str:
    return text.replace("|", "\\|")


def load() -> list[dict]:
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))["diccionarios"]


def merged(entries: list[list]) -> list[tuple[str, str, str, str]]:
    """Une las filas idénticas (misma palabra y significado) y junta sus unidades y páginas."""
    groups: dict[tuple[str, str], list] = {}
    for word, meaning, unit, page in entries:
        key = (word.strip().lower(), meaning.strip().rstrip(".").lower())
        item = groups.setdefault(key, [word, meaning, set(), set()])
        item[2].add(unit)
        item[3].add(page)
    out = [(w, m, ", ".join(str(u) for u in sorted(units) if u) or "-", ", ".join(str(p) for p in sorted(pages)))
           for w, m, units, pages in groups.values()]
    return sorted(out, key=lambda r: (fold(r[0]), fold(r[1])))


def license_text(item: dict) -> str:
    if item["licencia"] == "CC BY-NC-SA":
        return ("La ficha oficial del programa indica **CC BY-NC-SA** (no dice la versión): se puede compartir y adaptar "
                "citando al Ministerio de Educación, sin fines comerciales y con la misma licencia. "
                "**Este diccionario se publica con esa misma licencia**, no con la general del proyecto.")
    return ("La ficha oficial del programa lo marca como **Dominio público**. Se cita igualmente al Ministerio de Educación "
            "como autor. No se comprobó la situación de los textos de terceros que el programa pueda haber usado.")


def render(item: dict) -> str:
    language, people = LANGUAGES[item["lengua"]]
    level = LEVEL_NAMES[item["nivel"]]
    rows = merged(item["entradas"])
    spelling = SPELLING.get(item["lengua"], DEFAULT_SPELLING)
    if item["lengua"] == "mapuzugun" and item["nivel"] in ("7-basico", "8-basico"):
        spelling = LI_MAPUZUGUN
    lines = [
        f"# Diccionario de {language.lower()} · {level}", "",
        "[Volver a los diccionarios](../README.md) · [Fuentes y licencias](../../LENGUAS_ORIGINARIAS_FUENTES.md)", "",
        f"**{len(rows)} entradas** copiadas de los repertorios lingüísticos del programa oficial de {level} ({people}).", "",
        "> **Sin revisión de hablantes:** nadie del pueblo ni una persona especialista en la lengua ha revisado este diccionario. "
        "El cotejo contra el programa lo hizo una IA. Ante cualquier duda manda lo que diga la educadora o el educador tradicional "
        "y la comunidad.", "",
        f"- **Fuente:** Ministerio de Educación de Chile, [{item['titulo']}]({item['ficha']}) ([PDF]({item['pdf']})).",
        f"- **Licencia:** {license_text(item)}",
        f"- **Escritura:** {spelling}",
        "- **Qué no trae:** categoría gramatical, pronunciación ni oraciones de ejemplo, porque estas listas no las entregan. "
        "No se agregaron. Las posibles erratas de la fuente se conservan.",
        "- **Tema y página:** «Unidad» es la unidad del programa y «Pág.» es la página del archivo PDF.", "",
        "## Palabras y expresiones", "",
        f"| {language} | Significado en español | Unidad | Pág. |", "|---|---|---|---|",
    ]
    lines += [f"| **{esc(w)}** | {esc(m)} | {u} | {p} |" for w, m, u, p in rows]
    lines.append("")
    return "\n".join(lines)


def index_lines(items: list[dict]) -> list[str]:
    lines = [
        "", "## Lenguas de los pueblos originarios", "",
        "Palabras copiadas de los programas de estudio del Mineduc cuya licencia permite reutilizarlas, de 1.º a 8.º básico. "
        "**Sin revisión de hablantes ni de las comunidades**, sin pronunciación y sin audio. Cada diccionario indica su fuente "
        "y licencia. Lo que quedó fuera y por qué está en [Fuentes y licencias](../LENGUAS_ORIGINARIAS_FUENTES.md).", "",
        "| Lengua | " + " | ".join(LEVEL_NAMES.values()) + " |", "|---|" + "---:|" * len(LEVEL_NAMES),
    ]
    counts = {(i["lengua"], i["nivel"]): len(merged(i["entradas"])) for i in items}
    for key, (language, _people) in LANGUAGES.items():
        cells = [f"[{counts[key, slug]}]({slug}/{key}.md)" if (key, slug) in counts else "-" for slug in LEVEL_NAMES]
        lines.append(f"| {language} | " + " | ".join(cells) + " |")
    return lines


def write(out: Path) -> list[dict]:
    items = load()
    for item in items:
        folder = out / item["nivel"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{item['lengua']}.md").write_text(render(item), encoding="utf-8", newline="\n")
    return items
