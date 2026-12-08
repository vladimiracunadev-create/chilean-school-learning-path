"""Fase D: Religión en cursos propios y optativos."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import grade_religion_lessons as rel  # noqa: E402
import student_lessons as sl  # noqa: E402
CATALOG = json.loads((ROOT / "curriculum/catalog.json").read_text(encoding="utf-8"))
CLASSES = [item for item in CATALOG["classes"] if (rel.MIN_ORDER <= item["course_order"] <= rel.MAX_ORDER)]


class ReligionSourceTests(unittest.TestCase):
    def test_codes_and_levels(self):
        self.assertEqual(rel.objective_code("CAT", "1B", 3), "REL-CAT-1B-OAR-03")
        self.assertEqual(rel.objective_code("EVA", "4M", 0), "REL-EVA-4M-OAR-00")
        with self.assertRaises(ValueError):
            rel.objective_code("XXX", "1B", 1)
        self.assertEqual(len(rel.LEVELS), 12)
        self.assertEqual(sorted(rel.ORDERS), list(range(21, 33)))

    def test_first_grade_dosage_follows_programs(self):
        catholic = [e for e in rel.ENTRIES.values() if e["tag"] == "1B" and e["credo"] == "CAT"]
        evangelical = sorted((e for e in rel.ENTRIES.values() if e["tag"] == "1B" and e["credo"] == "EVA"), key=lambda e: e["item"]["numero"])
        self.assertEqual(sorted(e["item"]["numero"] for e in catholic), [1, 2, 3, 4, 5])
        self.assertTrue(all(e["count"] == 6 for e in catholic))
        self.assertEqual([e["count"] for e in evangelical], [5, 7, 3, 9, 8, 7])

    def test_second_grade_dosage_follows_programs(self):
        catholic = [e for e in rel.ENTRIES.values() if e["tag"] == "2B" and e["credo"] == "CAT"]
        evangelical = sorted((e for e in rel.ENTRIES.values() if e["tag"] == "2B" and e["credo"] == "EVA"), key=lambda e: e["item"]["numero"])
        self.assertEqual(sorted(e["item"]["numero"] for e in catholic), [1, 2, 3, 4, 5])
        self.assertTrue(all(e["count"] == 6 for e in catholic))
        self.assertEqual([e["item"]["numero"] for e in evangelical], [0, 1, 2, 3, 4])
        self.assertEqual([e["count"] for e in evangelical], [3, 6, 9, 10, 10])

    def test_third_and_fourth_grade_dosage_follows_programs(self):
        for tag, topics in (("3B", [3, 5, 11, 7, 12]), ("4B", [3, 8, 7, 6, 7])):
            catholic = [e for e in rel.ENTRIES.values() if e["tag"] == tag and e["credo"] == "CAT"]
            evangelical = sorted((e for e in rel.ENTRIES.values() if e["tag"] == tag and e["credo"] == "EVA"), key=lambda e: e["item"]["numero"])
            self.assertEqual(sorted(e["item"]["numero"] for e in catholic), [1, 2, 3, 4, 5, 6], tag)
            self.assertTrue(all(e["count"] == 6 for e in catholic), tag)
            self.assertEqual([e["item"]["numero"] for e in evangelical], [0, 1, 2, 3, 4], tag)
            self.assertEqual([e["count"] for e in evangelical], topics, tag)

    def test_secondary_dosage_follows_catholic_program(self):
        for tag in ("1M", "2M", "3M", "4M"):
            entries = [e for e in rel.ENTRIES.values() if e["tag"] == tag and e["credo"] == "CAT"]
            self.assertEqual(sorted(e["item"]["numero"] for e in entries), [1, 2, 3, 4, 5, 6], tag)
            self.assertTrue(all(e["count"] == 6 for e in entries), tag)

    def test_secondary_evangelical_dosage_follows_2020_program(self):
        topics = {"1M": [5, 11, 11], "2M": [5, 5, 10, 6, 5], "3M": [5, 4, 10, 10], "4M": [10, 6, 4, 5, 5]}
        for tag, counts in topics.items():
            entries = sorted((e for e in rel.ENTRIES.values() if e["tag"] == tag and e["credo"] == "EVA"), key=lambda e: e["item"]["numero"])
            self.assertEqual([e["item"]["numero"] for e in entries], list(range(1, len(counts) + 1)), tag)
            self.assertEqual([e["count"] for e in entries], counts, tag)
            program = rel.program_for("EVA", tag)
            self.assertIn("2020", program["documento"], tag)
            self.assertNotEqual(program["url"], rel.PROGRAMS["EVA"]["url"], tag)

    def test_orthodox_dosage_follows_decree_145_of_1988(self):
        self.assertEqual(rel.objective_code("ORT", "5B", 1), "REL-ORT-5B-OAR-01")
        counts = {}
        for entry in rel.ENTRIES.values():
            if entry["credo"] == "ORT":
                counts[entry["tag"]] = entry["count"]
        # una clase por objetivo específico del decreto; 4.º (José y Moisés) y 5.º (siete sacramentos) se dividen en dos
        self.assertEqual(counts, {"1B": 4, "2B": 3, "3B": 4, "4B": 5, "5B": 5, "6B": 5, "7B": 6, "8B": 5})
        self.assertEqual(sum(counts.values()), 37)
        self.assertEqual(rel.PROGRAMS["ORT"]["url"], "https://www.bcn.cl/leychile/navegar?idNorma=130833")

    def test_bahai_dosage_follows_decree_266_of_1991(self):
        """El decreto bahá'í solo cubre Enseñanza Media: unidades 3, 3, 4 y 5; una clase por contenido oficial (20, 15, 33 y 37)."""
        self.assertEqual(rel.objective_code("BAH", "1M", 1), "REL-BAH-1M-OAR-01")
        expected = {"1M": (3, 20), "2M": (3, 15), "3M": (4, 33), "4M": (5, 37)}
        for tag, (units, classes) in expected.items():
            entries = sorted((e for e in rel.ENTRIES.values() if e["tag"] == tag and e["credo"] == "BAH"), key=lambda e: e["item"]["numero"])
            self.assertEqual([e["item"]["numero"] for e in entries], list(range(1, units + 1)), tag)
            self.assertEqual(sum(e["count"] for e in entries), classes, tag)
        self.assertFalse([e for e in rel.ENTRIES.values() if e["credo"] == "BAH" and e["tag"].endswith("B")])

    def test_every_class_has_references_and_every_unit_objective_is_used(self):
        for code, entry in rel.ENTRIES.items():
            for clase in entry["item"]["clases"]:
                self.assertTrue(clase["referencias"], code)
            if entry["credo"] in ("EVA", "ORT", "BAH"):
                used = {n for clase in entry["item"]["clases"] for n in clase["objetivos"]}
                self.assertEqual(used, set(range(1, len(entry["item"]["objetivos_unidad"]) + 1)), code)


class ReligionCatalogTests(unittest.TestCase):
    def test_religion_stays_out_of_common_levels(self):
        for item in CATALOG["classes"]:
            is_religion = item["oa_code"].startswith(rel.CODE_PREFIX)
            self.assertEqual(is_religion, (rel.MIN_ORDER <= item["course_order"] <= rel.MAX_ORDER), item["oa_code"])
            self.assertEqual(is_religion, item["coverage"] == rel.COVERAGE, item["oa_code"])
        self.assertEqual(len(CLASSES), sum(entry["count"] for entry in rel.ENTRIES.values()))

    def test_every_religion_class_is_developed_with_a_notebook(self):
        sl.load_all()
        for item in CLASSES:
            self.assertEqual(item["editorial_status"], "desarrollada", item["oa_code"])
            self.assertTrue((item["oa_code"], item["lesson"]) in sl.REGISTRY, f"sin cuaderno: {item['oa_code']} clase {item['lesson']}")

    def test_pages_declare_optional_subject_and_missing_religious_review(self):
        seen = set()
        for item in CLASSES:
            markdown = ROOT / item["path"].split("#")[0]
            if markdown in seen:
                continue
            seen.add(markdown)
            text = markdown.read_text(encoding="utf-8").replace("\n> ", " ")
            for token in ("optativa", "Decreto 924", "Sin aprobación ni revisión de la autoridad religiosa", "paráfrasis del proyecto"):
                self.assertIn(token, text, markdown.name)
            self.assertNotIn("proceden de Currículum Nacional", text)
            page = (ROOT / "site" / item["web_path"].split("#")[0]).read_text(encoding="utf-8")
            self.assertIn("sin revisión humana", page.lower())
            self.assertNotIn("texto oficial MINEDUC", page)

    def test_pages_show_one_lesson_at_a_time_with_top_and_bottom_navigation(self):
        pages = {item["web_path"].split("#")[0] for item in CLASSES}
        for web in pages:
            page = (ROOT / "site" / web).read_text(encoding="utf-8")
            lessons = page.count('<article class="lesson')
            self.assertEqual(page.count("data-lesson-pager"), 1, web)
            self.assertEqual(page.count("class-nav-top"), lessons, web)
            self.assertEqual(page.count("class-nav-rich"), lessons * 2, web)
            self.assertIn("lesson-pager.js", page, web)
            self.assertIn("Entrada de", page, web)
        css = (ROOT / "site/styles.css").read_text(encoding="utf-8")
        self.assertIn(".lesson-pager .lesson{display:none}", css)
        self.assertIn(".lesson-pager .lesson:is(:target,:has(:target))", css)
        self.assertIn("@media print{.lesson-pager .lesson{display:block!important}", css)

    def test_guides_exist_and_declare_limits(self):
        for item in CLASSES:
            guide = ROOT / "docs/religion" / f"{rel.guide_name(item['course_slug'], item['subject_slug'])}.md"
            text = guide.read_text(encoding="utf-8")
            self.assertIn("optativa", text)
            self.assertIn("no está aprobado ni revisado", text)
            self.assertIn("https://", text)

    def test_exercises_do_not_ask_for_personal_belief(self):
        sl.load_all()
        personal = re.compile(r"\b(tu familia|tus padres|tu iglesia|tu religión|tu fe|crees tú|tú crees)\b", re.I)
        for (code, number), content in sl.REGISTRY.items():
            if not code.startswith(rel.CODE_PREFIX):
                continue
            for question in sl.closed_exercises(content):
                self.assertIsNone(personal.search(question["q"]), f"{code} {number}: {question['q']}")


if __name__ == "__main__":
    unittest.main()
