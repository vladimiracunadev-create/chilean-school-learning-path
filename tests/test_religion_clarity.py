"""Claridad pedagógica de cada clase de Religión: lo esencial primero, bloques con nombre y plegables explícitos."""
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"
ARTICLE = re.compile(r'<article class="lesson[^"]*" id="([^"]+)"(.*?)</article>', re.S)
BLOCKS = ("docente", "clase", "cuaderno", "evaluacion", "apoyo")
# Cada pieza de contenido de la clase debe seguir presente (solo cambió su presentación).
PIECES = ("Propósito docente:", "Materiales y preparación", "Recurso listo para usar", "Consigna exacta",
          "Referencia para modelar y corregir", "Preparación docente", "Cuaderno del estudiante",
          "Ticket de salida · 10 min", "Criterios observables", "Pauta de evaluación de cuatro niveles",
          "Distribución de 45 minutos", "Decisión posterior:", "Si dispone de 45 minutos:", "Apoyo:", "Profundización:",
          "Tarea breve y flexible", "Actividades complementarias", "Control de dificultades con acciones",
          "Coordinación profesional:")
STEPS = ("Inicio", "Modelado", "Práctica guiada", "Desempeño individual")
FOLDS = ("Pauta de evaluación de cuatro niveles", "Distribución de 45 minutos", "Actividades complementarias", "Control de dificultades", "Cuaderno del estudiante")


class ReligionClarityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lessons = []
        for page in sorted(SITE.glob("classes/religion-*/*/*.html")):
            text = page.read_text(encoding="utf-8")
            for lesson_id, body in ARTICLE.findall(text):
                cls.lessons.append((page, lesson_id, body, text))

    def test_there_are_lessons_of_several_religions(self):
        self.assertGreaterEqual(len(self.lessons), 710)
        self.assertGreaterEqual(len({p.parent.name for p, *_ in self.lessons}), 2)

    def test_every_lesson_opens_with_the_essentials_card(self):
        for page, lid, body, _ in self.lessons:
            where = f"{page.name}#{lid}"
            self.assertEqual(body.count('class="lesson-essential"'), 1, where)
            self.assertLess(body.index("Lo esencial de esta clase"), body.index('class="lesson-block'), where)
            card = body[body.index('class="lesson-essential"'):body.index("</section>", body.index('class="lesson-essential"'))]
            self.assertIn("Meta para estudiantes", card, where)
            self.assertIn("Ticket de salida", card, where)
            self.assertEqual(len(re.findall(r'href="#[^"]+-paso-\d"', card)), 4, where)
            for target in re.findall(r'href="#([^"]+)"', card):
                self.assertIn(f'id="{target}"', body, f"{where}: enlace roto #{target}")

    def test_blocks_are_named_labelled_and_in_logical_order(self):
        for page, lid, body, _ in self.lessons:
            where = f"{page.name}#{lid}"
            positions = [body.find(f'id="{lid}-{b}"') for b in BLOCKS]
            self.assertTrue(all(p >= 0 for p in positions), f"{where}: faltan bloques")
            self.assertEqual(positions, sorted(positions), f"{where}: bloques desordenados")
            self.assertIn("Para el docente", body, where)
            self.assertIn("Para el estudiante", body, where)
            self.assertEqual(len(re.findall(r'class="lesson-step"', body)), 4, where)
            for step in STEPS:
                self.assertRegex(body, rf'class="step-n">Paso \d</span> {step} · \d+ min', where)

    def test_long_blocks_are_collapsible_details_with_explicit_titles(self):
        for page, lid, body, _ in self.lessons:
            where = f"{page.name}#{lid}"
            summaries = re.findall(r'<details class="lesson-fold[^"]*"[^>]*><summary>(.*?)</summary>', body, re.S)
            self.assertGreaterEqual(len(summaries), 4, where)
            joined = " | ".join(summaries)
            for fold in FOLDS:
                self.assertIn(fold, joined, where)

    def test_no_content_was_lost(self):
        for page, lid, body, _ in self.lessons:
            for piece in PIECES:
                self.assertIn(piece, body, f"{page.name}#{lid}: falta «{piece}»")

    def test_print_opens_collapsed_blocks_and_pager_script_handles_it(self):
        css = (SITE / "styles.css").read_text(encoding="utf-8")
        self.assertIn(".source-fold:not([open])>.fold-body{display:block!important", css)
        self.assertRegex(css, r"@media print\{[^@]*\.lesson-fold:not\(\[open\]\)>\.fold-body\{display:block")
        js = (SITE / "lesson-pager.js").read_text(encoding="utf-8")
        self.assertIn("beforeprint", js)
        self.assertIn("afterprint", js)

    def test_lessons_still_have_previous_and_next_buttons(self):
        for page, lid, body, _ in self.lessons:
            self.assertEqual(body.count('class="nav-next'), 2, f"{page.name}#{lid}")
            self.assertIn('class="nav-guide"', body)

    def test_no_navigation_box_is_empty(self):
        for page, lid, body, _ in self.lessons:
            for m in re.finditer(r'class="(?:nav-(?:prev|next)|route-(?:before|after))[^"]*is-edge"', body):
                self.assertIn("<strong>", body[m.end():m.end() + 200], f"recuadro vacío en {page.name}#{lid}")

    def test_lesson_and_navigation_come_before_the_source_panels(self):
        seen = set()
        for page, lid, body, text in self.lessons:
            if page in seen:
                continue
            seen.add(page)
            fold = text.index('<details class="source-fold"')
            for marker in ('class="lesson-essential"', 'class="nav-next', 'class="class-index"', 'class="nav-guide"'):
                self.assertLess(text.index(marker), fold, f"{page.name}: {marker} debe ir antes del bloque de fuente")
            self.assertLess(text.index("<h1>"), text.index("data-lesson-pager"), page.name)
            inside = text[fold:text.index("</details>", fold)]
            for panel in ('class="oa-panel"', "Derechos y procedencia", "Trazabilidad HTML", "Qué se espera aprender"):
                self.assertIn(panel, inside, f"{page.name}: falta {panel} dentro de «Sobre este objetivo y su fuente»")
                self.assertNotIn(panel, text[:fold], f"{page.name}: {panel} no debe ir antes de la clase")
            hero = text[text.index('class="lesson-hero'):text.index("data-lesson-pager")]
            self.assertIn("Sin aprobación ni revisión de la autoridad religiosa", hero, page.name)
            self.assertIn("Sobre este objetivo y su fuente", inside[:200], page.name)


if __name__ == "__main__":
    unittest.main()
