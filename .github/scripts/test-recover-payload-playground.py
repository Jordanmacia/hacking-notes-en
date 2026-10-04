"""Offline tests; no fetched scripts or payloads are executed."""

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


spec = importlib.util.spec_from_file_location("recovery", Path(__file__).with_name("recover-payload-playground.py"))
recovery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(recovery)


class RecoveryTests(unittest.TestCase):
    def test_flight_escape_and_reference(self):
        text = "multi\nline é"
        flight = "1:T" + format(len(text.encode("utf-8")), "x") + "," + text + "\n"
        self.assertEqual(recovery.resolve("$1", recovery.text_references(flight)), text)
        self.assertEqual(recovery.resolve("$$HOME", {}), "$HOME")
        with self.assertRaises(ValueError):
            recovery.resolve("$abc", {})

    def test_lossless_json(self):
        data = {"payload": "\ud800\n<svg>&\\u003c`$HOME"}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "source.json"
            recovery.save_json(path, data)
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), data)

    def test_html_entities(self):
        parser = recovery.PayloadParser()
        parser.feed('<code class="select-all">&lt;img&gt;&amp;#97;\n$HOME</code>')
        self.assertEqual(parser.payloads, ["<img>&#97;\n$HOME"])

    def test_live_snapshots_offline(self):
        root = Path(__file__).resolve().parents[2] / ".local"
        checked = 0
        for manifest_path in root.glob("payload-playground-*/manifest.json"):
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            for page in manifest["pages"]:
                slug = page["slug"]
                html = (manifest_path.parent / "html" / f"{slug}.html").read_text(encoding="utf-8")
                source, count = recovery.extract(html, slug, page["payloads"])
                written = json.loads((manifest_path.parent / "json" / f"{slug}.json").read_text(encoding="utf-8"))
                self.assertEqual(source, written)
                self.assertEqual(count, page["payloads"])
                checked += 1
        if checked == 0:
            self.skipTest("No local snapshots yet")


if __name__ == "__main__":
    unittest.main()
