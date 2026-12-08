"""Verify the implemented scaffold check."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ScaffoldCheck(unittest.TestCase):
    def test_check(self):
        subprocess.run(
            [sys.executable, str(ROOT / "scripts/check-theme-structure.py")],
            cwd=ROOT,
            check=True,
        )


if __name__ == "__main__":
    unittest.main()
