"""Check the required native block-theme paths; not a complete Theme Check."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
config = json.loads((ROOT / "config/architecture.json").read_text(encoding="utf-8"))
theme = ROOT / config["themeRoot"]
missing = [name for name in config["required"] if not (theme / name).exists()]
for name in missing:
    print(f"Missing required path: {name}")
print(f"Required paths: {len(config['required'])}; missing: {len(missing)}")
raise SystemExit(int(bool(missing)))
