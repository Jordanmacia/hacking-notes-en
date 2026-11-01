"""Validate the service handbook and its retired routes without executing examples."""

from html.parser import HTMLParser
import html
import importlib.util
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[2]


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.extend(value for name, value in attrs if name == 'href' and value)


def prose(text):
    return re.sub(r'(?ms)^```[^\n]*\n.*?^```\s*$', '', text)


def links(text):
    text = prose(text)
    parser = PageLinks()
    parser.feed(text)
    return parser.links + re.findall(r'\[[^\]\n]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)', text)


def destination(filename, url):
    parts = urlsplit(url)
    if parts.scheme or parts.netloc or not parts.path:
        return None
    path = posixpath.normpath(posixpath.join(posixpath.dirname(filename), unquote(parts.path)))
    if path.endswith('/') or not posixpath.splitext(path)[1]:
        path = posixpath.join(path, 'README.md')
    return path


def validate(root=ROOT):
    root = Path(root)
    catalog = json.loads((root / '.github/ports-and-services/catalog.json').read_text(encoding='utf-8'))
    migration = json.loads((root / '.github/ports-and-services/migration.json').read_text(encoding='utf-8'))
    failures = []
    pages = catalog['pages']
    expected = ['ports-and-services/README.md'] + [page['file'] for page in pages]
    actual = {p.relative_to(root).as_posix() for p in (root / 'ports-and-services').rglob('*.md')}
    if catalog.get('version') != 1 or len(pages) != 16 or len(set(expected)) != 17 or actual != set(expected):
        failures.append('Expected exactly 16 unique service pages and one landing page')
    if any(not re.fullmatch(r'ports-and-services/[a-z-]+\.md', page['file']) for page in pages):
        failures.append('Every service must be a direct child of ports-and-services')
    if len({page['label'] for page in pages}) != len(pages):
        failures.append('Duplicate service labels')
    if catalog.get('edition') != 'focused-services-v2':
        failures.append('Missing focused service edition')
    port_order = [page.get('sortPort', 0) for page in pages]
    if port_order != sorted(port_order) or len(set(port_order)) != len(pages):
        failures.append('Services must be ordered by their first displayed port')
    for page in pages:
        if (not re.fullmatch(r'\d+(?:/\d+)* - .+', page['label'])
                or int(page['label'].split('/')[0].split(' - ')[0]) != page.get('sortPort')
                or page['title'] != page['label']):
            failures.append('Service title must use port - service: ' + page['file'])

    summary = (root / 'SUMMARY.md').read_text(encoding='utf-8')
    navigation = re.findall(r'(?m)^( *)\* \[([^\]]+)\]\((ports-and-services/[^\s)]+)\)$', summary)
    expected_nav = [('', 'Ports and Services', expected[0])] + [('  ', page['label'], page['file']) for page in pages]
    if navigation != expected_nav:
        failures.append('Service navigation must match catalog order with no nested subpages')
    home = (root / expected[0]).read_text(encoding='utf-8')
    cards = re.findall(r'<a href="([a-z-]+\.md)">', home)
    if cards != [Path(page['file']).name for page in pages]:
        failures.append('Landing-page cards must match the service catalog exactly')
    card_rows = re.findall(r'<tr>(?:(?!</tr>).)*<a href="[a-z-]+\.md">(?:(?!</tr>).)*</tr>', home, re.S)
    palette = {'red', 'orange', 'yellow', 'green', 'cyan', 'blue', 'purple', 'violet'}

    for page in pages:
        filename = page['file']
        path = root / filename
        if not path.is_file():
            continue
        text = path.read_text(encoding='utf-8')
        if not text.startswith('---\n') or text.count('\n---\n') != 1:
            failures.append('Invalid frontmatter: ' + filename)
            continue
        front, body = text[4:].split('\n---\n', 1)
        try:
            title = json.loads(re.search(r'(?m)^title: (.+)$', front)[1])
        except (TypeError, ValueError):
            title = None
        if title != page['title'] or re.findall(r'(?m)^# (.+)$', prose(body)) != [page['label']]:
            failures.append('Page title or H1 differs from catalog: ' + filename)
        try:
            description = json.loads(re.search(r'(?m)^description: (.+)$', front)[1])
        except (TypeError, ValueError):
            description = None
        icon = re.search(r'(?m)^icon: (.+)$', front)
        color = page.get('color')
        if description != page['description'] or not icon or icon[1] != page['icon']:
            failures.append('Page description or icon differs from catalog: ' + filename)
        if color not in palette or not page.get('cardPorts'):
            failures.append('Missing service color or compact port label: ' + filename)
        else:
            badge = '<i class="fa-' + page['icon'] + '" style="color:' + color + ';">:' + page['icon'] + ':</i>'
            if badge not in body or '<strong>' + html.escape(page['cardPorts']) + '</strong>' not in body:
                failures.append('Page icon/color/port badge differs from catalog: ' + filename)
            rows = [row for row in card_rows if '<a href="' + Path(filename).name + '">' in row]
            if (len(rows) != 1 or badge not in rows[0]
                    or '<h4>' + html.escape(page['label']) + '</h4>' not in rows[0]
                    or '<strong>' + html.escape(page['cardPorts']) + '</strong>' not in rows[0]
                    or html.escape(page['description']) not in rows[0]):
                failures.append('Landing card title, description, icon, color or ports differ from page: ' + filename)
        if re.search(r'<img\b|<figure\b|!\[', body):
            failures.append('Screenshots are not part of a service cheat sheet: ' + filename)
        if re.search(r'(?im)^## (?:Quick start|Troubleshooting|References(?: and next steps)?|Continue the assessment)\b', body):
            failures.append('Service pages must contain task commands rather than helper sections: ' + filename)
        count = body.count('<details open>')
        if count < 2 or count != body.count('</details>') or count != body.count('<summary>'):
            failures.append('Unbalanced service task groups: ' + filename)
        blocks = re.findall(r'(?ms)^```([a-z]+)\n(.*?)^```\s*$', body)
        wrappers = re.findall(r'\{% code title="[^"]+" overflow="wrap" %\}', body)
        if not blocks or len(blocks) != len(wrappers) or len(blocks) != body.count('{% endcode %}'):
            failures.append('Every example needs a titled code wrapper: ' + filename)
        if not 4 <= len(blocks) <= 16:
            failures.append('Keep each service focused: expected 4 to 16 useful command blocks: ' + filename)
        if len({payload.strip() for _, payload in blocks}) != len(blocks):
            failures.append('Repeated command blocks in service page: ' + filename)
        if any(language not in {'bash', 'text', 'sql', 'powershell', 'batch'} or not payload.strip() for language, payload in blocks):
            failures.append('Invalid or empty command block: ' + filename)
        if not page['sources'] or not all(url.startswith('https://') for url in page['sources']):
            failures.append('Missing research provenance in service catalog: ' + filename)
        for url in links(text):
            target = destination(filename, url)
            if target and not (root / target).is_file():
                failures.append('Broken local service link: ' + filename + ' -> ' + target)

    pairs = re.findall(r'(?m)^  ([a-zA-Z0-9_./-]+): ([a-zA-Z0-9_./-]+\.md)\s*$',
                       (root / '.gitbook.yaml').read_text(encoding='utf-8'))
    redirects = dict(pairs)
    if len(redirects) != len(pairs):
        failures.append('Duplicate GitBook redirect paths')
    for page in pages:
        aliases = page.get('routeAliases', [])
        if not aliases or len(aliases) != len(set(aliases)) or any(redirects.get(alias) != page['file'] for alias in aliases):
            failures.append('Missing compatibility alias for numbered service title: ' + page['file'])
    rows = migration['pages']
    if migration.get('version') != 1 or len(rows) != 53 or len({row['source'] for row in rows}) != 53:
        failures.append('Migration must account for all 53 original pages')
    retired = set()
    for row in rows:
        source, target = row['source'], row['target']
        if not (root / target).is_file():
            failures.append('Missing migration destination: ' + target)
        if source == target:
            if row['action'] != 'retained':
                failures.append('Invalid retained-page action: ' + source)
            continue
        retired.add(source)
        if row['action'] not in {'consolidated', 'retired-to-writeup'}:
            failures.append('Invalid migration action: ' + source)
        if (root / source).exists():
            failures.append('Retired service page still exists: ' + source)
        alias = source.removesuffix('/README.md').removesuffix('.md')
        if redirects.get(alias) != target:
            failures.append('Missing legacy service redirect: ' + alias)
    for alias, target in pairs:
        if target in retired or (alias.startswith('ports-and-services/') and not (root / target).is_file()):
            failures.append('Stale service redirect target: ' + alias)

    spec = importlib.util.spec_from_file_location('service_migration', root / '.github/scripts/check-service-migration.py')
    service_migration = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(service_migration)
    try:
        service_migration.verify(root)
    except (OSError, ValueError, KeyError) as error:
        failures.append('Cheat Sheets service migration: ' + str(error))
    retired.update(service_migration.EXPECTED)

    # Cross-references must be updated as well as sidebar entries. Exclude private
    # maintenance manifests and ignored backups, and never interpret fenced code.
    for top in root.iterdir():
        if top.name.startswith('.'):
            continue
        files = top.rglob('*.md') if top.is_dir() else [top] if top.suffix == '.md' else []
        for path in files:
            filename = path.relative_to(root).as_posix()
            for url in links(path.read_text(encoding='utf-8-sig')):
                target = destination(filename, url)
                if target in retired:
                    failures.append('Incoming link still points to a retired service: ' + filename + ' -> ' + target)
    # The only changed shared cheat sheet is an already reviewed editorial page.
    # Check its payload hashes as well as prose, without imposing unrelated source
    # migrations on this service-only workflow.
    spec = importlib.util.spec_from_file_location('payload_import', root / '.github/scripts/import-payload-playground.py')
    payload_import = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(payload_import)
    reviewed = json.loads((root / '.github/cheat-sheets/editorial-pages.json').read_text(encoding='utf-8'))
    filename = 'cheat-sheets/pivoting-port-forwarding.md'
    entries = [page for page in reviewed['pages'] if page['file'] == filename]
    if len(entries) != 1:
        failures.append('Missing shared pivoting editorial record')
    else:
        try:
            payload_import.verify_editorial((root / filename).read_text(encoding='utf-8'), entries[0])
        except ValueError as error:
            failures.append('Shared pivoting content: ' + str(error))
    return failures


if __name__ == '__main__':
    errors = validate()
    for error in errors:
        print('ERROR: ' + error)
    if not errors:
        print('16 service pages, flat navigation, code blocks, local links and 53 migration destinations verified.')
    sys.exit(bool(errors))
