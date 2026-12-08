"""Check baseline JSON and approved brand tokens; not full schema validation."""
import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "theme/nubya-noor/theme.json"
data = json.loads(path.read_text(encoding="utf-8"))
palette = {p["slug"]: p["color"].upper() for p in data["settings"]["color"]["palette"]}
expected = {"paper": "#FFFFFF", "ink": "#181615", "ruby-red": "#9B111E"}
errors = [key for key, value in expected.items() if palette.get(key) != value]
if data.get("version") != 3:
    errors.append("theme.json version")
if errors:
    print("Invalid baseline:", ", ".join(errors))
else:
    print("theme.json baseline and approved color tokens valid.")
raise SystemExit(int(bool(errors)))
