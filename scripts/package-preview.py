"""Build a staging-only theme ZIP without overwriting the old theme slug.

This is not the release builder and does not grant production approval.
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "theme/nubya-noor"
SLUG = "nubya-noor-v2-preview"
OUT = ROOT / "dist" / (SLUG + ".zip")
EXCLUDE = {".gitkeep", ".DS_Store"}
SUFFIXES = {
    ".php", ".html", ".css", ".js", ".json", ".txt", ".md",
    ".png", ".jpg", ".jpeg", ".webp", ".avif", ".svg",
    ".woff", ".woff2", ".mo", ".po", ".pot",
}


def main():
    subprocess.run([sys.executable, str(ROOT / "scripts/validate.py")],
                   check=True, cwd=ROOT)
    if OUT.exists():
        raise SystemExit("Remove the previous preview archive before rebuilding.")
    paths = sorted(THEME.rglob("*"))
    if any(p.is_symlink() for p in paths):
        raise SystemExit("Theme contains an unexpected symlink.")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in paths:
            if not path.is_file() or path.name in EXCLUDE:
                continue
            relative = path.relative_to(THEME)
            if path.suffix.lower() not in SUFFIXES:
                continue
            if relative.parts[0] == "patterns" and path.suffix == ".md":
                continue
            if relative.as_posix() == "screenshot.png" and path.stat().st_size < 1000:
                continue  # Never ship a 1px placeholder as a real screenshot.
            name = f"{SLUG}/{relative.as_posix()}"
            if relative.as_posix() == "style.css":
                source = path.read_text(encoding="utf-8")
                source = re.sub(r"^Theme Name:.*$", "Theme Name: Nubya Noor V2 Preview",
                                source, count=1, flags=re.M)
                source = re.sub(r"^Version: ([^\n]+)$", r"Version: \1-preview",
                                source, count=1, flags=re.M)
                archive.writestr(name, source)
            else:
                archive.write(path, name)
        archive.writestr(f"{SLUG}/PREVIEW-NOTICE.txt",
                         "Isolated preview only. Do not activate on production.\n"
                         "Release gates and final visual approval are pending.\n")
    with zipfile.ZipFile(OUT) as archive:
        names = archive.namelist()
        assert archive.testzip() is None
        assert all(name.startswith(SLUG + "/") for name in names)
        for relative in ("style.css", "theme.json", "functions.php", "templates/index.html"):
            assert f"{SLUG}/{relative}" in names
        assert "Theme Name: Nubya Noor V2 Preview" in archive.read(f"{SLUG}/style.css").decode()
    print(f"Staging-only package: {OUT}; {len(names)} files")


if __name__ == "__main__":
    main()
