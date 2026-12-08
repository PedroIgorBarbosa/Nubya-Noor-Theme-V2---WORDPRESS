import re
import unittest
from pathlib import Path
THEME = Path(__file__).resolve().parents[2] / "theme/nubya-noor"

class BoundaryTest(unittest.TestCase):
    def test_theme_does_not_store_business_data(self):
        forbidden = re.compile(r"\b(?:dbDelta|wp_insert_user|wp_create_user|register_post_type|register_taxonomy)\s*\(|\$wpdb\s*->")
        for file in THEME.rglob("*.php"):
            self.assertIsNone(forbidden.search(file.read_text()), str(file))
    def test_native_theme_entry(self):
        self.assertIn("inc/bootstrap.php", (THEME / "functions.php").read_text())
        self.assertTrue((THEME / "templates/index.html").is_file())

if __name__ == "__main__":
    unittest.main()
