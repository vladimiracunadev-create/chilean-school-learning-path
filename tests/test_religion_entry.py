"""Puerta de entrada a Religión: portada, menú, tarjeta por religión, guías con «Empezar» y aviso del explorador."""
import html
import json
import posixpath
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"
INDEX = (SITE / "index.html").read_text(encoding="utf-8")


def target_exists(page_rel: str, href: str) -> bool:
    path, _, anchor = href.partition("#")
    target = posixpath.normpath(posixpath.join(posixpath.dirname(page_rel), path)) if path else page_rel
    file = SITE / target
    if not file.is_file():
        return False
    return not anchor or f'id="{anchor}"' in file.read_text(encoding="utf-8")


def religions_in_catalog():
    catalog = json.loads((SITE / "catalog.json").read_text(encoding="utf-8"))
    found = {}
    for item in catalog["classes"]:
        if item["course"].startswith("Religión (optativa)"):
            found.setdefault(item["subject"], set()).add(item["course"])
    return found


class ReligionEntryTests(unittest.TestCase):
    def test_home_menu_links_to_religion(self):
        nav = INDEX[INDEX.index('<div class="nav-links">'):INDEX.index("</div>", INDEX.index('<div class="nav-links">'))]
        self.assertIn('href="docs/religion/index.html"', nav)

    def test_hero_has_a_direct_button_to_the_religion_cards(self):
        hero = INDEX[INDEX.index('<div class="hero-actions">'):INDEX.index("</div>", INDEX.index('<div class="hero-actions">'))]
        self.assertIn('href="#religion"', hero)
        self.assertIn('id="religion"', INDEX)

    def test_home_note_links_to_the_religion_index(self):
        note = re.search(r'<p class="religion-note">(.*?)</p>', INDEX, re.S)
        self.assertIsNotNone(note)
        self.assertIn('href="docs/religion/index.html"', note.group(1))

    def test_home_has_one_card_per_published_religion_with_a_valid_start(self):
        religions = religions_in_catalog()
        self.assertGreaterEqual(len(religions), 4, "deben existir al menos las cuatro religiones publicadas")
        section = INDEX[INDEX.index('<section class="religion-entry"'):INDEX.index("<!-- /REL:entry -->")]
        cards = re.findall(r'<article class="religion-card">(.*?)</article>', section, re.S)
        self.assertEqual(len(cards), len(religions), "una tarjeta por religión del catálogo")
        for subject in religions:
            card = next((c for c in cards if f"<h3>{html.escape(subject)}</h3>" in c), None)
            self.assertIsNotNone(card, f"falta la tarjeta de {subject}")
            self.assertRegex(card, r"[\d.]+ clases")
            start = re.search(r'<a class="button primary" href="([^"]+)">Empezar', card).group(1)
            self.assertTrue(target_exists("index.html", start), f"{subject}: «Empezar» apunta a {start}")
            hub = re.search(r'href="(docs/religion/credo-[^"]+\.html)"', card).group(1)
            self.assertTrue(target_exists("index.html", hub), f"{subject}: falta {hub}")

    def test_every_creed_hub_and_level_guide_has_a_start_button(self):
        docs = SITE / "docs" / "religion"
        hubs = sorted(docs.glob("credo-*.html"))
        guides = [p for p in docs.glob("*-religion-*.html")]
        self.assertGreaterEqual(len(hubs), 4)
        self.assertEqual(len(guides), sum(len(c) for c in religions_in_catalog().values()))
        for page in hubs + guides:
            text = page.read_text(encoding="utf-8")
            rel = page.relative_to(SITE).as_posix()
            button = re.search(r'<p class="doc-cta"><a class="button primary doc-cta-link" href="([^"]+)">▶ Empezar', text)
            self.assertIsNotNone(button, f"{page.name}: falta el botón «Empezar por la clase 1»")
            self.assertTrue(target_exists(rel, button.group(1)), f"{page.name}: destino inválido {button.group(1)}")
            self.assertLess(text.index("doc-cta"), text.index("<h2"), f"{page.name}: el botón debe ir arriba")

    def test_creed_hub_links_the_first_class_of_every_level(self):
        for page in (SITE / "docs" / "religion").glob("credo-*.html"):
            text = page.read_text(encoding="utf-8")
            rel = page.relative_to(SITE).as_posix()
            links = re.findall(r'href="([^"]+)">▶ Clase 1</a>', text)
            self.assertGreaterEqual(len(links), 3, page.name)
            for href in links:
                self.assertTrue(target_exists(rel, href), f"{page.name}: {href}")

    def test_level_pages_link_religion_in_the_menu(self):
        pages = sorted((SITE / "levels").glob("*.html"))
        self.assertEqual(len(pages), 12)
        for page in pages:
            self.assertIn('href="../docs/religion/index.html">Religión</a>', page.read_text(encoding="utf-8"), page.name)

    def test_explorer_notice_data_covers_every_religion_level(self):
        raw = re.search(r'<script type="application/json" id="religion-guides">(.*?)</script>', INDEX, re.S).group(1)
        guides = json.loads(raw.replace("<\\/", "</"))
        self.assertIn('id="religion-notice"', INDEX)
        pairs = {(g["subject"], g["course"]) for g in guides}
        expected = {(s, c) for s, courses in religions_in_catalog().items() for c in courses}
        self.assertEqual(pairs, expected)
        for g in guides:
            self.assertTrue(target_exists("index.html", g["start"]), g)
            self.assertTrue(target_exists("index.html", g["guide"]), g)
        self.assertIn("religionNotice", (SITE / "app.js").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
