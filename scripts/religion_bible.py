#!/usr/bin/env python3
"""Pasajes bíblicos de las clases de Religión: analizador de referencias, banco y bloques de texto.

Hay dos bancos en `sources/biblia/`, con solo los versículos que citan las clases y ambos de dominio público:
la Reina-Valera 1909 (eBible.org) para las clases evangélicas y ortodoxas, y Torres Amat (edición de 1884,
traducida de la Vulgata, con los deuterocanónicos) para las católicas. Este módulo:
  * interpreta cada referencia («Génesis 1:26-31», «Gálatas 5,1.13», «Hechos 13:2-14:28», «Mateo 5-7»);
  * clasifica las referencias que no son bíblicas (encíclicas, catecismo, escritos bahá'ís...) como
    «no incluidas» con su razón, para que nada quede sin explicar;
  * produce el bloque «El pasaje de esta clase» en HTML y en Markdown.
"""
from __future__ import annotations

import html
import json
import re
import unicodedata
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK_PATH = ROOT / "sources" / "biblia" / "reina-valera-1909.json"
CATHOLIC_PATH = ROOT / "sources" / "biblia" / "torres-amat-1884.json"

# Libro (clave sin tildes, en minúscula) -> código USFM. Incluye variantes habituales de escritura.
_BOOKS = {
    "GEN": ["genesis"], "EXO": ["exodo"], "LEV": ["levitico"], "NUM": ["numeros"], "DEU": ["deuteronomio"],
    "JOS": ["josue"], "JDG": ["jueces"], "RUT": ["rut"], "1SA": ["1 samuel"], "2SA": ["2 samuel"],
    "1KI": ["1 reyes"], "2KI": ["2 reyes"], "1CH": ["1 cronicas"], "2CH": ["2 cronicas"],
    "EZR": ["esdras"], "NEH": ["nehemias"], "EST": ["ester"], "JOB": ["job"], "PSA": ["salmo", "salmos"],
    "PRO": ["proverbios"], "ECC": ["eclesiastes", "qoheleth", "cohelet"],
    "SNG": ["cantares", "cantar de los cantares", "cantar"], "ISA": ["isaias"], "JER": ["jeremias"],
    "LAM": ["lamentaciones"], "EZK": ["ezequiel"], "DAN": ["daniel"], "HOS": ["oseas"], "JOL": ["joel"],
    "AMO": ["amos"], "OBA": ["abdias"], "JON": ["jonas"], "MIC": ["miqueas"], "NAM": ["nahum"],
    "HAB": ["habacuc"], "ZEP": ["sofonias"], "HAG": ["hageo", "ageo"], "ZEC": ["zacarias"], "MAL": ["malaquias"],
    "MAT": ["mateo", "san mateo"], "MRK": ["marcos", "san marcos"], "LUK": ["lucas", "san lucas"],
    "JHN": ["juan", "san juan"], "ACT": ["hechos", "hechos de los apostoles"], "ROM": ["romanos"],
    "1CO": ["1 corintios"], "2CO": ["2 corintios"], "GAL": ["galatas"], "EPH": ["efesios"],
    "PHP": ["filipenses"], "COL": ["colosenses"], "1TH": ["1 tesalonicenses"], "2TH": ["2 tesalonicenses"],
    "1TI": ["1 timoteo"], "2TI": ["2 timoteo"], "TIT": ["tito"], "PHM": ["filemon"], "HEB": ["hebreos"],
    "JAS": ["santiago"], "1PE": ["1 pedro"], "2PE": ["2 pedro"], "1JN": ["1 juan"], "2JN": ["2 juan"],
    "3JN": ["3 juan"], "JUD": ["judas"], "REV": ["apocalipsis"],
}
_SINGLE_CHAPTER = {"OBA", "PHM", "2JN", "3JN", "JUD"}
# Libros que la tradición católica y la ortodoxa reconocen y que la Reina-Valera 1909 no trae.
_DEUTEROCANONICAL = {
    "sabiduria": "Sabiduría", "sirácida": "Sirácida", "siracida": "Sirácida", "eclesiastico": "Sirácida",
    "tobias": "Tobías", "judit": "Judit", "baruc": "Baruc", "1 macabeos": "1 Macabeos", "2 macabeos": "2 Macabeos",
}
BOOK_KEYS = {name: code for code, names in _BOOKS.items() for name in names}

NAMES = {
    "GEN": "Génesis", "EXO": "Éxodo", "LEV": "Levítico", "NUM": "Números", "DEU": "Deuteronomio", "JOS": "Josué",
    "JDG": "Jueces", "RUT": "Rut", "1SA": "1 Samuel", "2SA": "2 Samuel", "1KI": "1 Reyes", "2KI": "2 Reyes",
    "1CH": "1 Crónicas", "2CH": "2 Crónicas", "EZR": "Esdras", "NEH": "Nehemías", "EST": "Ester", "JOB": "Job",
    "PSA": "Salmo", "PRO": "Proverbios", "ECC": "Eclesiastés", "SNG": "Cantares", "ISA": "Isaías", "JER": "Jeremías",
    "LAM": "Lamentaciones", "EZK": "Ezequiel", "DAN": "Daniel", "HOS": "Oseas", "JOL": "Joel", "AMO": "Amós",
    "OBA": "Abdías", "JON": "Jonás", "MIC": "Miqueas", "NAM": "Nahúm", "HAB": "Habacuc", "ZEP": "Sofonías",
    "HAG": "Hageo", "ZEC": "Zacarías", "MAL": "Malaquías", "MAT": "Mateo", "MRK": "Marcos", "LUK": "Lucas",
    "JHN": "Juan", "ACT": "Hechos", "ROM": "Romanos", "1CO": "1 Corintios", "2CO": "2 Corintios", "GAL": "Gálatas",
    "EPH": "Efesios", "PHP": "Filipenses", "COL": "Colosenses", "1TH": "1 Tesalonicenses", "2TH": "2 Tesalonicenses",
    "1TI": "1 Timoteo", "2TI": "2 Timoteo", "TIT": "Tito", "PHM": "Filemón", "HEB": "Hebreos", "JAS": "Santiago",
    "1PE": "1 Pedro", "2PE": "2 Pedro", "1JN": "1 Juan", "2JN": "2 Juan", "3JN": "3 Juan", "JUD": "Judas",
    "REV": "Apocalipsis",
}

# Razón por la que una referencia no lleva texto (para el informe y la prueba). Orden: la primera que coincide.
_NOT_INCLUDED = [
    (r"catecismo", "Catecismo de la Iglesia Católica: obra con derechos de autor (Libreria Editrice Vaticana y la Conferencia Episcopal); no se copia."),
    (r"compendio de la doctrina social", "Compendio de la Doctrina Social de la Iglesia: obra con derechos de autor (Libreria Editrice Vaticana); no se copia."),
    (r"gaudium et spes|lumen gentium|dignitatis humanae|nostra aetate|laudato|fratelli tutti|evangelii|evangelium vitae|familiaris consortio|"
     r"gaudete et exsultate|fides et ratio|veritatis splendor|christifideles|mater et magistra|pacem in terris|octogesima|"
     r"laborem exercens|populorum progressio|sollicitudo",
     "Documento del magisterio católico: los textos oficiales traducidos tienen derechos de autor (Libreria Editrice Vaticana); no se copian."),
    (r"bah[aá]|'abdu'l|b[aá]b\b|casa universal de justicia|baha", "Escritos y programa bahá'í: las traducciones oficiales tienen derechos de autor; se cuentan con palabras propias."),
    (r"declaraci[oó]n universal de derechos humanos|constituci[oó]n pol[ií]tica", "Texto legal o de organismos públicos: se cita por artículo y se lee en su fuente oficial; no se copia en esta etapa."),
    (r"declaraci[oó]n de sevilla|minsal|informaci[oó]n p[uú]blica|informaci[oó]n de salud", "Documento externo: se cita por su fuente y no se copia."),
    (r"plat[oó]n|agust[ií]n", "Obra antigua cuyas traducciones al español vigentes tienen derechos de autor; no se copia."),
    (r"decreto", "Decreto o programa oficial: se cita como fuente de la clase; no se copia."),
]


def _fold(text: str) -> str:
    text = unicodedata.normalize("NFD", text.casefold())
    return "".join(ch for ch in text if unicodedata.category(ch) != "Mn")


# Un segmento: (capítulo, versículo_inicial, versículo_final); versículo None = capítulo completo.
Segment = tuple[int, int | None, int | None]


class RefError(ValueError):
    pass


def _split_book(text: str) -> tuple[str, str]:
    match = re.match(r"^\s*((?:[123]\s*)?[^\d\s][^\d]*?)\s+(\d.*)$", text)
    if not match:
        raise RefError(f"sin libro o capítulo: {text!r}")
    return match.group(1).strip(), match.group(2).strip()


def _numbers(spec: str, chapter: int) -> list[Segment]:
    """«26-31», «27.31», «1-3.5» (después del capítulo) -> segmentos del mismo capítulo."""
    segments: list[Segment] = []
    for part in spec.split("."):
        part = part.strip()
        m = re.fullmatch(r"(\d+)(?:\s*[-–]\s*(\d+))?", part)
        if not m:
            raise RefError(f"versículos no interpretables: {spec!r}")
        start = int(m.group(1))
        segments.append((chapter, start, int(m.group(2) or start)))
    return segments


def parse(reference: str) -> tuple[str, list[Segment]] | None:
    """Devuelve (código de libro, segmentos). None si el libro es deuterocanónico. RefError si no se entiende."""
    book_text, rest = _split_book(reference)
    key = _fold(re.sub(r"\s+", " ", book_text))
    if key in _DEUTEROCANONICAL:
        return None
    code = BOOK_KEYS.get(key)
    if code is None:
        raise RefError(f"libro desconocido: {book_text!r}")
    rest = rest.replace("–", "-").strip()
    m = re.fullmatch(r"(\d+)\s*[:,]\s*(\d+)\s*-\s*(\d+)\s*[:,]\s*(\d+)", rest)  # 13:2-14:28
    if m:
        c1, v1, c2, v2 = (int(x) for x in m.groups())
        if c2 <= c1:
            raise RefError(f"rango de capítulos al revés: {reference!r}")
        segs: list[Segment] = [(c1, v1, 10**4)]
        segs += [(c, None, None) for c in range(c1 + 1, c2)]
        segs.append((c2, 1, v2))
        return code, segs
    m = re.fullmatch(r"(\d+)\s*([:,])\s*(.+)", rest)  # 26-31 / 27.31 / 1-3.5
    if m:
        chapter, separator = int(m.group(1)), m.group(2)
        segments = _numbers(m.group(3), chapter)
        if separator == ",":  # numeración de las Biblias católicas (hebrea): se ajusta a la de la Reina-Valera
            if code == "PSA":  # los títulos de los salmos se cuentan distinto: se muestra el salmo completo
                return code, [(chapter, None, None)]
            if code == "HOS" and chapter == 2:
                segments = [(c, s - 2 if s >= 3 else s, e - 2 if e >= 3 else e) for c, s, e in segments]
        return code, segments
    if code in _SINGLE_CHAPTER and re.fullmatch(r"\d+(?:\s*-\s*\d+)?(?:\.\d+)*", rest):
        return code, _numbers(rest, 1)
    m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", rest)  # capítulos 5-7
    if m:
        c1, c2 = int(m.group(1)), int(m.group(2))
        if c2 < c1:
            raise RefError(f"rango de capítulos al revés: {reference!r}")
        return code, [(c, None, None) for c in range(c1, c2 + 1)]
    m = re.fullmatch(r"(\d+)", rest)
    if m:
        return code, [(int(m.group(1)), None, None)]
    raise RefError(f"formato no interpretable: {reference!r}")


def classify(reference: str) -> tuple[str, str | None]:
    """('biblia', None) | ('deuterocanonica', razón) | ('otra', razón). RefError si ninguna aplica."""
    folded = _fold(reference)
    try:
        parsed = parse(reference)
    except RefError:
        parsed = False
    if parsed is None:
        return "deuterocanonica", "Libro deuterocanónico: la Reina-Valera 1909 no lo trae; se lee en la Biblia que use la comunidad."
    if parsed:
        return "biblia", None
    for pattern, reason in _NOT_INCLUDED:
        if re.search(pattern, folded):
            return "otra", reason
    raise RefError(f"referencia sin clasificar: {reference!r}")


@lru_cache(maxsize=1)
def bank() -> dict:
    with BANK_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def _verses(code: str, segments: list[Segment], data: dict) -> list[tuple[int, int, str]]:
    book = data["books"].get(code)
    if book is None:
        raise RefError(f"el banco no tiene el libro {code}")
    out: list[tuple[int, int, str]] = []
    for chapter, start, end in segments:
        chap = book.get(str(chapter))
        if chap is None:
            raise RefError(f"el banco no tiene {NAMES[code]} {chapter}")
        numbers = sorted(int(v) for v in chap)
        if start is None:
            wanted = numbers
        else:
            wanted = [n for n in numbers if start <= n <= min(end, numbers[-1])]
            if str(start) not in chap or (end < 10**4 and str(end) not in chap):
                raise RefError(f"el banco no tiene {NAMES[code]} {chapter}:{start}-{end}")
        out += [(chapter, n, chap[str(n)]) for n in wanted]
    return out


def resolve(reference: str, data: dict | None = None) -> list[tuple[int, int, str]] | None:
    """Versículos (capítulo, versículo, texto) de la referencia; None si no es un pasaje bíblico incluible."""
    parsed = parse(reference) if classify(reference)[0] == "biblia" else None
    if parsed is None:
        return None
    return _verses(parsed[0], parsed[1], data or bank())


def needed_segments(references: list[str]) -> dict[str, list[Segment]]:
    """Segmentos que piden las referencias bíblicas, por libro, para armar el banco."""
    needed: dict[str, list[Segment]] = {}
    for reference in references:
        if classify(reference)[0] == "biblia":
            code, segments = parse(reference)  # type: ignore[misc]
            needed.setdefault(code, []).extend(segments)
    return needed


def covers(segments: list[Segment], chapter: int, verse: int) -> bool:
    return any(c == chapter and (s is None or s <= verse <= e) for c, s, e in segments)


# ---------------------------------------------------------------- presentación

CREDO_NOTE = {
    "CAT": "Es una traducción católica antigua, hecha del latín, y conserva la ortografía de 1884 («á», «dia»). No es la Biblia de uso litúrgico en Chile. Para leer con tu comunidad usa la Biblia que indique tu parroquia o tu establecimiento.",
    "EVA": "Es una traducción antigua, con palabras de otra época. Para leer con tu comunidad usa la Biblia que indique tu iglesia o tu establecimiento.",
    "ORT": "Es una traducción antigua usada en el mundo protestante; la tradición ortodoxa lee la Biblia griega (Septuaginta) y su traducción litúrgica. Para leer con tu comunidad usa la Biblia que indique tu parroquia o tu establecimiento.",
}
LONG_VERSES = 12  # desde aquí el bloque nace colapsado en pantalla


def _label(reference: str) -> str:
    return reference.replace(",", ":", 1) if re.search(r"\d,\d", reference) else reference


@lru_cache(maxsize=1)
def catholic_bank() -> dict:
    with CATHOLIC_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def resolve_catholic(reference: str) -> list[tuple[int, int, str]] | None:
    """Versículos de Torres Amat (numeración de la Vulgata) para una referencia citada por una clase católica."""
    data = catholic_bank()
    wanted = data["referencias"].get(reference)
    if wanted is None:
        if classify(reference)[0] != "otra":
            raise RefError(f"el banco católico no tiene {reference!r}")
        return None
    code = "WIS" if _fold(reference).startswith("sabiduria") else parse(reference)[0]  # type: ignore[index]
    return [(chapter, number, data["books"][code][str(chapter)][str(number)]) for chapter, number in wanted]


def _catholic_note(reference: str, verses: list[tuple[int, int, str]]) -> str:
    """Avisa cuando los números impresos en la Vulgata no son los de la referencia."""
    cited = re.search(r"(\d+)(?:\s*[,:]\s*(\d+))?", reference)
    chapter, number = verses[0][0], verses[0][1]
    if _fold(reference).startswith("salmo"):
        if chapter != int(cited.group(1)):
            return f"En esta Biblia, que sigue la numeración de la Vulgata, es el salmo {chapter}."
        return ""
    if cited.group(2) and number != int(cited.group(2)):
        end = f"-{verses[-1][1]}" if len(verses) > 1 else ""
        return f"En esta Biblia, que sigue la numeración de la Vulgata, estos versículos son {chapter},{number}{end}."
    return ""


def passages_for(credo: str, references: list[str]) -> list[dict]:
    """Pasajes de una clase: [{ref, verses:[(cap, ver, texto)]}]. Vacío si la clase no cita pasajes (o es bahá'í)."""
    if credo not in CREDO_NOTE:
        return []
    out = []
    for reference in references:
        if credo == "CAT":
            verses = resolve_catholic(reference)
            if verses:
                note = _catholic_note(reference, verses)
                label = reference
                if _fold(reference).startswith("salmo") and parse(reference)[1][0][1] is None:  # type: ignore[index]
                    label = re.sub(r"^(Salmos?\s+\d+)[,:].*$", chr(92) + "1", reference)
                    note = (note + " Se muestra el salmo completo.").strip()
                out.append({"ref": label, "verses": verses, "note": note})
            continue
        verses = resolve(reference)
        if verses:
            folded = _fold(reference)
            note = ""
            if re.match(r"^salmos?\s+\d+,\d", folded):
                note = "Se muestra el salmo completo: la numeración de los versículos de los salmos cambia entre Biblias."
            elif folded.startswith("oseas 2,"):
                note = "En la Reina-Valera estos versículos llevan otro número: " + f"{verses[0][0]}:{verses[0][1]}" + (f"-{verses[-1][1]}" if len(verses) > 1 else "") + "."
            label = _label(reference)
            if note.startswith("Se muestra el salmo"):
                label = re.sub(r"^(Salmos?\s+\d+),.*$", chr(92) + "1", reference)
            out.append({"ref": label, "verses": verses, "note": note})
    return out


def meta(credo: str = "EVA") -> dict:
    return catholic_bank()["meta"] if credo == "CAT" else bank()["meta"]


def _license_line(credo: str) -> str:
    m = meta(credo)
    return f"Texto: {m['nombre']}, {m['licencia_corta']}. Fuente: {m['fuente']}."


def passages_html(credo: str, references: list[str]) -> str:
    passages = passages_for(credo, references)
    if not passages:
        return ""
    esc = html.escape
    parts = []
    for p in passages:
        verses = p["verses"]
        multi_chapter = len({c for c, _, _ in verses}) > 1
        body, last_chapter = [], None
        for chapter, number, text in verses:
            if multi_chapter and chapter != last_chapter:
                body.append(f'<span class="passage-chapter">Capítulo {chapter}</span>')
                last_chapter = chapter
            body.append(f'<span class="passage-verse"><sup>{number}</sup>{esc(text)}</span> ')
        long = len(verses) > LONG_VERSES
        toggle = '<input type="checkbox" class="passage-more" aria-label="Mostrar u ocultar el pasaje completo">' if long else ""
        parts.append(
            f'<div class="passage{" passage-long" if long else ""}"><h4>{esc(p["ref"])}</h4>{toggle}'
            f'<div class="passage-text">{"".join(body).rstrip()}</div>'
            + (f'<p class="passage-numbering">{esc(p["note"])}</p>' if p["note"] else "")
            + "</div>"
        )
    note = CREDO_NOTE[credo]
    return (
        '<section class="passage-block" aria-label="El pasaje de esta clase"><p class="eyebrow">Para leer en clase</p>'
        f"<h3>El pasaje de esta clase</h3>{''.join(parts)}"
        f'<p class="passage-license"><strong>{esc(_license_line(credo))}</strong> '
        f"<a href=\"{esc(meta(credo)['url'])}\" rel=\"noopener\">Registro de la fuente</a></p>"
        f'<p class="passage-note">{esc(note)}</p></section>'
    )


def passages_markdown(credo: str, references: list[str]) -> str:
    passages = passages_for(credo, references)
    if not passages:
        return ""
    lines = ["**El pasaje de esta clase**", ""]
    for p in passages:
        lines.append(f"**{p['ref']}**")
        lines.append("")
        if p["note"]:
            lines += [f"*{p['note']}*", ""]
        last_chapter = None
        multi_chapter = len({c for c, _, _ in p["verses"]}) > 1
        for chapter, number, text in p["verses"]:
            if multi_chapter and chapter != last_chapter:
                lines += [f"*Capítulo {chapter}*", ""]
                last_chapter = chapter
            lines.append(f"> <sup>{number}</sup> {text}  ")
        lines.append("")
    lines += [f"*{_license_line(credo)}* {CREDO_NOTE[credo]}", ""]
    return "\n".join(lines)
