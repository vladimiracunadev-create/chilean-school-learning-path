"""Diccionarios de consulta: idiomas para los que no se encontró un programa vigente del Mineduc.

Datos: scripts/dict_data_<codigo>_<etapa>.py (PALABRAS, una entrada por línea separada por «|»).
Salida: docs/diccionarios/consulta/<carpeta>/<etapa>.md. Los llama generate_dictionaries.py.
"""
from __future__ import annotations

import html
import importlib
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "docs" / "diccionarios" / "consulta"

STAGES = {"a1": "A1", "a2": "A2", "b1": "B1"}
THEMES = (
    "saludos", "expresiones", "números", "tiempo", "familia", "personas", "descripción", "carácter", "emociones",
    "adverbios", "conectores", "casa", "comida", "cocina", "ropa", "compras", "cuerpo", "salud", "vida cotidiana",
    "animales", "naturaleza", "clima", "escuela", "estudios", "trabajo", "ciudad", "lugares", "transporte", "viajes",
    "tecnología", "medios", "deportes", "música", "arte", "general", "sociedad", "ciudadanía", "economía",
    "medio ambiente", "ciencias", "historia", "geografía", "cultura", "opinión", "valores",
)

SIN_PROGRAMA = "../../../IDIOMAS_SIN_PROGRAMA.md"
LINK_SIN_PROGRAMA = False  # pasar a True cuando el documento esté en main

LANGUAGES = {
    "de": {
        "folder": "aleman", "name": "alemán", "title": "Alemán", "column": "Deutsch", "reading": None,
        "found": "Solo se encontraron documentos antiguos: la ficha de un programa de alemán de 1964 (no se abrió y su vigencia no se "
                 "comprobó) y el electivo «Alemán Avanzado» del Decreto Exento 300 de 1981, que la Biblioteca del Congreso marca como derogado.",
        "support": '**Apoyo del país del idioma:** el [Deutsches Sprachdiplom (DSD)](https://www.kmk.org/en/kultusministerkonferenz/uebergreifende-themen/german-language-diploma.html) es un diploma escolar de alemán de la conferencia de ministros de educación de Alemania (DSD I: B1; DSD II: B2/C1). Lo apoya la [ZfA](https://www.auslandsschulwesen.de/DE/Deutsch-lernen/DaF/DSD/dsd_node.html), la agencia alemana para las escuelas en el extranjero. La [embajada de Alemania](https://santiago.diplo.de/cl-de/willkommen-in-chile/laenderinfos/bilaterale-beziehungen) informa colegios alemanes y escuelas de la red PASCH en Chile; no se verificó la nómina actual de colegios chilenos que rinden el DSD.',
        "sound": "En «cómo suena», «j» es como la jota chilena fuerte o suave según la palabra y la sílaba en MAYÚSCULAS es la acentuada. "
                 "Los sustantivos van con su artículo (**der**, **die**, **das**) y su plural: apréndelos juntos.",
    },
    "it": {
        "folder": "italiano", "name": "italiano", "title": "Italiano", "column": "Italiano", "reading": None,
        "found": "Solo apareció la mención de unos «Programas de Estudios de Italiano y Latín» de 1964, que no se pudieron abrir; "
                 "su vigencia y sus niveles no se comprobaron.",
        "support": '**Apoyo del país del idioma:** el [Istituto Italiano di Cultura de Santiago](https://iicsantiago.esteri.it/es/lingua-e-cultura/certificazioni/) organiza la certificación CILS de la Universidad para Extranjeros de Siena (niveles A2 a C2). No se verificó qué colegios la usan.',
        "sound": "La sílaba en MAYÚSCULAS es la acentuada. Los sustantivos van con su artículo y su plural.",
    },
    "pt": {
        "folder": "portugues", "name": "portugués", "title": "Portugués", "column": "Português", "reading": None,
        "found": "No se encontró ningún programa de portugués como idioma extranjero.",
        "support": '**Apoyo del país del idioma:** [Celpe-Bras](https://www.gov.br/inep/pt-br/acesso-a-informacao/perguntas-frequentes/celpe-bras) es el certificado oficial de portugués de Brasil (desde nivel intermedio). Según [un documento de la UCSC](https://direcciones.ucsc.cl/content/uploads/sites/61/2025/12/Certificacion-de-Idiomas-Portugues-Brasileno.pdf), en Chile lo aplica el Centro Cultural Brasil-Chile. No se verificó un apoyo dirigido a colegios.',
        "sound": "Es el portugués de Brasil. La sílaba en MAYÚSCULAS es la acentuada. La «r» al final de sílaba cambia según la región: en «cómo suena» aparece como «r» o como «j». Los sustantivos van con su artículo y su plural.",
    },
    "zh": {
        "folder": "chino-mandarin", "name": "chino mandarín", "title": "Chino mandarín", "column": "汉字", "reading": "Pinyin",
        "found": "El Mineduc apoya el idioma con docentes (Programa Inglés Abre Puertas), pero no se encontró un programa ni "
                 "lineamientos curriculares publicados.",
        "support": '**Apoyo en Chile:** en 2026 el Mineduc informó [23 docentes chinos de mandarín en escuelas de nueve regiones](https://ingles.mineduc.cl/2026/05/08/mineduc-da-la-bienvenida-a-23-docentes-de-chino-mandarin-que-aportaran-sus-conocimientos-en-las-escuelas-de-chile/). El Instituto Confucio convoca el examen HSK en Chile ([nota de prensa de 2026](https://g5noticias.cl/?p=873173)). Ese apoyo no es un programa de estudios.',
        "sound": "Los caracteres son simplificados. El pinyin marca los cuatro tonos: ā (alto), á (sube), ǎ (baja y sube), à (cae). "
                 "El tono cambia el significado y la aproximación en español no lo reemplaza.",
        "levels_note": "Las etapas A1, A2 y B1 se corresponden **de forma muy aproximada** con los primeros tres o cuatro niveles del examen HSK. "
                       "No se usaron ni se copiaron sus listas y esto no sirve como preparación oficial.",
    },
    "ja": {
        "folder": "japones", "name": "japonés", "title": "Japonés", "column": "日本語", "reading": "Kana · rōmaji",
        "found": "No se encontró ningún programa de japonés.",
        "support": '**Apoyo del país del idioma:** según el [informe 2025 de la Fundación Japón](https://www.jpf.go.jp/j/project/japanese/survey/area/country/2025/chile_2.pdf), el examen JLPT se rinde en Chile desde 2011 (julio y diciembre). El informe no registra un currículo común ni envío de profesores, y no se confirmó enseñanza de japonés en educación media.',
        "sound": "La lectura va en kana y en rōmaji (sistema Hepburn); la raya sobre una vocal (ō, ū) indica que se alarga. La AFI es amplia y no marca el acento tonal; en «cómo suena» los guiones solo ayudan a leer.",
        "levels_note": "Las etapas A1, A2 y B1 se corresponden **de forma muy aproximada** con los niveles N5, N4 y N3 del examen JLPT. "
                       "No se usaron ni se copiaron sus listas y esto no sirve como preparación oficial.",
    },
}

ARTICLES = re.compile(r"^(der|die|das|il|lo|la|le|gli|i|o|a|os|as) |^(l'|l’)", re.IGNORECASE)


def fields(code: str) -> int:
    return 10 if LANGUAGES[code]["reading"] else 9


def module_name(code: str, stage: str) -> str:
    return f"dict_data_{code}_{stage}"


def available(code: str) -> list[str]:
    return [stage for stage in STAGES if (HERE / f"{module_name(code, stage)}.py").exists()]


def entry_key(code: str, row: list[str]) -> tuple[str, str]:
    """Identidad de una entrada: palabra y clase de palabra (en japonés y chino, además la lectura)."""
    word = unicodedata.normalize("NFC", row[0]).casefold().replace("’", "'")
    kind = row[2 if LANGUAGES[code]["reading"] else 1].split(";")[0].split()[0].casefold()
    if LANGUAGES[code]["reading"]:
        word = f"{word}/{row[1].casefold()}"
    return word, kind


def sort_key(code: str, row: list[str]) -> str:
    if code == "zh":
        text = row[1]
    elif code == "ja":
        text = row[1].split("·")[-1].strip()
    else:
        text = ARTICLES.sub("", row[0])
    decomposed = unicodedata.normalize("NFD", text.casefold())
    return "".join(c for c in decomposed if c.isalnum())


def problems(code: str, row: list[str]) -> list[str]:
    """Errores de formato de una entrada (lista vacía si está bien)."""
    out = []
    if len(row) != fields(code):
        return [f"se esperaban {fields(code)} campos y hay {len(row)}"]
    if any(not value for value in row):
        return ["campo vacío"]
    offset = 1 if LANGUAGES[code]["reading"] else 0
    word, kind, ipa, theme = row[0], row[1 + offset], row[2 + offset], row[-1]
    if theme not in THEMES:
        out.append(f"tema desconocido «{theme}»")
    if not (ipa.startswith(("/", "[")) and ipa.endswith(("/", "]"))):
        out.append("AFI sin barras")
    if code == "de" and kind.startswith("sustantivo"):
        if not re.match(r"(der|die|das) ", word):
            out.append("sustantivo alemán sin artículo")
        if "plural" not in kind:
            out.append("sustantivo alemán sin plural")
    if code == "zh":
        if not re.search(r"[㐀-鿿]", word):
            out.append("palabra sin caracteres chinos")
        if re.search(r"\d", row[1]):
            out.append("pinyin con números en vez de marcas de tono")
    if code == "ja":
        if not re.search(r"[぀-ヿ㐀-鿿]", word):
            out.append("palabra sin escritura japonesa")
        if not re.search(r"[぀-ヿ].*·.*[a-zāīūēō]", row[1]):
            out.append("lectura sin «kana · rōmaji»")
    return out


def load(code: str, stage: str) -> list[list[str]]:
    module = importlib.import_module(module_name(code, stage))
    rows = []
    for number, line in enumerate(module.PALABRAS.strip().splitlines(), 1):
        row = [part.strip() for part in line.split("|")]
        found = problems(code, row)
        if found:
            raise SystemExit(f"{module_name(code, stage)} línea {number}: {'; '.join(found)}: {line[:60]}")
        rows.append(row)
    return rows


def load_language(code: str) -> dict[str, list[list[str]]]:
    seen: dict[tuple[str, str], str] = {}
    stages = {}
    for stage in available(code):
        stages[stage] = load(code, stage)
        for row in stages[stage]:
            key = entry_key(code, row)
            if key in seen:
                raise SystemExit(f"{code} {stage}: «{row[0]}» repetida (ya en {seen[key]})")
            seen[key] = stage
    return stages


def notice(code: str) -> list[str]:
    lang = LANGUAGES[code]
    name = lang["name"]
    lines = [
        "## Antes de usarlo: no se encontró un programa del Mineduc", "",
        f"> **No se encontró un programa vigente del Mineduc para enseñar {name}** (búsqueda revisada el 07-12-2026). "
        f"{lang['found']} «No se encontró» quiere decir que no apareció en las búsquedas hechas, no que no exista. "
        + (f"Detalle en [Idiomas sin programa]({SIN_PROGRAMA})." if LINK_SIN_PROGRAMA else ""), ">",
        "> **Esto es una propuesta propia de consulta**, escrita por IA y **sin revisión humana**. No tiene clases, cuadernos ni "
        "objetivos de aprendizaje, no es un listado oficial ni reemplaza a un diccionario publicado, y no tiene audio.", "",
        "### Cómo lo implementan los colegios", "",
        "El artículo 31 de la [Ley General de Educación](https://www.bcn.cl/leychile/navegar?idNorma=1014974) (Ley 20.370, texto "
        "refundido en el DFL 2 de 2009; revisado el 08-12-2026) permite que un establecimiento desarrolle **planes y programas propios** "
        "que cumplan los objetivos de las bases curriculares. El establecimiento los entrega a la autoridad regional de educación, que "
        "certifica la fecha; se entienden aceptados a los **sesenta días**, salvo que el Ministerio de Educación los objete en ese plazo "
        "por no incluir los objetivos de aprendizaje de las bases. Así un colegio puede enseñar "
        f"{name} con su propio programa. **Que un colegio enseñe un idioma no significa que exista un programa oficial.**",
    ]
    if lang["support"]:
        lines += ["", lang["support"]]
    lines.append("")
    return lines


def render(code: str, stage: str, rows: list[list[str]], stages: list[str]) -> str:
    lang = LANGUAGES[code]
    label = STAGES[stage]
    others = " · ".join(f"**{STAGES[s]}**" if s == stage else f"[{STAGES[s]}]({s}.md)" for s in stages)
    lines = [
        f"# Diccionario de consulta de {lang['name']} · etapa {label}", "",
        f"[Volver a los diccionarios](../../README.md) · Etapas: {others}", "",
    ]
    lines += notice(code)
    lines += [
        f"## Etapa {label}", "",
        f"**{len(rows)} entradas.** Las etapas siguen la idea del Marco Común Europeo de Referencia para las lenguas, como orientación "
        "propia y sin certificación; ninguna entrada se repite entre etapas.", "",
    ]
    if lang.get("levels_note"):
        lines += [lang["levels_note"], ""]
    lines += [f"> **Pronunciación:** AFI es el alfabeto fonético internacional y «Cómo suena» es una aproximación para quien habla español. {lang['sound']}", ""]
    lines += ["## Entradas", ""]
    columns = [lang["column"]] + ([lang["reading"]] if lang["reading"] else []) + ["Categoría", "AFI", "Cómo suena", "En español", "Definición", "Ejemplo", "Traducción", "Tema"]
    ordered = sorted(rows, key=lambda r: (sort_key(code, r), r[0]))
    by_letter: dict[str, list] = {}
    for row in ordered:
        first = sort_key(code, row)[:1].upper()
        by_letter.setdefault(first if first.isalpha() else "#", []).append(row)
    for letter in sorted(by_letter):
        lines += [f"### {letter}", "", "| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
        for row in by_letter[letter]:
            lines.append("| **" + row[0] + "** | " + " | ".join(row[1:]) + " |")
        lines.append("")
    lines += ["## Entradas por tema", ""]
    for theme in THEMES:
        names = [row[0] for row in ordered if row[-1] == theme]
        if names:
            lines.append(f"- **{theme.capitalize()}** ({len(names)}): " + ", ".join(names) + ".")
    lines.append("")
    return "\n".join(lines)


def build(check_only: bool) -> list[tuple[str, dict[str, int]]]:
    """Valida y (salvo check_only) escribe todos los diccionarios de consulta. Devuelve [(código, {etapa: entradas})]."""
    summary = []
    for code, lang in LANGUAGES.items():
        stages = load_language(code)
        if not stages:
            continue
        summary.append((code, {stage: len(rows) for stage, rows in stages.items()}))
        if check_only:
            continue
        folder = OUT / lang["folder"]
        folder.mkdir(parents=True, exist_ok=True)
        for stage, rows in stages.items():
            (folder / f"{stage}.md").write_text(render(code, stage, rows, list(stages)), encoding="utf-8", newline="\n")
    return summary


def index_lines(summary) -> list[str]:
    if not summary:
        return []
    lines = [
        "", "## Diccionarios de consulta", "",
        "Idiomas para los que **no se encontró un programa vigente del Mineduc**. No son asignaturas: no tienen clases, cuadernos ni "
        "objetivos. Son una propuesta propia, escrita por IA y sin revisión humana, organizada por etapas A1, A2 y B1 sin repetir "
        f"entradas. Cada archivo explica cómo los implementan los colegios."
        + (" Ver [Idiomas sin programa](../IDIOMAS_SIN_PROGRAMA.md)." if LINK_SIN_PROGRAMA else ""), "",
        "| Idioma | A1 | A2 | B1 | Total |", "|---|---:|---:|---:|---:|",
    ]
    for code, counts in summary:
        lang = LANGUAGES[code]
        cells = [f"[{counts[s]}](consulta/{lang['folder']}/{s}.md)" if s in counts else "-" for s in STAGES]
        lines.append(f"| {lang['title']} | " + " | ".join(cells) + f" | {sum(counts.values())} |")
    return lines


def portal_section(summary) -> str:
    """Bloque de portada, separado de las asignaturas."""
    cards = ""
    for code, counts in summary:
        lang = LANGUAGES[code]
        links = "".join(f'<a href="docs/diccionarios/consulta/{lang["folder"]}/{s}.html">{STAGES[s]}<span class="sr-only"> de {html.escape(lang["name"])}</span></a>' for s in counts)
        total = f"{sum(counts.values()):,}".replace(",", ".")
        cards += f'<article class="religion-card language-card"><h3>{html.escape(lang["title"])}</h3><p><strong>{total} entradas</strong></p><div class="religion-card-actions">{links}</div></article>'
    return ('<!-- CONSULTA:entry --><section class="religion-entry language-entry" id="diccionarios-consulta" aria-labelledby="consulta-title">'
            '<div><p class="eyebrow">Solo consulta</p><h2 id="consulta-title">Diccionarios de consulta</h2><p>Idiomas sin programa vigente del Mineduc '
            'encontrado: sin clases ni objetivos, propuesta propia sin revisión humana. Cada uno explica cómo lo implementan los colegios.</p></div>'
            f'<div class="religion-cards">{cards}</div></section><!-- /CONSULTA:entry -->\n    ')


def patch_portal(summary) -> None:
    path = ROOT / "site" / "index.html"
    text = re.sub(r"<!-- CONSULTA:entry -->.*?<!-- /CONSULTA:entry -->\s*", "", path.read_text(encoding="utf-8"), flags=re.S)
    if summary:
        text = text.replace('<section class="evaluation-gateway"', portal_section(summary) + '<section class="evaluation-gateway"', 1)
    path.write_text(text, encoding="utf-8")
