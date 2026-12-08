import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import consultation_dictionaries as cd  # noqa: E402

PUBLISHED = [code for code in cd.LANGUAGES if cd.available(code)]


class ConsultationDictionaryTests(unittest.TestCase):
    def test_format_stages_and_no_repeats(self):
        self.assertTrue(PUBLISHED)
        minimum = {"a1": 500, "a2": 700, "b1": 1000}
        for code in PUBLISHED:
            self.assertEqual(cd.available(code), list(cd.STAGES), code)
            # load_language falla ante campos mal formados o entradas repetidas entre etapas.
            for stage, rows in cd.load_language(code).items():
                self.assertGreaterEqual(len(rows), minimum[stage], f"{code} {stage}")

    def test_every_published_file_matches_the_data_and_carries_the_notice(self):
        for code in PUBLISHED:
            stages = cd.load_language(code)
            for stage, rows in stages.items():
                path = cd.OUT / cd.LANGUAGES[code]["folder"] / f"{stage}.md"
                text = path.read_text(encoding="utf-8")
                self.assertEqual(text, cd.render(code, stage, rows, list(stages)))
                head = text.split("## Entradas")[0]
                for phrase in ("No se encontró un programa vigente del Mineduc", "07-12-2026", "sin revisión humana",
                               "Cómo lo implementan los colegios", "artículo 31"):
                    self.assertIn(phrase, head, f"{code} {stage}: {phrase}")

    def test_notice_link_index_and_portal(self):
        if cd.LINK_SIN_PROGRAMA:
            self.assertTrue((ROOT / "docs" / "IDIOMAS_SIN_PROGRAMA.md").exists())
        index = (ROOT / "docs" / "diccionarios" / "README.md").read_text(encoding="utf-8")
        portal = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
        self.assertIn("## Diccionarios de consulta", index)
        self.assertIn('id="diccionarios-consulta"', portal)
        self.assertIn("Diccionarios de consulta", (ROOT / "README.md").read_text(encoding="utf-8"))
        for code in PUBLISHED:
            folder = cd.LANGUAGES[code]["folder"]
            for stage in cd.STAGES:
                self.assertIn(f"consulta/{folder}/{stage}.md", index)
                self.assertIn(f"consulta/{folder}/{stage}.html", portal)


if __name__ == "__main__":
    unittest.main()
