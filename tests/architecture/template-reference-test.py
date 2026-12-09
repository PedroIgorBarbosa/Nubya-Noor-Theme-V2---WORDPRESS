import re
import unittest
from pathlib import Path
THEME = Path(__file__).resolve().parents[2] / "theme/nubya-noor"

class TemplateReferences(unittest.TestCase):
    def test_all_part_references_resolve(self):
        files = [*THEME.glob("templates/*.html"), *THEME.glob("parts/*.html")]
        self.assertGreater(len(files), 0)
        for file in files:
            for slug in re.findall(r'<!-- wp:template-part\s+\{[^}]*"slug"\s*:\s*"([^"]+)"', file.read_text()):
                self.assertTrue((THEME / "parts" / (slug + ".html")).is_file(), (file, slug))

if __name__ == "__main__":
    unittest.main()
