import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from painel_reunioes.core import analyze, chart_svg, demo_data, normalize_record
from painel_reunioes.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_totals(self):
        s = analyze(demo_data())
        self.assertEqual(s["totals"]["hours"], 306.0)
        self.assertEqual(s["totals"]["meetings"], 88)
        self.assertEqual(s["totals"]["cost"], 22987.50)
        self.assertEqual(s["totals"]["goal_pct"], 95.6)
        self.assertEqual(s["totals"]["avg_hours_per_meeting"], 3.48)

    def test_duration_times_participants(self):
        r = normalize_record({"team": "A", "week": "2026-W01", "meetings": 10,
                              "duration_hours": 0.5, "participants": 6,
                              "people": 8, "hourly_cost": 50})
        self.assertEqual(r["hours"], 30.0)
        self.assertEqual(r["cost"], 1500.0)
        self.assertEqual(r["hours_per_person"], 3.75)
        self.assertEqual(r["avg_hours_per_meeting"], 3.0)

    def test_above_goal_and_ranking(self):
        s = analyze(demo_data())
        self.assertIn("Platform (2026-W50)", s["above_goal"])
        self.assertEqual(len(s["above_goal"]), 4)
        self.assertEqual([r["team"] for r in s["ranking"]],
                         ["Platform", "Product", "Design", "Support"])
        self.assertTrue(s["ranking"][0]["above_goal"])

    def test_trend_between_weeks(self):
        s = analyze(demo_data())
        self.assertEqual([w["week"] for w in s["weeks"]], ["2026-W50", "2026-W51"])
        self.assertEqual(s["totals"]["trend_pct"], -19.7)

    def test_goal_pct_per_record(self):
        s = analyze({"goal_hours_per_week": 40, "records": [
            {"team": "A", "week": "W1", "meetings": 5, "total_hours": 20}]})
        self.assertEqual(s["records"][0]["goal_pct"], 50.0)
        self.assertFalse(s["records"][0]["above_goal"])
        self.assertIsNone(s["totals"]["trend_pct"])

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            analyze({"goal_hours_per_week": 40, "records": []})
        with self.assertRaises(ValueError):
            analyze({"records": [{"team": "A", "week": "W1", "meetings": 3}]})
        with self.assertRaises(ValueError):
            analyze({"records": [{"week": "W1", "meetings": 3, "total_hours": 5}]})
        with self.assertRaises(ValueError):
            analyze({"records": [{"team": "A", "week": "W1", "meetings": 3,
                                  "total_hours": -1}]})

    def test_chart_deterministic(self):
        a, b = chart_svg(), chart_svg()
        self.assertEqual(a, b)
        self.assertIn("Platform", a)
        self.assertIn("goal 40 h", a)
        with open(os.path.join(ROOT, "assets", "grafico.svg"), encoding="utf-8") as f:
            self.assertEqual(f.read(), a)


class TestTrilingual(unittest.TestCase):
    def _keys(self, lang):
        block = re.search(rf"\n{lang}:\{{(.*?)(?:\n(?:pt|es):\{{|\n\}};)",
                          PAGE, re.S).group(1)
        return set(re.findall(r"(?:^|[,{])(\w+):", block))

    def test_three_dictionaries_same_keys(self):
        en, pt, es = self._keys("en"), self._keys("pt"), self._keys("es")
        self.assertGreater(len(en), 20)
        self.assertEqual(en, pt)
        self.assertEqual(en, es)

    def test_selector_localstorage_default_en(self):
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
        self.assertIn('localStorage.getItem("ara1282-lang") || "en"', PAGE)
        self.assertIn('localStorage.setItem("ara1282-lang"', PAGE)
        self.assertIn('<html lang="en">', PAGE)
        self.assertIn("document.documentElement.lang", PAGE)

    def test_titles_in_three_languages(self):
        for title in ("Meeting Dashboard", "Painel de Reuniões", "Panel de Reuniones"):
            self.assertIn(title, PAGE)

    def test_readmes_exist_and_link(self):
        names = ["README.md", "README.pt-BR.md", "README.es.md"]
        for name in names:
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in names:
                if other != name:
                    self.assertIn(other, text, f"{name} must link {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("assets/print.png", text)
            self.assertIn("assets/grafico.svg", text)


class TestServerShape(unittest.TestCase):
    def test_health_payload_constants(self):
        with open(os.path.join(ROOT, "src", "painel_reunioes", "server.py"),
                  encoding="utf-8") as f:
            src = f.read()
        self.assertIn('"agente": "ara1282"', src)
        self.assertIn('"porta": 12820', src)
        self.assertIn('"/api/panel"', src)
        self.assertIn('("127.0.0.1", 12820)', src)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo", "reunioes.json"), encoding="utf-8") as f:
            s = analyze(json.load(f))
        self.assertEqual(s["totals"]["hours"], 95.0)
        self.assertEqual(s["totals"]["meetings"], 30)


if __name__ == "__main__":
    unittest.main()
