#!/usr/bin/env python3
"""Arma `sources/biblia/reina-valera-1909.json` con solo los versículos que citan las clases de Religión.

Uso: python scripts/build_bible_bank.py --zip spaRV1909_usfm.zip
Descarga: https://ebible.org/Scriptures/spaRV1909_usfm.zip (dominio público; ver sources/biblia/README.md).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import religion_bible as rb  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources" / "religion-programas.json"

META = {
    "nombre": "Reina-Valera 1909",
    "anio": 1909,
    "idioma": "español (castellano de 1909)",
    "licencia": "Dominio público",
    "licencia_corta": "dominio público",
    "fuente": "eBible.org, traducción spaRV1909",
    "url": "https://ebible.org/spaRV1909/",
    "descarga": "https://ebible.org/Scriptures/spaRV1909_usfm.zip",
    "evidencia_licencia": "La página de derechos del texto (copr.htm) y el catálogo translations.csv de eBible.org declaran «Public Domain / Dominio Público» y «Redistributable: True».",
    "fecha_consulta": "2026-12-01",
    "contenido": "Solo los versículos citados por las clases de Religión (sources/religion-programas.json); no es la Biblia completa.",
}


def references() -> list[str]:
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    found: list[str] = []

    def walk(node):
        if isinstance(node, dict):
            if "referencias" in node:
                found.extend(node["referencias"])
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(data)
    return found


BS = re.escape(chr(92))  # la barra invertida de los marcadores USFM
BS_ONE = chr(92) + "1"  # referencia al primer grupo capturado


def clean(text: str) -> str:
    text = re.sub(BS + r"f .*?" + BS + r"f\*", "", text)
    text = re.sub(BS + r"x .*?" + BS + r"x\*", "", text)
    text = re.sub(BS + r"w ([^|" + BS + r"]*)\|[^" + BS + r"]*" + BS + r"w\*", BS_ONE, text)
    text = re.sub(BS + r"[a-z0-9]+\*?", "", text)
    return re.sub(r"\s+", " ", text).strip()


SKIP = tuple(chr(92) + marker for marker in ("c", "id", "h", "toc", "mt", "s", "r", "d "))


def parse_usfm(raw: str) -> dict[int, dict[int, str]]:
    chapters: dict[int, dict[int, str]] = {}
    chapter = verse = None
    for line in raw.splitlines():
        m = re.match(BS + r"c (\d+)", line)
        if m:
            chapter, verse = int(m.group(1)), None
            continue
        m = re.match(BS + r"v (\d+)(?:-\d+)?\s*(.*)", line)
        if m and chapter:
            verse = int(m.group(1))
            chapters.setdefault(chapter, {})[verse] = m.group(2)
            continue
        if chapter and verse and line.strip() and not line.startswith(SKIP):
            chapters[chapter][verse] += " " + re.sub("^" + BS + r"[a-z0-9]+\s*", "", line)
    return {c: {v: clean(t) for v, t in vs.items()} for c, vs in chapters.items()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    args = ap.parse_args()
    needed = rb.needed_segments(references())
    sha = hashlib.sha256(Path(args.zip).read_bytes()).hexdigest()
    books: dict[str, dict] = {}
    gaps: list[str] = []
    with zipfile.ZipFile(args.zip) as z:
        for name in z.namelist():
            m = re.match(r"\d+-([0-9A-Z]{3})spaRV1909\.usfm$", name)
            if not m or m.group(1) not in needed:
                continue
            code = m.group(1)
            chapters = parse_usfm(z.read(name).decode("utf-8-sig"))
            keep: dict[str, dict[str, str]] = {}
            for chapter, verses in chapters.items():
                for verse, text in verses.items():
                    if not rb.covers(needed[code], chapter, verse):
                        continue
                    if text:
                        keep.setdefault(str(chapter), {})[str(verse)] = text
                    else:  # versículo vacío en la fuente: se registra, no se inventa
                        gaps.append(f"{code} {chapter}:{verse}")
            books[code] = keep
    meta = dict(META, sha256_zip=sha, versiculos_vacios_en_la_fuente=sorted(set(gaps)))
    out = ROOT / "sources" / "biblia" / "reina-valera-1909.json"
    lines = [json.dumps(meta, ensure_ascii=False)]
    body = ",\n".join(f"{json.dumps(code)}:{json.dumps(books[code], ensure_ascii=False, separators=(',', ':'))}" for code in sorted(books))
    out.write_text('{"meta":' + lines[0] + ',\n"books":{\n' + body + "\n}}\n", encoding="utf-8", newline="\n")
    total = sum(len(v) for b in books.values() for v in b.values())
    print(f"libros {len(books)}, versículos {total}, bytes {out.stat().st_size}")


if __name__ == "__main__":
    main()
