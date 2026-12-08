import json
import unittest
from pathlib import Path
THEME = Path(__file__).resolve().parents[2] / "theme/nubya-noor"

def luminance(color):
    parts = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in parts]
    return sum(a*b for a,b in zip(linear, (0.2126, 0.7152, 0.0722)))

def contrast(a, b):
    lo, hi = sorted([luminance(a), luminance(b)])
    return (hi + 0.05) / (lo + 0.05)

class TokenTest(unittest.TestCase):
    def test_brand(self):
        data = json.loads((THEME / "theme.json").read_text())
        colors = {p["slug"]:p["color"].upper() for p in data["settings"]["color"]["palette"]}
        self.assertEqual(colors, {"paper":"#FFFFFF", "ink":"#181615", "ruby-red":"#9B111E"})
        self.assertGreaterEqual(contrast(colors["paper"], colors["ink"]), 4.5)
        self.assertGreaterEqual(contrast(colors["paper"], colors["ruby-red"]), 4.5)
        self.assertLess(contrast(colors["ink"], colors["ruby-red"]), 4.5)

if __name__ == "__main__":
    unittest.main()
