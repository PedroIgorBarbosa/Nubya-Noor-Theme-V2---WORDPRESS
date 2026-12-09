"""Prepare a theme build only after verified, explicit release approval."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "theme/nubya-noor"
DEST = ROOT / "dist/nubya-noor"


def require_release(evidence_path):
    policy = json.loads((ROOT / "config/quality-gates.json").read_text())
    if policy.get("releaseAllowed") is not True:
        raise SystemExit("RELEASE BLOCKED: quality-gates.json does not authorize packaging.")
    evidence = json.loads(evidence_path.read_text())
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if evidence.get("commit") != commit:
        raise SystemExit("RELEASE BLOCKED: evidence does not match the current commit.")
    gates = evidence.get("gates", {})
    for name in policy["required"]:
        gate = gates.get(name, {})
        if gate.get("status") != "PASS" or not gate.get("evidence"):
            raise SystemExit(f"RELEASE BLOCKED: {name} has no passing evidence.")
    if evidence.get("releaseScore", 0) < policy["minimumReleaseScore"]:
        raise SystemExit("RELEASE BLOCKED: insufficient release score.")
    if evidence.get("designScore", 0) < policy["minimumDesignScore"]:
        raise SystemExit("RELEASE BLOCKED: insufficient design score.")
    dimensions = evidence.get("dimensionScores", {})
    if not dimensions or any(v < policy["minimumDimensionScore"] for v in dimensions.values()):
        raise SystemExit("RELEASE BLOCKED: incomplete or insufficient design dimensions.")
    if not evidence.get("approvedBy"):
        raise SystemExit("RELEASE BLOCKED: release approval missing.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence", type=Path, required=True)
    args = parser.parse_args()
    require_release(args.evidence)
    subprocess.run([sys.executable, str(ROOT / "scripts/validate.py")], check=True, cwd=ROOT)
    if DEST.exists():
        raise SystemExit("Build directory already exists. Inspect/remove it before rebuilding.")
    if any(p.is_symlink() for p in THEME.rglob("*")):
        raise SystemExit("Symlinks are not allowed in the distributable theme.")
    shutil.copytree(THEME, DEST, ignore=shutil.ignore_patterns(".gitkeep", "__pycache__", "*.pyc"))
    print(f"Verified theme build: {DEST}")


if __name__ == "__main__":
    main()
