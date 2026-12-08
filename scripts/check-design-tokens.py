"""Reject unapproved literal hex colors in theme CSS and verify core preset slugs."""
import json
import re
from pathlib import Path
theme = Path(__file__).resolve().parents[1] / "theme/nubya-noor"
data = json.loads((theme / "theme.json").read_text(encoding="utf-8"))
expected = {"paper": "#FFFFFF", "ink": "#181615", "ruby-red": "#9B111E"}
actual = {p["slug"]: p["color"].upper() for p in data["settings"]["color"]["palette"]}
errors = [] if actual == expected else ["unapproved palette"]
for path in theme.glob("assets/css/**/*.css"):
    source = re.sub(r"/\*[\s\S]*?\*/", "", path.read_text(encoding="utf-8"))
    for match in re.findall(r"(?<![\w-])#[0-9a-fA-F]{3,8}\b", source):
        if len(match) in (4, 5, 7, 9):
            errors.append(f"{path.relative_to(theme)}: literal color {match}; use presets")
for error in errors:
    print(error)
print("Design tokens:", "FAIL" if errors else "PASS")
raise SystemExit(bool(errors))
