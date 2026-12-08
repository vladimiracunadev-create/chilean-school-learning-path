"""Las cifras que declara la documentación deben salir de curriculum/catalog.json y de los cuadernos reales.

EPJA, Religión y Francés se cuentan siempre por course_slug (course_order se repite entre modalidades).
"""
from __future__ import annotations

import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import student_lessons  # noqa: E402

NUMBER = r"\d{1,3}(?:\.\d{3})+|\d+"


def num(text: str) -> int:
    return int(text.replace(".", ""))


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class DocCounterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        catalog = json.loads(read("curriculum/catalog.json"))
        cls.all = catalog["classes"]
        cls.developed = [c for c in cls.all if c["editorial_status"] == "desarrollada"]
        student_lessons.load_all()
        cls.without = [c for c in cls.developed if (c["oa_code"], c["lesson"]) not in student_lessons.REGISTRY]

    def where(self, test) -> list[dict]:
        return [c for c in self.developed if test(c["course_slug"])]

    def groups(self) -> dict[str, list[dict]]:
        school = re.compile(r"^(?:[1-8]-basico|[12]-medio|[34]-medio-fg)$")
        return {
            "común": self.where(lambda s: bool(school.match(s))),
            "HC": self.where(lambda s: s.endswith("-medio-hc")),
            "TP": self.where(lambda s: s.endswith("-medio-tp")),
            "EPJA": self.where(lambda s: s.startswith("epja-")),
            "Religión": self.where(lambda s: s.startswith("religion-")),
            "Francés": self.where(lambda s: s.startswith("idiomas-")),
        }

    def badge(self, alt: str) -> str:
        match = re.search(r"!\[%s\]\(https://img\.shields\.io/badge/([^?\s]+)" % re.escape(alt), read("README.md"))
        self.assertIsNotNone(match, f"falta la insignia «{alt}»")
        return unquote(match.group(1))

    def badge_classes(self, alt: str) -> int:
        match = re.search(r"-(%s)(?: de (?:%s))?(?:%%20| )clases" % (NUMBER, NUMBER), self.badge(alt))
        self.assertIsNotNone(match, f"la insignia «{alt}» no declara clases: {self.badge(alt)}")
        return num(match.group(1))

    def test_groups_cover_every_developed_class(self):
        self.assertEqual(sum(map(len, self.groups().values())), len(self.developed))

    def test_readme_badges(self):
        groups = self.groups()
        self.assertEqual(self.badge_classes("Total desarrollado"), len(self.developed))
        levels = {f"{n}° básico": f"{n}-basico" for n in range(1, 9)}
        levels.update({"1° medio": "1-medio", "2° medio": "2-medio", "3° medio": "3-medio-fg", "4° medio": "4-medio-fg"})
        for alt, slug in levels.items():
            with self.subTest(alt):
                self.assertEqual(self.badge_classes(alt), len(self.where(lambda s: s == slug)))
        for alt, key in {"Electivos HC": "HC", "Formación técnico-profesional": "TP", "Educación de Personas Jóvenes y Adultas": "EPJA", "Religión optativa": "Religión", "Francés optativo": "Francés"}.items():
            with self.subTest(alt):
                self.assertEqual(self.badge_classes(alt), len(groups[key]))

    def test_today_table_in_readme_and_roadmap(self):
        groups = self.groups()
        labels = {"1° básico a 4° medio": "común", "Electivos HC": "HC", "Especialidades técnico": "TP", "Educación de Personas": "EPJA", "Religión": "Religión", "Francés": "Francés"}
        for path in ("README.md", "ROADMAP.md"):
            section = read(path).split("### Qué hay hoy", 1)[1].split("<!-- /HOY -->", 1)[0]
            rows = {}
            for name, value in re.findall(r"^\| ([^|*]+?) \| (%s) \|" % NUMBER, section, re.M):
                key = next(v for k, v in labels.items() if name.startswith(k))
                rows[key] = num(value)
            with self.subTest(path):
                self.assertEqual(rows, {k: len(v) for k, v in groups.items()})
                total = re.search(r"^\| \*\*Total\*\* \| \*\*(%s)\*\* \|" % NUMBER, section, re.M)
                self.assertEqual(num(total.group(1)), len(self.developed))
                self.assertEqual(sum(rows.values()), len(self.developed))

    def test_cobertura_rows_add_up(self):
        text = read("docs/COBERTURA.md")
        rows = re.findall(r"^\| ([^|*]+?) \| (%s) \| (%s) \| (%s) \| (%s) \| (%s) \|$" % ((NUMBER,) * 5), text, re.M)
        total = re.search(r"^\| \*\*Total\*\* \|(.+)\|$", text, re.M)
        declared = [num(v.strip(" *")) for v in total.group(1).split("|")]
        names = [r[0] for r in rows]
        self.assertEqual([n for n, k in Counter(names).items() if k > 1], [], "filas repetidas")
        self.assertEqual([sum(num(r[i]) for r in rows) for i in range(1, 6)], declared)
        self.assertEqual(declared[1], len(self.all))
        self.assertEqual(declared[2], len(self.developed))

    def test_lessons_without_notebook_are_declared(self):
        pending = len(self.without)
        for path in ("README.md", "ROADMAP.md"):
            found = re.findall(r"(%s) clases desarrolladas todavía \*\*sin cuaderno" % NUMBER, read(path))
            with self.subTest(path):
                self.assertEqual([num(v) for v in found], [pending] if pending else [])
        summary = re.search(r"\*\*Resumen:\*\* (%s) de (%s) clases" % (NUMBER, NUMBER), read("docs/COBERTURA_ESTUDIANTE.md"))
        self.assertEqual((num(summary.group(1)), num(summary.group(2))), (len(self.developed) - pending, len(self.developed)))

    def test_modality_figures_in_docs_index(self):
        text = read("docs/README.md")
        groups = self.groups()
        epja = re.search(r"\(formacion-epja/README\.md\) \| (\d+) asignaturas, (%s) clases; cuaderno del estudiante en (%s)" % (NUMBER, NUMBER), text)
        self.assertEqual(num(epja.group(2)), len(groups["EPJA"]))
        missing = sum(1 for c in self.without if c["course_slug"].startswith("epja-"))
        self.assertEqual(num(epja.group(3)), len(groups["EPJA"]) - missing)
        religion = re.search(r"\(religion/README\.md\) \| (%s) clases" % NUMBER, text)
        self.assertEqual(num(religion.group(1)), len(groups["Religión"]))


if __name__ == "__main__":
    unittest.main()
