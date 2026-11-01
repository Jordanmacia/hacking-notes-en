"""Regression checks for the title migration; never execute page examples."""

import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


spec = importlib.util.spec_from_file_location('titles', Path(__file__).with_name('check-portswigger-titles.py'))
titles = importlib.util.module_from_spec(spec)
spec.loader.exec_module(titles)


class TitleChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.page = self.root / 'web/example.md'
        self.page.parent.mkdir()
        self.original = ('---\ndescription: Example\nicon: code\n---\n'
                         '# Example\n\n<i class="fa-code" style="color:$warning;">:code:</i>\n'
                         '```text\noriginal example\n```\n')
        self.full = 'Example Lab: Payload Testing | PortSwigger'
        revised = self.original.replace('---\n', '---\ntitle: ' + json.dumps(self.full) + '\n', 1)
        self.write(self.page, revised.replace('# Example\n', '# ' + self.full + '\n'))
        self.manifest = {'version': 1, 'pages': [{
            'file': 'web/example.md', 'title': self.full, 'linkTitle': 'Example',
            'routeAliases': ['web/example'],
            'unchangedContentSha256': hashlib.sha256(titles.normalized_content(self.original).encode()).hexdigest(),
        }]}
        self.manifest_path = self.root / '.github/portswigger/page-titles.json'
        self.manifest_path.parent.mkdir(parents=True)
        self.write(self.manifest_path, json.dumps(self.manifest))
        self.summary = self.root / 'SUMMARY.md'
        self.write(self.summary, '* [' + self.full + '](web/example.md "Example")\n')
        self.config = self.root / '.gitbook.yaml'
        self.write(self.config, 'redirects:\n  web/example: web/example.md\n')

    @staticmethod
    def write(path, text):
        path.write_bytes(text.encode('utf-8'))

    def test_valid_split_titles_and_crlf(self):
        self.assertEqual(titles.validate(self.root), [])
        self.write(self.page, self.page.read_text(encoding='utf-8').replace('\n', '\r\n'))
        self.assertEqual(titles.validate(self.root), [])

    def test_existing_utf8_bom_is_preserved(self):
        self.write(self.page, '\ufeff' + self.page.read_text(encoding='utf-8'))
        self.manifest['pages'][0]['unchangedContentSha256'] = hashlib.sha256(
            titles.normalized_content('\ufeff' + self.original).encode()
        ).hexdigest()
        self.write(self.manifest_path, json.dumps(self.manifest))
        self.assertEqual(titles.validate(self.root), [])
        self.write(self.page, self.page.read_text(encoding='utf-8').replace('\n', '\r\n'))
        self.assertEqual(titles.validate(self.root), [])

    def test_commands_colors_and_card_text_cannot_change(self):
        text = self.page.read_text(encoding='utf-8')
        for old, new in [('original example', 'changed example'), ('$warning', 'blue'), (':code:', ':bug:')]:
            self.write(self.page, text.replace(old, new))
            with self.subTest(change=old):
                self.assertIn('Non-title content changed: web/example.md', titles.validate(self.root))

    def test_short_display_heading_retains_seo_title(self):
        text = self.page.read_text(encoding='utf-8')
        layout = 'layout:\n  title:\n    visible: true\n'
        text = text.replace('icon: code\n', 'icon: code\n' + layout)
        text = text.replace('# ' + self.full + '\n', '# Example\n')
        self.write(self.page, text)
        page = self.manifest['pages'][0]
        page['displayTitle'] = 'Example'
        original = self.original.replace('icon: code\n', 'icon: code\n' + layout)
        page['unchangedContentSha256'] = hashlib.sha256(titles.normalized_content(original).encode()).hexdigest()
        self.write(self.manifest_path, json.dumps(self.manifest))
        self.assertEqual(titles.validate(self.root), [])
        self.assertIn('title: ' + json.dumps(self.full), text)
        self.write(self.page, text.replace('visible: true', 'visible: false'))
        self.assertIn('GitBook page title must be visible: web/example.md', titles.validate(self.root))
        self.write(self.page, text.replace('# Example\n', '# ' + self.full + '\n'))
        self.assertIn('Frontmatter/H1 title mismatch: web/example.md', titles.validate(self.root))

    def test_short_label_is_required_and_preserved(self):
        original = self.summary.read_text(encoding='utf-8')
        for changed in [original.replace(' "Example"', ''), original.replace('"Example"', '"Long navigation label"')]:
            self.write(self.summary, changed)
            self.assertTrue(any('Page/link title mismatch' in error for error in titles.validate(self.root)))

    def test_heading_must_match_frontmatter_and_catalog(self):
        self.write(self.page, self.page.read_text(encoding='utf-8').replace('# ' + self.full, '# Different title'))
        self.assertTrue(any('Frontmatter/H1' in error for error in titles.validate(self.root)))

    def test_lost_duplicate_and_wrong_aliases_fail(self):
        for config in ['redirects:\n', 'redirects:\n  web/example: web/other.md\n',
                       'redirects:\n  web/example: web/example.md\n  web/example: web/example.md\n']:
            self.write(self.config, config)
            self.assertTrue(titles.validate(self.root))

    def test_redirects_after_blank_lines_and_comments_are_checked(self):
        self.write(self.config, 'redirects:\n  # Earlier migration\n\n'
                   '  # Current migration\n  web/example: web/example.md\n'
                   'other: value\n')
        self.assertEqual(titles.validate(self.root), [])
        self.write(self.config, self.config.read_text(encoding='utf-8').replace(
            'web/example.md', 'web/wrong.md'))
        self.assertIn('Missing or mismatched route alias: web/example', titles.validate(self.root))

    def test_missing_extra_and_duplicate_pages_fail(self):
        self.write(self.root / 'web/unlisted.md', self.original)
        self.assertIn('Manifest and PortSwigger Markdown coverage differ', titles.validate(self.root))
        (self.root / 'web/unlisted.md').unlink()
        self.manifest['pages'].append(dict(self.manifest['pages'][0]))
        self.write(self.manifest_path, json.dumps(self.manifest))
        self.assertTrue(any('duplicate title' in error for error in titles.validate(self.root)))
        self.assertTrue(any('SUMMARY must contain exactly one' in error for error in titles.validate(self.root)))

    def test_merge_markers_fail_without_duplicate_pages(self):
        self.write(self.summary, '<<<<<<< HEAD\n' + self.summary.read_text(encoding='utf-8') + '=======\n>>>>>>> other\n')
        self.assertIn('SUMMARY contains unresolved merge conflict markers', titles.validate(self.root))

    def test_duplicate_pages_are_rejected_across_the_entire_summary(self):
        for second in ['notes/README.md', './notes/README.md', 'notes/']:
            summary = '* [Notes](notes/README.md)\n* [Copy](' + second + ' "Short label")\n'
            self.assertTrue(any('more than once' in error for error in titles.validate_summary(summary)))
        self.assertEqual(titles.validate_summary('* [One](one.md)\n* [Two](two.md "Two")\n'), [])

    def test_linux_section_keeps_the_same_content_and_navigation_checks(self):
        page = self.root / 'privesc/example.md'
        page.parent.mkdir()
        self.write(page, self.page.read_text(encoding='utf-8'))
        manifest = json.loads(json.dumps(self.manifest).replace('web/', 'privesc/'))
        path = self.root / '.github/linux-privesc/page-titles.json'
        path.parent.mkdir()
        self.write(path, json.dumps(manifest))
        self.write(self.summary, self.summary.read_text(encoding='utf-8').replace('web/', 'privesc/'))
        self.write(self.config, self.config.read_text(encoding='utf-8').replace('web/', 'privesc/'))
        self.assertEqual(titles.validate(self.root, section='privesc'), [])
        self.write(page, page.read_text(encoding='utf-8').replace('original example', 'changed command'))
        self.assertIn('Non-title content changed: privesc/example.md', titles.validate(self.root, section='privesc'))

    def test_hackthebox_section_keeps_writeup_content_and_short_labels(self):
        page = self.root / 'hackthebox/example.md'
        page.parent.mkdir()
        self.write(page, self.page.read_text(encoding='utf-8'))
        manifest = json.loads(json.dumps(self.manifest).replace('web/', 'hackthebox/'))
        path = self.root / '.github/hackthebox/page-titles.json'
        path.parent.mkdir()
        self.write(path, json.dumps(manifest))
        self.write(self.summary, self.summary.read_text(encoding='utf-8').replace('web/', 'hackthebox/'))
        self.write(self.config, self.config.read_text(encoding='utf-8').replace('web/', 'hackthebox/'))
        self.assertEqual(titles.validate(self.root, section='hackthebox'), [])
        self.write(page, page.read_text(encoding='utf-8').replace('$warning', 'blue'))
        self.assertIn('Non-title content changed: hackthebox/example.md', titles.validate(self.root, section='hackthebox'))


if __name__ == '__main__':
    unittest.main()
