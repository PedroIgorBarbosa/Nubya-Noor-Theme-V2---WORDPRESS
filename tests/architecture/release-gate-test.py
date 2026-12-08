"""Release and budget checks must fail closed."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load_budget_checker():
    spec = importlib.util.spec_from_file_location("budget", ROOT / "scripts/check-performance-budget.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_unapproved_package_is_rejected(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/build-theme.py"), "--evidence",
             str(ROOT / "docs/testing/release-evidence.json")],
            capture_output=True, text=True, cwd=ROOT,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("RELEASE BLOCKED", result.stderr)

    def test_budget_requires_real_values(self):
        checker = load_budget_checker()
        budget = json.loads((ROOT / "config/performance-budget.json").read_text())
        self.assertTrue(checker.violations({"profile": "mobile-cold-ads-off"}, budget))
        passing = {"profile": "mobile-cold-ads-off", "html": 1000, "themeCSS": 1000,
                   "themeJS": 0, "initialFonts": 0, "requests": 10,
                   "initialMobileTransfer": 10000, "mobileLCPImage": 5000}
        self.assertEqual(checker.violations(passing, budget), [])
        passing["requests"] = 31
        self.assertTrue(checker.violations(passing, budget))


if __name__ == "__main__":
    unittest.main()
