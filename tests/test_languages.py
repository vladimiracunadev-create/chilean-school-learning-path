"""Idiomas (Fase E): cifras por nivel, navegación clase por clase y puerta de entrada."""
import json
import re
import sys
import unittest
from collections import defaultdict
from pathlib import Path

from test_religion_entry import INDEX, SITE, target_exists
from test_religion_navigation import ARTICLE, NAV, resolve

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
CATALOG = json.loads((ROOT / "curriculum/catalog.json").read_text(encoding="utf-8"))
CLASSES = [i for i in CATALOG["classes"] if i["coverage"] == "idiomas-optativo"]
SOURCE = json.loads((ROOT / "sources/idiomas-programas.json").read_text(encoding="utf-8"))


class LanguageTests(unittest.TestCase):
    def test_published_levels_match_the_planned_class_count(self):
        counts = defaultdict(int)
        for item in CLASSES:
            counts[(item["subject_slug"], item["course_slug"].removeprefix("idiomas-"))] += 1
        self.assertIn(("frances", "5-basico"), counts)
        self.assertIn(("frances", "3-medio"), counts)
        self.assertIn(("frances", "1-medio"), counts)
        self.assertIn(("frances", "7-basico"), counts)
        self.assertIn(("frances", "6-basico"), counts)
        for (language, level), count in counts.items():
            self.assertEqual(count, SOURCE["plan"][language][level], (language, level))
        self.assertEqual(sum(SOURCE["plan"]["frances"].values()), 860)

    def test_grade_seven_follows_the_program_skill_split(self):
        units = SOURCE["cursos"]["7-basico"]["frances"]["unidades"]
        skills = [c["habilidad"] for u in units for m in u["modulos"] for c in m["clases"]]
        self.assertEqual([skills.count(s) for s in ("Comprensión auditiva", "Comprensión lectora", "Expresión oral", "Expresión escrita")], [30, 24, 30, 36])

    def test_1_medio_follows_the_program_skill_split(self):
        units = SOURCE["cursos"]["1-medio"]["frances"]["unidades"]
        skills = [c["habilidad"] for u in units for m in u["modulos"] for c in m["clases"]]
        self.assertEqual([skills.count(s) for s in ("Comprensión auditiva", "Comprensión lectora", "Expresión oral", "Expresión escrita")], [30, 30, 36, 24])

    def test_3_medio_follows_the_program_skill_split(self):
        units = SOURCE["cursos"]["3-medio"]["frances"]["unidades"]
        skills = [c["habilidad"] for u in units for m in u["modulos"] for c in m["clases"]]
        self.assertEqual([skills.count(s) for s in ("Comprensión auditiva", "Comprensión lectora", "Expresión oral", "Expresión escrita")], [24, 60, 12, 24])

    def test_every_class_has_a_full_notebook(self):
        import student_lessons as sl
        sl.load_all()
        for item in CLASSES:
            content = sl.REGISTRY.get((item["oa_code"], item["lesson"]))
            self.assertIsNotNone(content, (item["oa_code"], item["lesson"]))
            self.assertGreaterEqual(len(sl.closed_exercises(content)), 12)
            self.assertGreaterEqual(len(content["worked"]), 2)

    def test_every_class_is_walked_once_in_both_directions(self):
        courses = defaultdict(dict)
        for page in sorted(SITE.glob("classes/idiomas-*/*/*.html")):
            text = page.read_text(encoding="utf-8")
            self.assertIn("data-lesson-pager", text, page.name)
            for lesson_id, body in ARTICLE.findall(text):
                navs = NAV.findall(body)
                self.assertEqual(len(navs), 2, f"{page.name} {lesson_id}: botones arriba y abajo")
                self.assertIn("Lo esencial de esta clase", body)
                self.assertRegex(body, r"Clase \d+ de \d+</strong> del curso")
                prev = re.search(r'<a class="nav-prev[^"]*" href="([^"]*)"', navs[0])
                nxt = re.search(r'<a class="nav-next[^"]*" href="([^"]*)"', navs[0])
                key = (page.relative_to(SITE).as_posix(), lesson_id)
                courses[(page.parent.parent.name, page.parent.name)][key] = (
                    resolve(key[0], prev.group(1)) if prev else None, resolve(key[0], nxt.group(1)))
        self.assertEqual(sum(len(v) for v in courses.values()), len(CLASSES))
        for where, lessons in courses.items():
            firsts = [k for k, (p, _n) in lessons.items() if p is None]
            self.assertEqual(len(firsts), 1, where)
            seen, current = [], firsts[0]
            while current in lessons:
                self.assertNotIn(current, seen, f"{where}: ciclo")
                seen.append(current)
                following = lessons[current][1]
                if following in lessons:
                    self.assertEqual(lessons[following][0], current, f"{where}: «anterior» no deshace «siguiente»")
                current = following
            self.assertEqual(len(seen), len(lessons), f"{where}: «siguiente» no visita todo")
            self.assertTrue(current[0].startswith("docs/idiomas/"), f"{where}: la última vuelve a la guía")

    def test_home_door_hub_guides_and_dictionary(self):
        self.assertIn('href="docs/idiomas/index.html">Idiomas</a>', INDEX)
        self.assertEqual(INDEX.count('class="button primary hero-idiomas"'), 1)
        section = INDEX[INDEX.index('<section class="religion-entry language-entry"'):INDEX.index("<!-- /LANG:entry -->")]
        start = re.search(r'<a class="button primary" href="([^"]+)">Empezar', section).group(1)
        self.assertTrue(target_exists("index.html", start), start)
        levels = sorted({i["course_slug"].removeprefix("idiomas-") for i in CLASSES if i["subject_slug"] == "frances"})
        for name in ("idioma-frances", *(f"{level}-frances" for level in levels)):
            page = SITE / "docs/idiomas" / f"{name}.html"
            text = page.read_text(encoding="utf-8")
            button = re.search(r'class="button primary doc-cta-link" href="([^"]+)">▶ Empezar', text)
            self.assertIsNotNone(button, name)
            self.assertTrue(target_exists(page.relative_to(SITE).as_posix(), button.group(1)), name)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for level in levels:
            self.assertTrue((SITE / f"docs/diccionarios/{level}/frances.html").is_file(), level)
            self.assertIn(f"diccionarios/{level}/frances.md", readme)


if __name__ == "__main__":
    unittest.main()
