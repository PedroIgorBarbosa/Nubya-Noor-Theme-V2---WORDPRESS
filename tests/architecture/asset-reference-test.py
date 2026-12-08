import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class GateTest(unittest.TestCase):
    def test_repository_contract(self):
        subprocess.run([sys.executable, str(ROOT / "scripts/check-asset-references.py")], check=True, cwd=ROOT)

if __name__ == "__main__":
    unittest.main()
