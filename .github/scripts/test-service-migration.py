"""Regression checks for lost examples, retired URLs and duplicate service pages."""

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('services', Path(__file__).with_name('check-service-migration.py'))
services = importlib.util.module_from_spec(spec)
spec.loader.exec_module(services)


class ServiceMigrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        files = ['.github/cheat-sheets/service-migration.json', '.github/cheat-sheets/catalog.json',
                 '.github/cheat-sheets/categories.json', '.github/cheat-sheets/payload-playground-source.json',
                 '.gitbook.yaml', 'SUMMARY.md', 'cheat-sheets/categories/reconnaissance-enumeration.md',
                 'cheat-sheets/categories/systems-active-directory.md'] + list(services.EXPECTED.values())
        files = sorted(set(files) | {path.relative_to(ROOT).as_posix() for path in (ROOT / 'cheat-sheets/categories').glob('*.md')})
        for filename in files:
            target = self.root / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / filename, target)

    def change(self, filename, old, new):
        path = self.root / filename
        text = path.read_text(encoding='utf-8')
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding='utf-8')

    def test_installed_migration_and_crlf(self):
        self.assertEqual(services.verify(self.root), 185)
        path = self.root / 'ports-and-services/snmp.md'
        path.write_bytes(path.read_text(encoding='utf-8').replace('\n', '\r\n').encode())
        self.assertEqual(services.verify(self.root), 185)

    def test_changed_or_lost_command_is_rejected(self):
        self.change('ports-and-services/snmp.md', 'snmpwalk -v2c', 'snmpwalk -v1')
        with self.assertRaisesRegex(ValueError, 'content changed'):
            services.verify(self.root)

    def test_source_coverage_cannot_be_dropped(self):
        path = self.root / '.github/cheat-sheets/service-migration.json'
        data = json.loads(path.read_text(encoding='utf-8'))
        data['pages'][0]['sourceBlocks'].pop()
        path.write_text(json.dumps(data), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'source coverage'):
            services.verify(self.root)

    def test_retired_page_cannot_reappear(self):
        path = self.root / 'cheat-sheets/snmp-enumeration.md'
        path.write_text('# Duplicate SNMP', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'duplicate service page'):
            services.verify(self.root)

    def test_removed_examples_need_editorial_reasons(self):
        path = self.root / '.github/cheat-sheets/service-migration.json'
        data = json.loads(path.read_text(encoding='utf-8'))
        block = next(block for entry in data['pages'] for block in entry['sourceBlocks'] if block['disposition'] == 'omitted')
        block.pop('reason')
        path.write_text(json.dumps(data), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'editorial reason'):
            services.verify(self.root)

    def test_wrong_alias_and_card_are_rejected(self):
        self.change('.gitbook.yaml', 'cheat-sheets/snmp-enumeration: ports-and-services/snmp.md',
                    'cheat-sheets/snmp-enumeration: ports-and-services/dns.md')
        with self.assertRaisesRegex(ValueError, 'alias'):
            services.verify(self.root)
        shutil.copyfile(ROOT / '.gitbook.yaml', self.root / '.gitbook.yaml')
        self.change('cheat-sheets/categories/reconnaissance-enumeration.md',
                    '../../ports-and-services/snmp.md', '../snmp-enumeration.md')
        with self.assertRaisesRegex(ValueError, 'cards'):
            services.verify(self.root)

    def test_archive_cannot_be_replaced(self):
        path = self.root / '.github/cheat-sheets/payload-playground-source.json'
        path.write_bytes(path.read_bytes() + b' ')
        with self.assertRaisesRegex(ValueError, 'immutable'):
            services.verify(self.root)


if __name__ == '__main__':
    unittest.main()
