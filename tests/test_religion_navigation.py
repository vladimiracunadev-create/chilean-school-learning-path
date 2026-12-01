"""Navegación de Religión: toda clase de toda religión se recorre una por vez, hacia delante y hacia atrás."""
import posixpath
import re
import unittest
from collections import defaultdict
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"
ARTICLE = re.compile(r'<article class="lesson[^"]*" id="([^"]+)"(.*?)</article>', re.S)
NAV = re.compile(r'<nav class="class-nav class-nav-rich[^"]*"[^>]*>(.*?)</nav>', re.S)


def load():
    """{religión: {curso: {(archivo, ancla): datos de la clase}}} leído del HTML generado."""
    data = defaultdict(lambda: defaultdict(dict))
    for page in sorted(SITE.glob("classes/religion-*/*/*.html")):
        text = page.read_text(encoding="utf-8")
        rel_path = page.relative_to(SITE).as_posix()
        religion, course = page.parent.name, page.parent.parent.name
        pager = 'data-lesson-pager' in text
        for lesson_id, body in ARTICLE.findall(text):
            navs = NAV.findall(body)
            parsed = []
            for nav in navs:
                prev = re.search(r'<(a|span) class="nav-prev([^"]*)"(?: href="([^"]*)")?', nav)
                nxt = re.search(r'<a class="nav-next[^"]*" href="([^"]*)"', nav)
                parsed.append((prev.group(1) == "a" and prev.group(3), nxt and nxt.group(1)))
            data[religion][course][(rel_path, lesson_id)] = {"pager": pager, "navs": parsed, "page": page}
    return data


def resolve(page_rel, href):
    path, _, anchor = href.partition("#")
    target = page_rel if not path else posixpath.normpath(posixpath.join(posixpath.dirname(page_rel), path))
    return target, anchor


class ReligionNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load()
        cls.report = {}

    def test_there_are_religions_to_check(self):
        self.assertGreaterEqual(len(self.data), 2)

    def test_every_class_of_every_religion_is_walked_once_in_both_directions(self):
        for religion, courses in self.data.items():
            walked = 0
            total = sum(len(c) for c in courses.values())
            for course, lessons in courses.items():
                where = f"{religion}/{course}"
                # (1) botones arriba y abajo, con anclas que existen; (4) una clase visible por defecto
                nxt, prv = {}, {}
                for key, info in lessons.items():
                    self.assertTrue(info["pager"], f"{where} {key}: falta lesson-pager")
                    self.assertEqual(len(info["navs"]), 2, f"{where} {key}: debe haber botones arriba y abajo")
                    self.assertEqual(info["navs"][0], info["navs"][1], f"{where} {key}: arriba y abajo difieren")
                    prev_href, next_href = info["navs"][0]
                    self.assertTrue(next_href, f"{where} {key}: sin «siguiente»")
                    next_target = resolve(key[0], next_href)
                    if next_target[0].startswith("docs/"):
                        nxt[key] = None
                    else:
                        self.assertIn(next_target, lessons, f"{where} {key}: «siguiente» apunta a un ancla inexistente")
                        nxt[key] = next_target
                    if prev_href:
                        prev_target = resolve(key[0], prev_href)
                        self.assertIn(prev_target, lessons, f"{where} {key}: «anterior» apunta a un ancla inexistente")
                        prv[key] = prev_target
                    else:
                        prv[key] = None
                # (3) una sola primera y una sola última
                firsts = [k for k, v in prv.items() if v is None]
                lasts = [k for k, v in nxt.items() if v is None]
                self.assertEqual(len(firsts), 1, f"{where}: debe haber una única primera clase")
                self.assertEqual(len(lasts), 1, f"{where}: debe haber una única última clase («volver a la guía»)")
                last_page = lessons[lasts[0]]["page"].read_text(encoding="utf-8")
                self.assertIn("Volver a la guía", last_page, where)
                # (2) recorrido hacia delante: cada clase exactamente una vez, sin ciclos ni saltos
                seen, cur = [], firsts[0]
                while cur is not None:
                    self.assertNotIn(cur, seen, f"{where}: ciclo en {cur}")
                    seen.append(cur)
                    cur = nxt[cur]
                self.assertEqual(len(seen), len(lessons), f"{where}: «siguiente» no visita todas las clases")
                self.assertEqual(seen[-1], lasts[0])
                # y hacia atrás desde la última
                back, cur = [], lasts[0]
                while cur is not None:
                    self.assertNotIn(cur, back, f"{where}: ciclo hacia atrás en {cur}")
                    back.append(cur)
                    cur = prv[cur]
                self.assertEqual(back, seen[::-1], f"{where}: «anterior» no deshace «siguiente»")
                walked += len(seen)
            self.report[religion] = (walked, total)
            self.assertEqual(walked, total)
        print("\nNavegación Religión:", {r: f"{w} de {t}" for r, (w, t) in self.report.items()})


if __name__ == "__main__":
    unittest.main()
