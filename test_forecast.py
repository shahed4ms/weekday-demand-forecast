from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent


class ForecastTests(unittest.TestCase):
    def run_cli(self, path):
        return subprocess.run(
            [sys.executable, str(ROOT / "forecast.py"), str(path)],
            capture_output=True,
            text=True,
        )

    def test_demo_backtest(self):
        result = self.run_cli(ROOT / "demo.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            ["Weekday mean MAE: 1.50 orders", "Overall mean MAE: 7.93 orders"],
        )

    def test_rejects_duplicate_date(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "duplicate.csv"
            path.write_text("date,orders\n2026-11-02,20\n2026-11-02,40\n")
            result = self.run_cli(path)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Dates must be consecutive and ascending", result.stderr)
        self.assertEqual(result.stdout, "")
