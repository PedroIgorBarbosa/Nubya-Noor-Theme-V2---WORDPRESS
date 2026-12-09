"""Check literal relative asset paths declared in PHP, JSON and CSS."""
import re
from pathlib import Path
theme = Path(__file__).resolve().parents[1] / "theme/nubya-noor"
errors = []
for path in [*theme.glob("inc/**/*.php"), theme / "theme.json"]:
    source = path.read_text(encoding="utf-8")
    for ref in re.findall(r'["\x27](?:file:)?/?(assets/[^"\x27$]+\.(?:css|js|woff2|svg|png|webp))["\x27]', source):
        if not (theme / ref).is_file():
            errors.append(f"{path.relative_to(theme)}: missing {ref}")
for error in errors:
    print(error)
print("Literal asset reference check:", "FAIL" if errors else "PASS")
raise SystemExit(bool(errors))
