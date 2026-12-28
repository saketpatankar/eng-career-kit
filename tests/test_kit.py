import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import offer_compare as oc  # noqa: E402


class EquityTests(unittest.TestCase):
    def test_even_vest_no_cliff(self):
        self.assertEqual(oc.yearly_equity(400, 4, 0, 4), [100, 100, 100, 100])

    def test_cliff_catch_up_sums_to_grant(self):
        y = oc.yearly_equity(400, 4, 1.0, 4)
        self.assertAlmostEqual(sum(y), 400)
        self.assertAlmostEqual(y[0], 100)

    def test_beyond_vest_period_is_zero(self):
        y = oc.yearly_equity(300, 3, 0, 5)
        self.assertEqual(y[3:], [0, 0])
        self.assertAlmostEqual(sum(y), 300)

    def test_front_load(self):
        self.assertEqual(oc.yearly_equity(100, front_load=[0.5, 0.3, 0.2]), [50, 30, 20, 0])
        with self.assertRaises(ValueError):
            oc.yearly_equity(100, front_load=[0.5, 0.2])


class OfferTests(unittest.TestCase):
    def test_year_one_includes_sign_on_and_haircut(self):
        o = {"name": "x", "base": 100, "bonus_pct": 10, "equity_grant": 400, "equity_haircut": 0.5,
             "sign_on": 20, "vest_years": 4, "cliff_years": 0}
        rows = oc.offer_by_year(o)
        self.assertEqual(rows[0]["total"], 100 + 10 + 50 + 20)
        self.assertEqual(rows[1]["total"], 100 + 10 + 50)

    def test_ranking_uses_average(self):
        res = oc.summarize([
            {"name": "low", "base": 100},
            {"name": "high", "base": 200}])
        self.assertEqual([r["name"] for r in res], ["high", "low"])

    def test_example_file_runs(self):
        self.assertEqual(oc.main([str(ROOT / "examples" / "offers.json")]), 0)


class TemplateTests(unittest.TestCase):
    def test_templates_exist_and_nonempty(self):
        files = list((ROOT / "templates").glob("*.md"))
        self.assertGreaterEqual(len(files), 7)
        for f in files:
            self.assertGreater(len(f.read_text(encoding="utf-8")), 300, f.name)

    def test_links_resolve(self):
        for md in [ROOT / "README.md", *ROOT.glob("templates/*.md")]:
            for target in re.findall(r"\]\(((?!http|#)[^)]+)\)", md.read_text(encoding="utf-8")):
                self.assertTrue((md.parent / target.split("#")[0]).resolve().exists(), f"{md.name} -> {target}")


if __name__ == "__main__":
    unittest.main()
