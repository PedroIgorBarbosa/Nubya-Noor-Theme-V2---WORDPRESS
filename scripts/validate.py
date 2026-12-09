"""Run static gates; the result is not a release approval."""
import subprocess
import sys
from pathlib import Path

directory = Path(__file__).resolve().parent
checks = (
    "check-line-limit.py",
    "check-theme-structure.py",
    "check-theme-json.py",
    "check-patterns.py",
    "check-asset-references.py",
    "check-design-tokens.py",
)
for check in checks:
    subprocess.run([sys.executable, str(directory / check)], check=True)
print("Static checks passed. WordPress runtime and release gates are separate.")
