"""Ensure referenced patterns have real markup and unique slugs."""
import re
from pathlib import Path
theme = Path(__file__).resolve().parents[1] / "theme/nubya-noor"
registered = {}
errors = []
for path in sorted((theme / "patterns").glob("*.php")):
    source = path.read_text(encoding="utf-8")
    slug = re.search(r"^\s*\*\s*Slug:\s*(\S+)", source, re.M)
    if not slug:
        errors.append(f"PHP pattern has no Slug header: {path.name}")
        continue
    name = slug.group(1)
    if name in registered or not name.startswith("nubya-noor/"):
        errors.append(f"invalid or duplicate pattern: {name}")
    if "<!-- wp:" not in source:
        errors.append(f"registered pattern has no blocks: {path.name}")
    registered[name] = path
for path in [*theme.glob("templates/*.html"), *theme.glob("parts/*.html"), *registered.values()]:
    source = path.read_text(encoding="utf-8")
    for name in re.findall(r'<!-- wp:pattern\s+\{[^}]*"slug"\s*:\s*"([^"]+)"', source):
        if name not in registered:
            errors.append(f"{path.name}: unresolved pattern {name}")
for error in errors:
    print(error)
print(f"Pattern contract: {len(registered)} registered; {len(errors)} errors")
raise SystemExit(bool(errors))
