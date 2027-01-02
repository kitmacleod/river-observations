import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_docs as b  # noqa: E402


class Scores(unittest.TestCase):
    def test_kge(self):
        obs = [1.0, 2.0, 4.0]
        self.assertAlmostEqual(b.kge(obs, obs), 1)
        # Twice the flow: correlation 1, spread and mean both out by 1.
        self.assertAlmostEqual(b.kge([2.0, 4.0, 8.0], obs), 1 - 2 ** 0.5)

    def test_quantile(self):
        self.assertAlmostEqual(b.quantile([3, 1, 2, 4], 0.5), 2.5)
        self.assertEqual(b.quantile([5, 1], 1), 5)

    def test_chess_findings_in_the_text_still_hold(self):
        """models.qmd and index.qmd say these in words."""
        with b.CHESS.open(encoding="utf-8") as f:
            s = b.chess_scores(list(csv.DictReader(f)))
        self.assertEqual(s["days"], 522)
        for m in b.MODELS:
            self.assertGreater(s[m]["dry"], 90)
        self.assertAlmostEqual(s["hbv"]["volume"], 15, delta=0.5)
        self.assertAlmostEqual(s["g2g_mean"]["volume"], 50, delta=0.5)
        self.assertAlmostEqual(s["hbv"]["summer"] - s["gauge"]["summer"], 0.22, delta=0.01)


class Records(unittest.TestCase):
    def index(self, **files):
        with tempfile.TemporaryDirectory() as d:
            for name, text in files.items():
                (Path(d) / f"{name[1:]}-x.md").write_text(text, encoding="utf-8")
            return b.adr_index(Path(d))

    def test_index(self):
        text = self.index(_0001='title: "0001. First"\n\n**Status:** Accepted, 1 January 2027\n')
        self.assertIn("| [0001](/adr/0001-x.md) | First | Accepted |", text)

    def test_bad_records_stop_the_build(self):
        for name, text in {"_0001": 'title: "0001. No status"\n', "_0002": 'title: "0002. Skips"\n\n**Status:** Accepted\n'}.items():
            with self.assertRaises(SystemExit):
                self.index(**{name: text})


if __name__ == "__main__":
    unittest.main()
