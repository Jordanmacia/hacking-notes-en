"""Check section titles, navigation, route aliases and unchanged content.

Run with Python's standard library. Example commands in pages are never executed.
The content hashes exclude only the frontmatter title and first page heading.
Aliases are compatibility paths, not a verified inventory of published URLs.
"""

import argparse
import hashlib
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import unquote, urldefrag


ROOT = Path(__file__).resolve().parents[2]
SECTIONS = {
    'web': ('portswigger', 'PortSwigger'),
    'privesc': ('linux-privesc', 'Linux Privilege Escalation'),
    'hackthebox': ('hackthebox', 'HackTheBox'),
}


def navigation_pattern(section):
    return re.compile(
        r'(?m)^(?P<indent> *)\* \[(?P<title>[^\]]+)\]'
        r'\((?P<file>' + re.escape(section) + r'/[^\s"\)]+\.md)'
        r'(?: (?P<link>"(?:\\.|[^"\\])*"))?\)\s*$'
    )


def validate_summary(summary):
    """GitBook permits only one navigation entry per Markdown page."""
    failures = []
    if re.search(r'(?m)^(?:<<<<<<<(?: |$)|=======$|>>>>>>>(?: |$))', summary):
        failures.append('SUMMARY contains unresolved merge conflict markers')
    seen = set()
    for match in re.finditer(r'\[[^\]]+\]\(([^\s"\)]+)(?: "(?:\\.|[^"\\])*")?\)', summary):
        target = match[1]
        if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith(('#', '//')):
            continue
        target = posixpath.normpath(unquote(urldefrag(target)[0]))
        if not posixpath.splitext(target)[1]:
            target = posixpath.join(target, 'README.md')
        if target in seen:
            failures.append('SUMMARY references a page more than once: ' + target)
        seen.add(target)
    return failures


def normalized_content(text):
    """Preserve all content except the two fields changed by this migration."""
    text = text.replace('\r\n', '\n')
    bom = '\ufeff' if text.startswith('\ufeff') else ''
    text = text.removeprefix('\ufeff')
    if not text.startswith('---\n'):
        raise ValueError('Missing frontmatter')
    front, body = text[4:].split('\n---\n', 1)
    front = re.sub(r'(?m)^title:[^\n]*\n', '', front, count=1)
    body = re.sub(r'(?m)^# [^\n]+', '# PAGE_TITLE', body, count=1)
    return bom + '---\n' + front + '\n---\n' + body


def validate(root=ROOT, section='web'):
    root = Path(root)
    directory, label = SECTIONS[section]
    manifest = json.loads((root / '.github' / directory / 'page-titles.json').read_text(encoding='utf-8'))
    pages = manifest['pages']
    failures = []
    if manifest.get('version') != 1 or not pages:
        failures.append('Invalid ' + label + ' title manifest')
    files = [page['file'] for page in pages]
    disk_files = {path.relative_to(root).as_posix() for path in (root / section).rglob('*.md')}
    if len(set(files)) != len(files) or set(files) != disk_files:
        failures.append('Manifest and ' + label + ' Markdown coverage differ')
    for field in ('title', 'linkTitle'):
        values = [page.get(field, '') for page in pages]
        if any(not value.strip() for value in values) or (field == 'title' and len(set(values)) != len(values)):
            failures.append('Missing or duplicate ' + field)
    summary = (root / 'SUMMARY.md').read_text(encoding='utf-8')
    failures.extend(validate_summary(summary))
    links = list(navigation_pattern(section).finditer(summary))
    if len(links) != len(pages) or {link['file'] for link in links} != set(files):
        failures.append('SUMMARY must contain exactly one entry per ' + label + ' page')
    config = (root / '.gitbook.yaml').read_text(encoding='utf-8')
    block = re.search(r'(?m)^redirects:\n((?:[ \t]+[^\n]*(?:\n|$)|\n)*)', config)
    pairs = re.findall(r'(?m)^  ([a-zA-Z0-9_./-]+): ([a-zA-Z0-9_./-]+\.md)$', block[1] if block else '')
    redirects = dict(pairs)
    if len(redirects) != len(pairs):
        failures.append('Duplicate redirect paths')
    for page in pages:
        filename = page['file']
        if not re.fullmatch(re.escape(section) + r'/(?:[a-zA-Z0-9_.-]+/)*[a-zA-Z0-9_.-]+\.md', filename):
            failures.append('Invalid page path: ' + filename)
            continue
        title, short = page['title'], page['linkTitle']
        display = page.get('displayTitle', title)
        if 'displayTitle' in page and (not display.strip() or display != short):
            failures.append('Display/link title mismatch: ' + filename)
        matches = [link for link in links if link['file'] == filename]
        if len(matches) != 1 or matches[0]['title'] != title or not matches[0]['link'] or json.loads(matches[0]['link']) != short:
            failures.append('Page/link title mismatch: ' + filename)
        aliases = page.get('routeAliases', [])
        physical = filename.removesuffix('/README.md').removesuffix('.md')
        if not aliases or physical not in aliases or len(set(aliases)) != len(aliases):
            failures.append('Missing or duplicate route aliases: ' + filename)
        for alias in aliases:
            if redirects.get(alias) != filename:
                failures.append('Missing or mismatched route alias: ' + alias)
        try:
            text = (root / filename).read_text(encoding='utf-8')
            front, body = text.removeprefix('\ufeff')[4:].split('\n---\n', 1)
            titles = re.findall(r'(?m)^title: (.+)$', front)
            heading = re.search(r'(?m)^# ([^\n]+)', body)
            if len(titles) != 1 or json.loads(titles[0]) != title or not heading or heading[1] != display:
                failures.append('Frontmatter/H1 title mismatch: ' + filename)
            if 'displayTitle' in page and not re.search(r'(?m)^  title:\n    visible: true$', front):
                failures.append('GitBook page title must be visible: ' + filename)
            digest = hashlib.sha256(normalized_content(text).encode('utf-8')).hexdigest()
            if digest != page['unchangedContentSha256']:
                failures.append('Non-title content changed: ' + filename)
        except (OSError, ValueError) as error:
            failures.append('Cannot validate ' + filename + ': ' + str(error))
    return failures


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--section', choices=SECTIONS, default='web')
    args = parser.parse_args()
    errors = validate(section=args.section)
    for error in errors:
        print('ERROR: ' + error)
    if not errors:
        print(SECTIONS[args.section][1] + ' titles, short labels, aliases and content hashes verified.')
    sys.exit(bool(errors))
