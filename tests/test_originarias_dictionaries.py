import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import originarias_dictionaries as originarias  # noqa: E402


class IndigenousDictionaryTests(unittest.TestCase):
    def test_dictionaries_are_sourced_licensed_and_published(self):
        items = originarias.load()
        index = (ROOT / "docs" / "diccionarios" / "README.md").read_text(encoding="utf-8")
        self.assertTrue(items)
        for item in items:
            self.assertIn(item["lengua"], originarias.LANGUAGES)
            self.assertIn(item["licencia"], ("CC BY-NC-SA", "Dominio público"))
            self.assertNotRegex(item["programa"], "colla|diaguita|interculturalidad|LI_7b_aymara")
            self.assertNotRegex(item["programa"], "^LCPOA_1b_(aymara|kawesqar|lickanantay|rapa-nui|yagan)$|^LCPOA_2b_aymara$")
            self.assertTrue(item["ficha"].startswith("https://www.curriculumnacional.cl/"))
            for word, meaning, _unit, page in item["entradas"]:
                self.assertTrue(word.strip() and meaning.strip() and page > 0, (item["programa"], word))
            path = f"{item['nivel']}/{item['lengua']}.md"
            published = (ROOT / "docs" / "diccionarios" / path).read_text(encoding="utf-8")
            self.assertEqual(published, originarias.render(item))
            self.assertIn("Sin revisión de hablantes", published)
            self.assertIn(path, index)


if __name__ == "__main__":
    unittest.main()
