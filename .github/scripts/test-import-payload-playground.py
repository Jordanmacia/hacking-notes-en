"""Offline migration/fidelity tests; never execute payloads."""
import importlib.util
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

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

    def test_original_addition_preserves_imported_validation(self):
        catalog = json.loads(migration.CATALOG_FILE.read_text(encoding="utf-8"))
        catalog["pages"] = migration.imported_pages(catalog)
        original = {"file": "cheat-sheets/test-original.md", "origin": "original"}
        # Inserting an original page must not shift source/catalog pairing.
        catalog["pages"].insert(1, original)
        def verify(candidate):
            with patch.object(migration, "CATALOG_FILE", Mock(read_text=Mock(return_value=json.dumps(candidate)))):
                migration.verify_installed()
        verify(catalog)
        for change in ("missing", "reordered", "hash", "unmarked", "duplicate"):
            candidate = copy.deepcopy(catalog)
            if change == "missing":
                candidate["pages"][0].pop("sourcePayloadSha256")
                candidate["pages"][0].pop("topicReference")
                candidate["pages"][0]["origin"] = "original"
            elif change == "reordered":
                candidate["pages"][0], candidate["pages"][2] = candidate["pages"][2], candidate["pages"][0]
            elif change == "hash":
                candidate["pages"][0]["sourcePayloadSha256"] = "0" * 64
            elif change == "unmarked":
                candidate["pages"][1].pop("origin")
            else:
                candidate["pages"].append(copy.deepcopy(original))
            with self.subTest(change=change), self.assertRaises(ValueError):
                verify(candidate)

    def test_highlighting_does_not_confuse_embedded_languages(self):
        for code, slug, expected in [
            ("python3 -c 'import socket'", "reverse-shells", "bash"),
            ("php -r 'echo 1;'", "reverse-shells", "bash"),
            ('curl -d "<script>alert(1)</script>" https://example.com', "xss", "bash"),
            ('<?php echo 1; ?>', "web-shells", "php"),
            ('<img src=x onerror=alert(1)>', "xss", "html"),
            ('<?xml version="1.0"?><root/>', "xxe", "xml"),
            ('GET / HTTP/1.1\nHost: example.com', "ssrf", "http"),
            ('POST /api/login%2f', "rate-limit-bypass", "http"),
            ('Forwarded: for=192.0.2.43;proto=https', "rate-limit-bypass", "http"),
            ('<marquee onstart=alert(1)>', "xss", "html"),
            ('# DLL template\n#include <windows.h>\nBOOL APIENTRY DllMain() {}', "windows-privilege-escalation", "c"),
            ('# mount host\nmkdir /mnt/host\nmount /dev/sda1 /mnt/host', "linux-privilege-escalation", "bash"),
            ('; id', "command-injection", "bash"),
            ('# cgroup\nd=$(dirname /sys/fs/cgroup)', "linux-privilege-escalation", "bash"),
            ('{"action":"ping"}', "websocket", "json"),
            ('import socket\ns = socket.socket()', "reverse-shells", "python"),
            ('$c = New-Object System.Net.Sockets.TCPClient', "reverse-shells", "powershell"),
            ("' OR 1=1--", "sql-injection", "sql"),
            ('%3Cscript%3Ealert(1)', "xss", "text"),
            ('https://example.com/', "open-redirect", "text"),
            ('Proxy > Repeater > Send', "burp-suite-tips", "text"),
        ]:
            with self.subTest(code=code):
                self.assertEqual(migration.code_language(code, slug), expected)


if __name__ == "__main__":
    unittest.main()
