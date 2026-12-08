"""Validate the brand contract and template registrations, not the full WP schema."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "theme/nubya-noor"
data = json.loads((THEME / "theme.json").read_text(encoding="utf-8"))
settings = data["settings"]
expected = {"paper": "#FFFFFF", "ink": "#181615", "ruby-red": "#9B111E"}
palette = settings["color"]["palette"]
actual = {item["slug"]: item["color"].upper() for item in palette}
errors = []
if data.get("version") != 3 or actual != expected or len(palette) != len(expected):
    errors.append("version or palette differs from approved contract")
if settings["color"].get("defaultPalette") or settings["color"].get("defaultGradients"):
    errors.append("default palette/gradients must be disabled")
if settings["layout"].get("contentSize") != "760px" or settings["layout"].get("wideSize") != "1320px":
    errors.append("approved content widths changed")
for key, directory in (("customTemplates", "templates"), ("templateParts", "parts")):
    names = [entry["name"] for entry in data.get(key, [])]
    if len(names) != len(set(names)):
        errors.append(f"duplicate registration in {key}")
    for name in names:
        if not (THEME / directory / (name + ".html")).is_file():
            errors.append(f"missing {directory}/{name}.html")
for error in errors:
    print(error)
print("Brand/template contract:", "FAIL" if errors else "PASS")
raise SystemExit(bool(errors))
