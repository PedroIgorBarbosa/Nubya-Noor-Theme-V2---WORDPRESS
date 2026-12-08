"""Run implemented scaffold checks; never claim production readiness."""
import subprocess
import sys
from pathlib import Path

directory = Path(__file__).resolve().parent
checks = ("check-line-limit.py", "check-theme-structure.py", "check-theme-json.py")
for check in checks:
    subprocess.run([sys.executable, str(directory / check)], check=True)
print("Scaffold checks passed. Full release gates remain pending.")
