"""Offline migration/fidelity tests; never execute payloads."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("migration", Path(__file__).with_name("import-payload-playground.py"))
migration = importlib.util.module_from_spec(spec)
spec.loader.exec_module(migration)


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.prefix = '---\ntitle: Example\nicon: code\n---\n\n# Example\n\n{% hint style="info" %}\nOriginal introduction.\n{% endhint %}\n\n'
        self.existing = self.prefix + '<details open>\n<summary>Old</summary>\nInvented example\n</details>\n'
        self.source = {"slug": "example", "categories": [{"name": "One & Two", "entries": [
            {"description": 'A "quoted" title', "payload": "<img src=x onerror=alert(1)>"},
            {"description": "Multiline", "payload": "first\nsecond\n"}]}]}

    def test_replace_and_preserve_intro(self):
        rendered = migration.render(self.existing, self.source)
        self.assertTrue(rendered.startswith(self.prefix))
        self.assertNotIn("Invented example", rendered)
        self.assertIn("&quot;quoted&quot;", rendered)
        migration.verify_page(rendered, self.source)

    def test_detect_changed_missing_extra_or_reordered(self):
        rendered = migration.render(self.existing, self.source)
        for altered in [rendered.replace("alert(1)", "alert(2)"),
                        rendered.replace("first\nsecond\n", "second\nfirst\n"),
                        rendered.replace("<img src=x onerror=alert(1)>", ""),
                        rendered + '\n{% code title="extra" %}\n```text\nextra\n```\n{% endcode %}\n',
                        rendered.replace("One &amp; Two", "Different")]:
            with self.assertRaises(ValueError):
                migration.verify_page(altered, self.source)

    def test_display_escapes_and_checkout_line_endings(self):
        self.source["categories"][0]["entries"][0]["payload"] = '{"data":"\ud800"}\r\nuser\x00'
        rendered = migration.render(self.existing, self.source)
        self.assertIn('\\ud800', rendered)
        self.assertIn('\\u0000', rendered)
        self.assertNotIn('\x00', rendered)
        migration.verify_page(rendered.replace("\n", "\r\n"), self.source)

    def test_installed_catalog(self):
        migration.verify_installed()


if __name__ == "__main__":
    unittest.main()
