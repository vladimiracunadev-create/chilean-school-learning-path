"""Pasajes bíblicos de Religión: toda referencia se interpreta, el banco es exacto, y cada clase muestra su pasaje."""
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import religion_bible as rb  # noqa: E402

SOURCE = json.loads((ROOT / "sources" / "religion-programas.json").read_text(encoding="utf-8"))
SITE = ROOT / "site"
ARTICLE = re.compile(r'<article class="lesson[^"]*" id="([^"]+)"(.*?)</article>', re.S)
CREDO_DIR = {"religion-catolica": "CAT", "religion-evangelica": "EVA", "religion-ortodoxa": "ORT", "religion-bahai": "BAH"}


def classes():
    """[(credo, referencias)] de las clases de Religión, en el orden del programa."""
    found = []

    def walk(node, credo=None):
        if isinstance(node, dict):
            for key, value in node.items():
                walk(value, key if key in CREDO_DIR.values() else credo)
            if "referencias" in node:
                found.append((credo, node["referencias"]))
        elif isinstance(node, list):
            for value in node:
                walk(value, credo)

    walk(SOURCE["cursos"])
    return found


CLASSES = classes()
ALL_REFS = sorted({r for _, refs in CLASSES for r in refs})


class ParserTests(unittest.TestCase):
    def test_formas_de_escribir(self):
        cases = {
            "Génesis 1:26-31": ("GEN", [(1, 26, 31)]),
            "Génesis 1,26-31": ("GEN", [(1, 26, 31)]),
            "Génesis 1,27.31": ("GEN", [(1, 27, 27), (1, 31, 31)]),
            "1 Corintios 12,14-26": ("1CO", [(12, 14, 26)]),
            "Gálatas 5,1.13": ("GAL", [(5, 1, 1), (5, 13, 13)]),
            "Juan 3:16": ("JHN", [(3, 16, 16)]),
            "Mateo 5-7": ("MAT", [(5, None, None), (6, None, None), (7, None, None)]),
            "Hechos 13:2-14:28": ("ACT", [(13, 2, 10**4), (14, 1, 28)]),
            "Judas 20-23": ("JUD", [(1, 20, 20 + 3)]),
            "Salmos 119:105": ("PSA", [(119, 105, 105)]),
            "san Mateo 6,9-13": ("MAT", [(6, 9, 13)]),
        }
        for text, (code, segments) in cases.items():
            with self.subTest(text):
                parsed_code, parsed = rb.parse(text)
                self.assertEqual(parsed_code, code)
                self.assertEqual(parsed, segments)

    def test_salmo_catolico_y_oseas_se_ajustan(self):
        self.assertEqual(rb.parse("Salmo 8,4-10")[1], [(8, None, None)])  # salmo completo
        self.assertEqual(rb.parse("Oseas 2,21-22")[1], [(2, 19, 20)])  # numeración hebrea -> Reina-Valera
        self.assertEqual(rb.parse("Salmo 8:4-9")[1], [(8, 4, 9)])  # forma con dos puntos: ya es Reina-Valera

    def test_rechaza_lo_que_no_entiende(self):
        for text in ("Mateo", "Tercer Libro 4:5", "Mateo 5:x"):
            with self.subTest(text), self.assertRaises(rb.RefError):
                rb.classify(text)

    def test_deuterocanonico_se_declara(self):
        self.assertEqual(rb.classify("Sabiduría 11,24")[0], "deuterocanonica")


class ReferencesTests(unittest.TestCase):
    def test_las_969_clases(self):
        self.assertEqual(len(CLASSES), 969)

    def test_ninguna_referencia_queda_sin_clasificar_ni_sin_resolver(self):
        problems = []
        for reference in ALL_REFS:
            try:
                kind, reason = rb.classify(reference)
                if kind == "biblia":
                    self.assertTrue(rb.resolve(reference), reference)
                else:
                    self.assertTrue(reason, reference)  # lo que no se incluye siempre tiene su razón
            except (rb.RefError, AssertionError) as error:
                problems.append(f"{reference}: {error}")
        self.assertEqual(problems, [], "\n".join(problems[:20]))

    def test_bahai_no_cita_biblia(self):
        bahai = [r for credo, refs in CLASSES if credo == "BAH" for r in refs]
        self.assertTrue(bahai)
        self.assertFalse([r for r in bahai if rb.classify(r)[0] == "biblia"])


class BankTests(unittest.TestCase):
    def test_licencia_registrada(self):
        meta = rb.meta()
        for key in ("nombre", "anio", "fuente", "url", "licencia", "licencia_corta", "evidencia_licencia", "fecha_consulta", "sha256_zip"):
            self.assertTrue(meta.get(key), key)
        self.assertEqual(meta["licencia"], "Dominio público")
        self.assertEqual(meta["anio"], 1909)

    def test_el_banco_tiene_exactamente_lo_que_citan_las_clases(self):
        needed = rb.needed_segments([r for _, refs in CLASSES for r in refs])
        expected = set()
        for code, segments in needed.items():
            for chapter, verses in rb.bank()["books"].get(code, {}).items():
                for verse in verses:
                    if rb.covers(segments, int(chapter), int(verse)):
                        expected.add((code, int(chapter), int(verse)))
        actual = {(code, int(c), int(v)) for code, chapters in rb.bank()["books"].items() for c, vs in chapters.items() for v in vs}
        self.assertEqual(actual - expected, set(), "versículos que ninguna clase cita")
        self.assertEqual(set(rb.bank()["books"]) - set(needed), set(), "libros que ninguna clase cita")
        for code in needed:  # lo pedido está completo
            for chapter, start, end in needed[code]:
                book = rb.bank()["books"][code][str(chapter)]
                self.assertIn(str(start if start else 1), book, f"{code} {chapter}:{start}")

    def test_los_textos_no_traen_marcas_de_formato(self):
        for code, chapters in rb.bank()["books"].items():
            for chapter, verses in chapters.items():
                for verse, text in verses.items():
                    self.assertTrue(text.strip(), f"{code} {chapter}:{verse} vacío")
                    self.assertNotRegex(text, r"[\\|]|strong=", f"{code} {chapter}:{verse}")


class CatholicBankTests(unittest.TestCase):
    CAT_REFS = sorted({r for credo, refs in CLASSES if credo == "CAT" for r in refs if rb.classify(r)[0] != "otra"})

    def test_todas_las_referencias_catolicas_tienen_texto_incluidas_las_deuterocanonicas(self):
        self.assertEqual(sorted(rb.catholic_bank()["referencias"]), self.CAT_REFS)
        for reference in self.CAT_REFS:
            self.assertTrue(rb.resolve_catholic(reference), reference)
        self.assertEqual([v[1] for v in rb.resolve_catholic("Sabiduría 11,24-26")], [25, 26, 27])

    def test_cada_versiculo_publicado_fue_cotejado_y_lleva_sus_correcciones(self):
        review = json.loads((ROOT / "sources" / "biblia" / "torres-amat-cotejo.json").read_text(encoding="utf-8"))
        seen = set(review["revisados"])
        books = rb.catholic_bank()["books"]
        published = {f"{code} {c}:{v}": t for code, chs in books.items() for c, vs in chs.items() for v, t in vs.items()}
        self.assertEqual(set(published) - seen, set())
        for fix in review["correcciones"]:
            if fix["ref"] in published:
                self.assertEqual(published[fix["ref"]], fix["despues"], fix["ref"])
        for key, value in published.items():
            self.assertTrue(value.strip(), key)
            self.assertNotRegex(value, r"[\\|<>]", key)

    def test_licencia_y_numeracion(self):
        meta = rb.meta("CAT")
        for key in ("nombre", "edicion", "fuente", "url", "licencia", "evidencia_licencia", "fecha_consulta", "sha256_json"):
            self.assertTrue(meta.get(key), key)
        self.assertEqual(meta["licencia"], "Dominio público")
        self.assertIn("es el salmo 18", rb.passages_markdown("CAT", ["Salmo 19,2-5"]))


class RenderedTests(unittest.TestCase):
    def test_bloque_html_y_markdown(self):
        html_block = rb.passages_html("EVA", ["Juan 3:16"])
        for expected in ("El pasaje de esta clase", "Juan 3:16", "Reina-Valera 1909, dominio público", "traducción antigua"):
            self.assertIn(expected, html_block)
        markdown = rb.passages_markdown("CAT", ["Salmo 19,2-5"])
        self.assertIn("El pasaje de esta clase", markdown)
        self.assertIn("Torres Amat (edición de Barcelona, 1883-1884), dominio público", markdown)
        self.assertNotIn("Reina-Valera", markdown)
        self.assertEqual(rb.passages_html("BAH", ["Juan 3:16"]), "")
        self.assertEqual(rb.passages_html("EVA", ["Catecismo de la Iglesia Católica 253-255"]), "")

    def test_pasajes_largos_se_pliegan_y_al_imprimir_se_abren(self):
        block = rb.passages_html("EVA", ["Mateo 5-7"])
        self.assertIn("passage-more", block)
        css = (SITE / "styles.css").read_text(encoding="utf-8")
        self.assertRegex(css, r"@media print\{\.passage-block\{[^}]*\}\.passage-long \.passage-text\{max-height:none!important")

    def test_cada_clase_con_pasaje_lo_muestra_en_su_pagina(self):
        if not any(SITE.glob("classes/religion-*/*/*.html")):
            self.skipTest("el sitio aún no está generado")
        expected = Counter()
        for credo, refs in CLASSES:
            kinds = {"biblia", "deuterocanonica"} if credo == "CAT" else {"biblia"}
            if any(rb.classify(r)[0] in kinds for r in refs):
                expected[credo] += 1
        shown, articles = Counter(), 0
        for page in SITE.glob("classes/religion-*/*/*.html"):
            credo = CREDO_DIR[page.parent.name]
            for _, body in ARTICLE.findall(page.read_text(encoding="utf-8")):
                articles += 1
                blocks = body.count('class="passage-block"')
                self.assertLessEqual(blocks, 1)
                if blocks:
                    shown[credo] += 1
                    if credo == "CAT":
                        self.assertIn("Torres Amat (edición de Barcelona, 1883-1884), dominio público", body)
                        self.assertIn("traducción católica antigua", body)
                        self.assertNotIn("Reina-Valera", body)
                    else:
                        self.assertIn("Reina-Valera 1909, dominio público", body)
                        self.assertIn("traducción antigua", body)
        self.assertEqual(articles, 969)
        self.assertEqual(shown, expected)
        self.assertEqual(shown["BAH"], 0)
        self.assertEqual(sum(shown.values()), 815)


if __name__ == "__main__":
    unittest.main()
