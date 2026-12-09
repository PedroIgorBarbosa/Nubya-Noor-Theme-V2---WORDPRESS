"""Package only an approved theme build; never include repository tooling."""
import argparse
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence", required=True, type=Path)
    args = parser.parse_args()
    archive = DIST / "nubya-noor.zip"
    if archive.exists():
        raise SystemExit("Existing archive must be reviewed before replacement.")
    subprocess.run(
        [sys.executable, str(ROOT / "scripts/build-theme.py"), "--evidence", str(args.evidence.resolve())],
        cwd=ROOT, check=True,
    )
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as result:
        for file in sorted((DIST / "nubya-noor").rglob("*")):
            if file.is_file():
                result.write(file, file.relative_to(DIST))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    print(f"{digest}  {archive.name}")


if __name__ == "__main__":
    main()
