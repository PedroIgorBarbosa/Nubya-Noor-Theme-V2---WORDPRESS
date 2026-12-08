"""Enforce the authored text line limit on Git-tracked files."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY = json.loads((ROOT / "config/line-limit.json").read_text(encoding="utf-8"))


def main():
    result = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    failures = []
    checked = 0
    for name in result.decode("utf-8").split("\0"):
        if not name:
            continue
        path = ROOT / name
        if path.suffix.lower() in POLICY["binaryExtensions"]:
            continue
        try:
            lines = len(path.read_text(encoding="utf-8").splitlines())
        except (OSError, UnicodeError) as exc:
            failures.append(f"{name}: cannot validate text: {exc}")
            continue
        checked += 1
        if lines > POLICY["maximumLines"]:
            failures.append(f"{name}: {lines} lines (max {POLICY['maximumLines']})")
    for failure in failures:
        print(failure)
    print(f"Checked {checked} tracked text files; violations: {len(failures)}")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
