"""Replace cheat-sheet example sections with the owner's verified source payloads.

Default is staging only. --write also backs up every affected file before applying.
Never executes examples or downloads new data.
"""
import argparse
import hashlib
import html
import importlib.util
import json
from pathlib import Path
import re
import shutil
from collections import Counter
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
SOURCE_FILE = ROOT / ".github/cheat-sheets/payload-playground-source.json"
CATALOG_FILE = ROOT / ".github/cheat-sheets/catalog.json"
EDITORIAL_FILE = ROOT / ".github/cheat-sheets/editorial-pages.json"
EDITORIAL_EDITION = "post-exploitation-migration-v1"
EDITORIAL_FILES = frozenset("cheat-sheets/" + slug + ".md" for slug in (
    "post-exploitation", "pivoting-port-forwarding", "chisel", "digital-forensics",
    "linux-privilege-escalation", "metasploit"))
SOURCE_ARCHIVE_SHA256 = "c78483d43fc2f4904a945e5e5e722bda82e8fe775189a835a2f81df0f93a24b7"
SERVICE_FILES = frozenset('cheat-sheets/' + slug + '.md' for slug in (
    'dns-enumeration', 'smb-enumeration', 'snmp-enumeration', 'kerberos-attacks'))


LANGUAGES = {"text", "bash", "powershell", "batch", "python", "javascript", "json",
             "html", "xml", "sql", "php", "ruby", "perl", "java", "c", "http", "yaml"}


def code_language(payload, slug="", category=""):
    """Conservative highlighting: classify the snippet, not its embedded code.

    A python -c command is shell syntax; URLs, encoded strings, tool-console
    workflows and ambiguous template fragments stay plain text.
    """
    text = payload.strip()
    lines = [line.strip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    code = "\n".join(lines)
    first = lines[0] if lines else ""
    if re.search(r"(?m)^\s*#include\s*[<\"]", text):
        return "c"
    if re.match(r"(?:GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS|CONNECT|TRACE)\s+(?:/|https?://|\*)|HTTP/[12]", first):
        return "http"
    if re.match(r"(?:Host|Origin|Referer|Forwarded|User-Agent|Accept(?:-[\w-]+)?|Connection|Upgrade|Sec-[\w-]+|Cookie|Set-Cookie|Content-[\w-]+|Transfer-Encoding|Authorization|Proxy-Authorization|Retry-After|Cache-Control|Pragma|Via|Location|Allow|Access-Control-[\w-]+|X-[\w-]+|CF-[\w-]+|True-Client-IP|Fastly-Client-IP):", first, re.I):
        return "http"
    if re.match(r"<\?php", text):
        return "php"
    markup = re.sub(r"\A(?:\s*<!--(?!#).*?-->\s*)+", "", text, flags=re.S)
    if re.match(r"<\?xml|<!DOCTYPE\s+[^>]*\[|<!ENTITY\b|<[A-Za-z_][\w.-]*:[A-Za-z_]", markup, re.I):
        return "xml"
    if text.startswith(("<", '\">', "'>", "#<")) and re.search(r"<[a-z][a-z0-9]*\b|<!--#", text, re.I):
        return "html"
    if text.startswith(("{", "[")):
        try:
            json.loads(text)
            return "json"
        except (ValueError, TypeError):
            pass
    if re.search(r"\b(?:New-Object|Invoke-WebRequest|Invoke-RestMethod|Get-ADUser|Get-ADComputer|Get-ChildItem|Get-Content|Set-ItemProperty|Start-Process)\b|\[System\.|\[Reflection\.", code, re.I):
        return "powershell"
    if re.match(r"(?:powershell(?:\.exe)?|pwsh|Import-Module|IEX|Invoke-[\w-]+|Get-[\w-]+|Set-[\w-]+|Test-[\w-]+|Add-[\w-]+|Remove-[\w-]+|Enable-[\w-]+|Disable-[\w-]+)\b", first, re.I):
        return "powershell"
    if re.match(r"\$(?:ExecutionContext|env:|[A-Za-z_]\w*\s*=)|\[(?:Ref|IO\.|Text\.|Convert|System\.)", first, re.I):
        return "powershell"
    if re.match(r"(?:\.\\[\w.-]+\.exe|[\w.-]+\.exe|icacls|cmdkey|vaultcmd|reg\s+save)\b", first, re.I):
        return "powershell" if first.startswith(".\\") else "batch"
    if re.match(r"(?:cmd(?:\.exe)?\s+/|reg\s+(?:query|add)|wmic\b|net\s+(?:user|localgroup|use|start)|netsh\b|sc(?:\.exe)?\s+(?:query|qc|config)|certutil\b|dir\s|whoami\s+/|Rubeus\.exe\b|SharpHound\.exe\b)", first, re.I):
        return "batch"
    shell_commands = r"(?:bash|sh|zsh|python[23]?|php|ruby|perl|node|lua|awk|gawk|busybox|nc|ncat|netcat|socat|telnet|curl|wget|nmap|ffuf|hashcat|sqlmap|gobuster|hydra|adb|frida|objection|drozer|ios|ssh|sshuttle|chisel|smbclient|rpcclient|nxc|crackmapexec|impacket-[\w-]+|kerbrute|certipy(?:-ad)?|bloodhound-python|evil-winrm|responder|dig|host|nslookup|dnsrecon|dnsenum|dnsx|amass|subfinder|puredns|massdns|feroxbuster|arjun|paramspider|katana|gau|waybackurls|httpx|wfuzz|grpcurl|grpcui|aws|gcloud|az|kubectl|docker|helm|git|grep|rg|cat|find|ls|id|sudo|echo|printf|touch|chmod|chown|cp|mv|rm|ln|tar|unzip|openssl|base64|xxd|strings|file|exiftool|binwalk|steghide|zsteg|tshark|tcpdump|wireshark|snmpwalk|snmpget|snmpbulkwalk|onesixtyone|trufflehog|gitleaks|npm|pip[3]?|pipx|apt|apt-get|msfconsole|msfvenom|msf-pattern_create|msf-pattern_offset|searchsploit|john|hashid|hash-identifier|hydra-wizard|medusa|patator|wscat|websocat|jwt_tool|jwt_tool\.py|java|javac|gcc|make|gdb|objdump|readelf|radare2|r2|aircrack-ng|airodump-ng|aireplay-ng|airmon-ng|hcxdumptool|hcxpcapngtool|reaver|bettercap|mitmproxy|swaks|dig|jq|sed|sort|head|tail|cut|xargs|tr|tee|timeout|watch|ping|ip|ifconfig|ss|netstat|ps|uname|env|export|unset|source|sleep|test|for|while)"
    if re.match(r"(?:\$\s+)?" + shell_commands + r"(?:\s|$)", first) or re.match(r"(?:\./|/usr/bin/|/bin/)[\w.-]+(?:\s|$)", first):
        return "bash"
    if re.match(r"(?:cd|mkdir|mount|umount|chroot|getcap|setcap|vim|nano|rclone|s3scanner|cloud_enum|nuclei|script|stty|reset|fg|nohup|setsid|crontab|systemctl|service|sftp|scp|rsync|dd|du|df|lsof|fuser|pspy|linpeas|enum4linux(?:-ng)?|smbmap|smbpasswd|ldapsearch|ldapwhoami|kinit|klist|kdestroy|kpasswd|netexec|ldapdomaindump|pypykatz|secretsdump\.py|GetUserSPNs\.py|GetNPUsers\.py|smbserver\.py|ntlmrelayx\.py|atexec\.py|psexec\.py|wmiexec\.py)\b", first):
        return "bash"
    if re.match(r"[A-Za-z_]\w*=\S", first) or (slug == "command-injection" and not re.search(r"%[0-9a-f]{2}", text, re.I)):
        return "batch" if "Windows" in category else "bash"
    if re.match(r"[;|&]+\s*(?:id|whoami|sleep|curl|ping|cat|ls|uname|env|find|wget|nslookup)\b|\$\((?:id|printf|whoami)\b", first):
        return "bash"
    if re.match(r"(?:import\s+\w|from\s+\w[\w.]*\s+import|def\s+\w+\(|async\s+def\s|class\s+\w+.*:)", first) or "#!/usr/bin/env python" in text:
        return "python"
    if re.match(r"(?:const|let|var)\s+\w|(?:async\s+)?function\s|(?:window|document|location|navigator|JSON|Object|Java|Interceptor|Process|Module|console)\.", first):
        return "javascript"
    if re.match(r"(?:SELECT|UNION\s+SELECT|INSERT\s+INTO|UPDATE\s+\w+\s+SET|DELETE\s+FROM|CREATE\s+TABLE)\b", first, re.I):
        return "sql"
    if slug == "sql-injection" and not re.search(r"%[0-9a-f]{2}", text, re.I):
        return "sql"
    if re.match(r"(?:#include\s*<|int\s+main\(|void\s+\w+\()", text):
        return "c"
    if re.match(r"(?:public\s+class|import\s+java\.|package\s+[\w.]+;)", text):
        return "java"
    if re.match(r"(?:apiVersion|kind|services):", first) and "\n" in text:
        return "yaml"
    return "text"


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=True, separators=(",", ":")).encode()).hexdigest()


def portable_payload(payload):
    # UTF-8 Markdown cannot hold lone UTF-16 surrogates. JSON's equivalent escape
    # retains their value rather than replacing them with a different character.
    payload = payload.replace("\r\n", "\n")
    return re.sub(r"[\ud800-\udfff\x00-\x08\x0b\x0c\x0e-\x1f]",
                  lambda match: "\\u%04x" % ord(match[0]), payload)


def render(existing, source):
    first_group = existing.find("<details")
    if first_group < 0 or "{% endhint %}" not in existing[:first_group]:
        raise ValueError("Missing introduction or first group")
    body = [existing[:first_group].rstrip(), ""]
    for category in source["categories"]:
        body.extend(["<details open>", "", "<summary>" + html.escape(category["name"]) + "</summary>", ""])
        for entry in category["entries"]:
            # Technical labels come from the source; keep existing original page
            # descriptions/introduction, not the source's marketing prose.
            label = entry.get("context") or entry["description"]
            label = re.sub(r"\s+", " ", label).strip()
            label = re.sub(r"(?i)\s+for authorized testing", "", label)
            if label.lower().startswith("authorized testing only"):
                label = "Request pacing and account lockout controls"
            label = html.escape(label, quote=True)
            payload = portable_payload(entry["payload"])
            if re.search(r"(?m)^```|\{%\s*(?:endcode|endhint)", payload):
                raise ValueError("Source payload contains a reserved block delimiter")
            body.extend(['{% code title="' + label + '" overflow="wrap" %}',
                         "```" + code_language(entry["payload"], source["slug"], category["name"]), payload, "```", "{% endcode %}", ""])
        body.extend(["</details>", ""])
    return "\n".join(body)


def blocks(markdown):
    return re.findall(r"\{% code\b[^\n]*%\}\n```[^\n]*\n(.*?)\n```\n\{% endcode %\}", markdown, re.S)


def verify_page(markdown, source):
    # Git/GitBook may serialize line endings differently; compare logical lines.
    markdown = markdown.replace("\r\n", "\n")
    expected = [portable_payload(e["payload"]) for c in source["categories"] for e in c["entries"]]
    if blocks(markdown) != expected:
        raise ValueError(f"Payload mismatch: {source['slug']}")
    groups = re.findall(r"<summary>(.*?)</summary>", markdown)
    if [html.unescape(g) for g in groups] != [c["name"] for c in source["categories"]]:
        raise ValueError(f"Category/order mismatch: {source['slug']}")


def imported_pages(catalog):
    """Preserve source order while excluding explicitly original additions."""
    pages = catalog["pages"]
    files = [page["file"] for page in pages]
    if len(set(files)) != len(files):
        raise ValueError("Duplicate catalog file")
    for page in pages:
        if not page.get("sourcePayloadSha256") and (page.get("origin") != "original" or page.get("topicReference")):
            raise ValueError("Non-imported catalog pages must be explicitly original")
    imported = [page for page in pages if page.get("sourcePayloadSha256")]
    if len(imported) != 97:
        raise ValueError("Expected 97 imported pages")
    return imported


def text_sha256(value):
    return hashlib.sha256(value.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def read_archive():
    text = SOURCE_FILE.read_text(encoding="utf-8")
    if text_sha256(text) != SOURCE_ARCHIVE_SHA256:
        raise ValueError("Archived source changed; the recovered 97-page baseline is immutable")
    return json.loads(text)


def editorial_pages(catalog):
    editions = {page["file"]: page for page in catalog["pages"] if page.get("edition")}
    if set(editions) != EDITORIAL_FILES or any(
            page["edition"] != EDITORIAL_EDITION or not page.get("sourcePayloadSha256")
            for page in editions.values()):
        raise ValueError("Catalog editorial editions must match the six reviewed migration pages")
    try:
        manifest = json.loads(EDITORIAL_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise ValueError("Missing or invalid editorial manifest") from error
    entries = manifest.get("pages", [])
    if manifest.get("version") != 1 or len(entries) != len(EDITORIAL_FILES) or {
            entry["file"] for entry in entries} != EDITORIAL_FILES:
        raise ValueError("Editorial manifest must match catalog editions exactly")
    reviewed = {entry["file"]: entry for entry in entries}
    for filename, entry in reviewed.items():
        if entry.get("sourcePayloadSha256") != editions[filename]["sourcePayloadSha256"]:
            raise ValueError("Editorial source provenance mismatch: " + filename)
        if (not entry.get("groups") or not all(isinstance(group, str) and group for group in entry["groups"])
                or not entry.get("blocksSha256") or not all(re.fullmatch(r"[0-9a-f]{64}", value) for value in entry["blocksSha256"])
                or not re.fullmatch(r"[0-9a-f]{64}", entry.get("contentSha256", ""))):
            raise ValueError("Invalid editorial hashes or groups: " + filename)
    return reviewed


def verify_editorial(markdown, entry):
    markdown = markdown.replace("\r\n", "\n")
    groups = [html.unescape(group) for group in re.findall(r"<summary>(.*?)</summary>", markdown)]
    if groups != entry["groups"]:
        raise ValueError("Editorial group/order mismatch: " + entry["file"])
    if [text_sha256(payload) for payload in blocks(markdown)] != entry["blocksSha256"]:
        raise ValueError("Editorial code mismatch: " + entry["file"])
    if text_sha256(markdown) != entry["contentSha256"]:
        raise ValueError("Editorial content mismatch: " + entry["file"])


def staged_text(existing, source, page, reviewed):
    if page.get('publishedFile'):
        raise ValueError('Cannot recreate a retired service page: ' + page['file'])
    if page.get("edition"):
        entry = reviewed.get(page["file"])
        if page["edition"] != EDITORIAL_EDITION or not entry:
            raise ValueError("Cannot regenerate an unreviewed editorial page")
        verify_editorial(existing, entry)
        return existing
    rendered = render(existing, source)
    verify_page(rendered, source)
    return rendered


def language_sources(bundle, reviewed):
    # Reviewed full-content hashes cover fence languages too; never rewrite them.
    return (source for source in bundle["pages"] if source["file"] not in reviewed and source["file"] not in SERVICE_FILES)


def verify_installed():
    bundle = read_archive()
    catalog = json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
    imported = imported_pages(catalog)
    reviewed = editorial_pages(catalog)
    spec = importlib.util.spec_from_file_location('service_migration', ROOT / '.github/scripts/check-service-migration.py')
    service_migration = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(service_migration)
    migrated_count = service_migration.verify(ROOT, bundle, catalog)
    if len(bundle["pages"]) != 97:
        raise ValueError("Expected 97 imported pages")
    count = 0
    for source, page in zip(bundle["pages"], imported, strict=True):
        if source["file"] != page["file"] or source["url"] != page["topicReference"]:
            raise ValueError("Source/catalog mapping mismatch")
        payloads = [e["payload"] for c in source["categories"] for e in c["entries"]]
        if digest(payloads) != source["payloadListSha256"] or page["sourcePayloadSha256"] != source["payloadListSha256"]:
            raise ValueError("Source payload digest mismatch")
        if page.get('publishedFile'):
            # The source record stays in the immutable 97-page mapping. Its
            # reviewed published destination is verified by the migration check.
            if page['file'] not in SERVICE_FILES:
                raise ValueError('Unreviewed service destination: ' + page['file'])
        else:
            markdown = (ROOT / page["file"]).read_bytes().decode("utf-8")
            if page["file"] in reviewed:
                verify_editorial(markdown, reviewed[page["file"]])
            else:
                verify_page(markdown, source)
        count += len(payloads)
    if count != bundle["totalPayloads"] or count != 3149:
        raise ValueError("Source total mismatch")
    published_count = sum(len(blocks((ROOT / page.get('publishedFile', page['file'])).read_text(encoding="utf-8"))) for page in catalog["pages"])
    print(f"Archived source verified: 97 pages, {count} payloads; immutable recovered baseline.")
    print(f"Published content verified: {97 - len(reviewed) - len(SERVICE_FILES)} exact-source pages, {len(reviewed)} reviewed editorial pages, four curated services ({migrated_count} reviewed source examples), {len(catalog['pages']) - 97} original pages; {published_count} current examples.")
    print(f"Display-only representations: {bundle['unicodeEscapes']} lone surrogate, {bundle['controlEscapes']} control character, {bundle['crlfEntries']} CRLF entries. Raw values retained in source bundle.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--apply-languages", action="store_true", help="Change only opening fence language tags, with a backup")
    args = parser.parse_args()
    if args.apply_languages:
        verify_installed()
        bundle = read_archive()
        reviewed = editorial_pages(json.loads(CATALOG_FILE.read_text(encoding="utf-8")))
        changes = []
        counts = Counter()
        for source in language_sources(bundle, reviewed):
            path = ROOT / source["file"]
            existing = path.read_bytes().decode("utf-8")
            entries = [(category["name"], entry) for category in source["categories"] for entry in category["entries"]]
            index = 0
            def replace(match):
                nonlocal index
                category, entry = entries[index]
                index += 1
                language = code_language(entry["payload"], source["slug"], category)
                assert language in LANGUAGES
                counts[language] += 1
                return match.group(1) + language
            changed = re.sub(r"(\{% code\b[^\n]*%\}\r?\n```)[^\r\n]*", replace, existing)
            if index != len(entries):
                raise ValueError("Code block count mismatch")
            verify_page(changed, source)
            changes.append((path, changed))
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        backup = ROOT / ".local" / ("payload-playground-languages-" + stamp)
        for path, changed in changes:
            target = backup / path.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
        for path, changed in changes:
            path.write_bytes(changed.encode("utf-8"))
        verify_installed()
        print("Languages:", dict(counts.most_common()))
        print("Backup:", backup)
        return
    if args.verify:
        verify_installed()
        return
    if not args.snapshot or not args.output:
        parser.error("--snapshot and --output required for migration")
    if args.output.exists():
        parser.error("Output must be a new directory")
    manifest = json.loads((args.snapshot / "manifest.json").read_text(encoding="utf-8"))
    if not manifest["complete"] or manifest["errors"] or len(manifest["pages"]) != 97:
        raise ValueError("Snapshot is not complete")
    catalog = json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
    verify_installed()
    archive = read_archive()
    reviewed = editorial_pages(catalog)
    references = {p["slug"]: p for p in manifest["pages"]}
    bundle = {"source": manifest["source"], "totalPayloads": 0, "unicodeEscapes": 0,
              "controlEscapes": 0, "crlfEntries": 0,
              "verification": "Payloads and category ordering recovered from owner site; not execution-tested.", "pages": []}
    staged = []
    for page in imported_pages(catalog):
        slug = page["topicReference"].rstrip("/").split("/")[-1]
        record = references[slug]
        raw = (args.snapshot / "html" / f"{slug}.html").read_bytes()
        if hashlib.sha256(raw).hexdigest() != record["htmlSha256"]:
            raise ValueError(f"Raw snapshot hash mismatch: {slug}")
        source = json.loads((args.snapshot / "json" / f"{slug}.json").read_text(encoding="utf-8"))
        payloads = [e["payload"] for c in source["categories"] for e in c["entries"]]
        if digest(payloads) != record["payloadListSha256"] or len(payloads) != record["payloads"]:
            raise ValueError(f"Source data mismatch: {slug}")
        source.update({"file": page["file"], "url": record["url"],
                       "payloadListSha256": record["payloadListSha256"], "fetchedAt": record["fetchedAt"]})
        if not page.get('publishedFile'):
            existing = (ROOT / page["file"]).read_text(encoding="utf-8")
            rendered = staged_text(existing, source, page, reviewed)
            staged.append((page["file"], rendered))
        bundle["pages"].append(source)
        bundle["totalPayloads"] += len(payloads)
        bundle["unicodeEscapes"] += sum(len(re.findall(r"[\ud800-\udfff]", p)) for p in payloads)
        bundle["controlEscapes"] += sum(len(re.findall(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", p)) for p in payloads)
        bundle["crlfEntries"] += sum("\r\n" in p for p in payloads)
        if not page.get("edition") and not page.get('publishedFile'):
            page["examples"] = len(payloads)
            page["sections"] = len(source["categories"])
        page["sourcePayloadSha256"] = record["payloadListSha256"]
    if bundle["totalPayloads"] != 3149:
        raise ValueError("Unexpected source total")
    if digest(bundle) != digest(archive):
        raise ValueError("Snapshot reconstruction differs from the immutable archived baseline")
    args.output.mkdir(parents=True, exist_ok=False)
    for filename, text in staged:
        target = args.output / "staged" / filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")
    if args.write:
        backup = args.output / "backup"
        for filename, _ in staged:
            target = backup / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / filename, target)
        backup_catalog = backup / CATALOG_FILE.relative_to(ROOT)
        backup_catalog.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(CATALOG_FILE, backup_catalog)
        if SOURCE_FILE.exists():
            shutil.copy2(SOURCE_FILE, backup / SOURCE_FILE.relative_to(ROOT))
        for filename, text in staged:
            (ROOT / filename).write_text(text, encoding="utf-8", newline="\n")
        # The checked-in source archive is deliberately never overwritten.
        CATALOG_FILE.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        verify_installed()
    print(f"{'Updated' if args.write else 'Staged'} {len(staged)} derived pages; {len(reviewed)} reviewed editions retained; four retired service pages not recreated. Archived baseline: {bundle['totalPayloads']} payloads. Output: {args.output}")


if __name__ == "__main__":
    main()
