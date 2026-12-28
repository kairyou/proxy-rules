"""Check the extra subscriptions using the standard library."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import generate


class ExtraTests(unittest.TestCase):
    def test_published_files(self):
        outputs = generate.generate()
        self.assertEqual(set(outputs), {"surge/extra.list", "egern/extra.yaml", "sing-box/extra.json"})
        readme = (generate.ROOT / "README.md").read_text(encoding="utf-8")
        for path, text in outputs.items():
            self.assertEqual((generate.ROOT / path).read_bytes(), text.encode("utf-8"))
            self.assertIn(f"https://testingcf.jsdelivr.net/gh/kairyou/proxy-rules@main/{path}", readme)

    def generate_sample(self, text):
        with tempfile.TemporaryDirectory() as tmp, patch.object(generate, "ROOT", Path(tmp)):
            source = Path(tmp) / "sources/extra.txt"
            source.parent.mkdir()
            source.write_text(text, encoding="utf-8")
            return generate.generate()

    def test_order_and_headings(self):
        outputs = self.generate_sample("# Networking\nb.example\n# Community\na.example # note\n")
        self.assertEqual(outputs["surge/extra.list"],
                         "# Networking\nDOMAIN-SUFFIX,b.example\n# Community\nDOMAIN-SUFFIX,a.example\n")
        self.assertEqual(outputs["egern/extra.yaml"],
                         'domain_suffix_set:\n  # Networking\n  - "b.example"\n  # Community\n  - "a.example"\n')
        self.assertEqual(json.loads(outputs["sing-box/extra.json"]),
                         {"version": 2, "rules": [{"domain_suffix": ["b.example", "a.example"]}]})

    def test_reject_empty_invalid_or_overlapping_suffixes(self):
        for sample in ("# Empty", "-bad.example", "a.example\na.example",
                       "a.example\nx.a.example", "x.a.example\na.example"):
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                self.generate_sample(sample)
