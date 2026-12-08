#!/usr/bin/env python3
"""Arma `sources/biblia/torres-amat-1884.json`: el texto católico de los pasajes que citan las clases de Religión Católica.

Uso: python scripts/build_catholic_bank.py --json es-torres-amat-1884.json
Descarga: https://emendatio.reverdin.eu/scarica/es-torres-amat-1884.json (CC0; ver sources/biblia/README.md).

El banco guarda los versículos con la numeración de la Vulgata (la del impreso) y, por cada referencia de las clases,
qué versículos le corresponden. Las correcciones del cotejo propio están en `torres-amat-cotejo.json`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import religion_bible as rb  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources" / "religion-programas.json"
REVIEW = ROOT / "sources" / "biblia" / "torres-amat-cotejo.json"

# (libro, capítulo citado) -> desfase del versículo impreso respecto del citado
OFFSETS = {("ACT", 14): -1, ("MRK", 9): -1, ("PSA", 8): 1, ("PSA", 19): 1, ("WIS", 11): 1}
# versículos que el impreso reparte distinto: (libro, capítulo, versículo citado) -> (primero, último) impresos
SPLITS = {
    ("LUK", 4, 18): (18, 19), ("MRK", 2, 1): (1, 2), ("PSA", 139, 2): (2, 3), ("PSA", 139, 3): (3, 4),
    ("PSA", 148, 5): (4, 5),
    ("1SA", 3, 8): (8, 9), ("1SA", 3, 9): (8, 9), ("1SA", 20, 42): (42, 43), ("1PE", 3, 15): (15, 16),
    ("ISA", 11, 2): (2, 3), ("MAT", 5, 4): (4, 5), ("MAT", 5, 5): (4, 5),
    ("PSA", 8, 1): (1, 2), ("PSA", 8, 6): (7, 8), ("PSA", 19, 4): (5, 6), ("PSA", 148, 13): (12, 14),
}

META = {
    "nombre": "Torres Amat (edición de Barcelona, 1883-1884)",
    "obra": "La Sagrada Biblia, traducida de la Vulgata latina por Félix Torres Amat (1772-1847)",
    "edicion": "Barcelona, Montaner y Simón, 1883-1884, 4 tomos; reimpresión de la 2.ª edición (Madrid, 1832-1835)",
    "licencia": "Dominio público",
    "licencia_corta": "dominio público",
    "fuente": "transcripción Emendatio (CC0 1.0), cotejada con las imágenes del impreso",
    "url": "https://emendatio.reverdin.eu/bibles/es-torres-amat-1884/",
    "descarga": "https://emendatio.reverdin.eu/scarica/es-torres-amat-1884.json",
    "escaneos": "https://archive.org/details/AI156 (y AI157, AI158, AI159; Biblioteca de la Universidad de Sevilla)",
    "evidencia_licencia": "El traductor murió en 1847 y la edición es de 1884; los escaneos llevan la marca de dominio público y Emendatio dedica su transcripción a CC0 1.0 (página de licencia).",
    "fecha_consulta": "2026-12-08",
    "contenido": "Solo los versículos citados por las clases de Religión Católica; no es la Biblia completa. Ortografía del impreso.",
}


def references() -> list[str]:
    """Referencias bíblicas (incluidas las deuterocanónicas) de las clases católicas."""
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    found: set[str] = set()

    def walk(node, credo=None):
        if isinstance(node, dict):
            for key, value in node.items():
                walk(value, key if key in ("CAT", "EVA", "ORT", "BAH") else credo)
            if credo == "CAT":
                found.update(node.get("referencias", []))
        elif isinstance(node, list):
            for value in node:
                walk(value, credo)

    walk(data["cursos"])
    return sorted(r for r in found if rb.classify(r)[0] in ("biblia", "deuterocanonica"))


def vulgate_psalm(chapter: int) -> int:
    if chapter <= 8 or chapter >= 148:
        return chapter
    if 10 <= chapter <= 113 or 117 <= chapter <= 146:
        return chapter - 1
    if chapter == 9:
        return 9
    raise rb.RefError(f"salmo {chapter}: numeración sin tabla, revisar a mano")


def segments(reference: str) -> tuple[str, list]:
    if reference == "Sabiduría 11,24-26":
        return "WIS", [(11, 24, 26)]
    parsed = rb.parse(reference)
    if parsed is None:
        raise rb.RefError(f"deuterocanónico sin tabla: {reference}")
    return parsed


def printed(reference: str, text: dict) -> list[tuple[str, int, int]]:
    code, segs = segments(reference)
    out: list[tuple[str, int, int]] = []
    for chapter, start, end in segs:
        target = vulgate_psalm(chapter) if code == "PSA" else chapter
        verses = text[code][str(target)]
        if start is None:
            numbers = sorted(int(v) for v in verses)
        else:
            if end >= 10**4:
                end = max(int(v) for v in rb.bank()["books"][code][str(chapter)])
            offset = OFFSETS.get((code, chapter), 0)
            first = SPLITS.get((code, chapter, start), (start + offset, 0))[0]
            last = SPLITS.get((code, chapter, end), (0, end + offset))[1]
            numbers = [n for n in range(first, last + 1) if str(n) in verses]
        out += [(code, target, n) for n in numbers]
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    args = ap.parse_args()
    raw = Path(args.json).read_bytes()
    text = json.loads(raw)["text"]
    review = json.loads(REVIEW.read_text(encoding="utf-8"))
    seen = set(review["revisados"])
    fixes = {c["ref"]: c for c in review["correcciones"]}
    verses: dict[str, dict] = {}
    index: dict[str, list] = {}
    unreviewed: list[str] = []
    for reference in references():
        index[reference] = []
        for code, chapter, number in printed(reference, text):
            key = f"{code} {chapter}:{number}"
            value = text[code][str(chapter)][str(number)]
            if key not in seen:
                unreviewed.append(key)
            if key in fixes:
                if fixes[key]["antes"] != value:
                    raise SystemExit(f"la corrección de {key} no calza con la fuente")
                value = fixes[key]["despues"]
            if not value.strip():
                continue
            verses.setdefault(code, {}).setdefault(str(chapter), {})[str(number)] = value
            index[reference].append([chapter, number])
    if unreviewed:
        raise SystemExit(f"versículos sin cotejo contra la imagen: {sorted(set(unreviewed))}")
    meta = dict(META, sha256_json=hashlib.sha256(raw).hexdigest(), correcciones_propias=len(fixes))
    dump = lambda value: json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    out = ROOT / "sources" / "biblia" / "torres-amat-1884.json"
    books = ",\n".join(f"{dump(c)}:{dump(verses[c])}" for c in sorted(verses))
    refs = ",\n".join(f"{dump(r)}:{dump(index[r])}" for r in sorted(index))
    out.write_text('{"meta":' + json.dumps(meta, ensure_ascii=False) + ',\n"books":{\n' + books + '\n},\n"referencias":{\n' + refs + "\n}}\n", encoding="utf-8", newline="\n")
    total = sum(len(v) for b in verses.values() for v in b.values())
    print(f"referencias {len(index)}, libros {len(verses)}, versículos {total}, bytes {out.stat().st_size}")


if __name__ == "__main__":
    main()
