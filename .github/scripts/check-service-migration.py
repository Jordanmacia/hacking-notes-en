"""Verify the four consolidated service references; never execute examples."""

from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
    'cheat-sheets/dns-enumeration.md': 'ports-and-services/dns.md',
    'cheat-sheets/smb-enumeration.md': 'ports-and-services/smb-rpc.md',
    'cheat-sheets/snmp-enumeration.md': 'ports-and-services/snmp.md',
    'cheat-sheets/kerberos-attacks.md': 'ports-and-services/kerberos.md',
}
ARCHIVE_SHA256 = 'c78483d43fc2f4904a945e5e5e722bda82e8fe775189a835a2f81df0f93a24b7'


def text_hash(text):
    return hashlib.sha256(text.replace('\r\n', '\n').encode('utf-8')).hexdigest()


def blocks(text):
    return re.findall(r'\{% code\b[^\n]*%\}\n```[^\n]*\n(.*?)\n```\n\{% endcode %\}',
                      text.replace('\r\n', '\n'), re.S)


def records(root=ROOT):
    data = json.loads((Path(root) / '.github/cheat-sheets/service-migration.json').read_text(encoding='utf-8'))
    pages = data.get('pages', [])
    if (data.get('version') != 1 or data.get('edition') != 'focused-services-v2'
            or len(pages) != 4 or {p['source']: p['target'] for p in pages} != EXPECTED):
        raise ValueError('Service migration must cover DNS, SMB, SNMP and Kerberos exactly once')
    return {p['source']: p for p in pages}


def verify(root=ROOT, archive=None, catalog=None):
    root = Path(root)
    migrated = records(root)
    if archive is None:
        raw = (root / '.github/cheat-sheets/payload-playground-source.json').read_text(encoding='utf-8')
        if text_hash(raw) != ARCHIVE_SHA256:
            raise ValueError('The immutable source archive changed')
        archive = json.loads(raw)
    if catalog is None:
        catalog = json.loads((root / '.github/cheat-sheets/catalog.json').read_text(encoding='utf-8'))
    sources = {p['file']: p for p in archive['pages']}
    indexed = {p['file']: p for p in catalog['pages']}
    published = {p['file']: p['publishedFile'] for p in catalog['pages'] if p.get('publishedFile')}
    if published != EXPECTED:
        raise ValueError('Catalog publishedFile mappings differ from the four reviewed migrations')
    routes = dict(re.findall(r'(?m)^  ([a-zA-Z0-9_./-]+): ([a-zA-Z0-9_./-]+\.md)\s*$',
                             (root / '.gitbook.yaml').read_text(encoding='utf-8')))
    summary = (root / 'SUMMARY.md').read_text(encoding='utf-8')
    categories = json.loads((root / '.github/cheat-sheets/categories.json').read_text(encoding='utf-8'))
    linked = []
    total = 0
    for filename, entry in migrated.items():
        source = sources[filename]
        if (entry['sourcePayloadSha256'] != source['payloadListSha256']
                or indexed[filename]['sourcePayloadSha256'] != source['payloadListSha256']):
            raise ValueError('Migrated source provenance mismatch: ' + filename)
        expected = []
        for group in source['categories']:
            for item in group['entries']:
                expected.append((group['name'], text_hash(item['payload'])))
        coverage = entry['sourceBlocks']
        if [(block['sourceGroup'], block['sourcePayloadSha256']) for block in coverage] != expected:
            raise ValueError('Missing, reordered or altered source coverage: ' + filename)
        text = (root / entry['target']).read_text(encoding='utf-8')
        hashes = [text_hash(payload) for payload in blocks(text)]
        if hashes != entry['publishedBlocksSha256'] or text_hash(text) != entry['contentSha256']:
            raise ValueError('Consolidated service content changed: ' + entry['target'])
        groups = [html.unescape(group) for group in re.findall(r'<summary>(.*?)</summary>', text)]
        if groups != entry['groups']:
            raise ValueError('Consolidated service groups changed: ' + entry['target'])
        for block in coverage:
            if block.get('disposition') == 'retained':
                if (block.get('publishedPayloadSha256') != block['sourcePayloadSha256']
                        or block['publishedPayloadSha256'] not in hashes):
                    raise ValueError('A selected source example is missing from its service: ' + filename)
            elif block.get('disposition') == 'omitted':
                if not block.get('reason', '').strip() or block.get('publishedPayloadSha256'):
                    raise ValueError('Omitted source examples need an editorial reason: ' + filename)
            else:
                raise ValueError('Unreviewed source disposition: ' + filename)
        if not 4 <= len(hashes) <= 16 or len(hashes) != len(set(hashes)):
            raise ValueError('Service examples must be focused and unique: ' + entry['target'])
        if (root / filename).exists() or re.search(r'\]\(' + re.escape(filename) + r'(?:[ "#)]|$)', summary):
            raise ValueError('A duplicate service page remains: ' + filename)
        for alias in entry['routeAliases']:
            if routes.get(alias) != entry['target']:
                raise ValueError('Missing migrated service alias: ' + alias)
        if len(re.findall(r'\]\(' + re.escape(entry['target']) + r'\)', summary)) != 1:
            raise ValueError('Consolidated service needs exactly one sidebar entry: ' + entry['target'])
        total += len(coverage)
    for category in categories['categories']:
        text = (root / 'cheat-sheets/categories' / (category['slug'] + '.md')).read_text(encoding='utf-8')
        actual = re.findall(r'<a href="\.\./\.\./(ports-and-services/[a-z-]+\.md)">', text)
        if actual != category.get('linkedServices', []):
            raise ValueError('Cross-section service cards differ from category manifest: ' + category['slug'])
        if any(filename in migrated for filename in category['pages']):
            raise ValueError('Retired service remains a local category page: ' + category['slug'])
        linked.extend(actual)
    if Counter(linked) != Counter(EXPECTED.values()):
        raise ValueError('Each migrated service must remain discoverable from one Cheat Sheets card')
    return total


if __name__ == '__main__':
    try:
        print(f'Four curated service pages verified: {verify()} source decisions, selected commands, cards and legacy aliases.')
    except (OSError, ValueError, KeyError) as error:
        print('ERROR: ' + str(error))
        sys.exit(1)
