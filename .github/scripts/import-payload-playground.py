"""Replace cheat-sheet example sections with the owner's verified source payloads.

Default is staging only. --write also backs up every affected file before applying.
Never executes examples or downloads new data.
"""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[2]
SOURCE_FILE = ROOT / ".github/cheat-sheets/payload-playground-source.json"
CATALOG_FILE = ROOT / ".github/cheat-sheets/catalog.json"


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
                         "```text", payload, "```", "{% endcode %}", ""])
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


def verify_installed():
    bundle = json.loads(SOURCE_FILE.read_text(encoding="utf-8"))
    catalog = json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
    if len(bundle["pages"]) != 97 or len(catalog["pages"]) != 97:
        raise ValueError("Expected 97 imported pages")
    count = 0
    for source, page in zip(bundle["pages"], catalog["pages"], strict=True):
        if source["file"] != page["file"] or source["url"] != page["topicReference"]:
            raise ValueError("Source/catalog mapping mismatch")
        payloads = [e["payload"] for c in source["categories"] for e in c["entries"]]
        if digest(payloads) != source["payloadListSha256"]:
            raise ValueError("Source payload digest mismatch")
        verify_page((ROOT / page["file"]).read_bytes().decode("utf-8"), source)
        count += len(payloads)
    if count != bundle["totalPayloads"] or count != 3149:
        raise ValueError("Source total mismatch")
    print(f"Source fidelity passed: 97 pages, {count} payloads; no missing, extra or reordered entries.")
    print(f"Display-only representations: {bundle['unicodeEscapes']} lone surrogate, {bundle['controlEscapes']} control character, {bundle['crlfEntries']} CRLF entries. Raw values retained in source bundle.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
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
    references = {p["slug"]: p for p in manifest["pages"]}
    bundle = {"source": manifest["source"], "totalPayloads": 0, "unicodeEscapes": 0,
              "controlEscapes": 0, "crlfEntries": 0,
              "verification": "Payloads and category ordering recovered from owner site; not execution-tested.", "pages": []}
    staged = []
    for page in catalog["pages"]:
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
        existing = (ROOT / page["file"]).read_text(encoding="utf-8")
        rendered = render(existing, source)
        verify_page(rendered, source)
        staged.append((page["file"], rendered))
        bundle["pages"].append(source)
        bundle["totalPayloads"] += len(payloads)
        bundle["unicodeEscapes"] += sum(len(re.findall(r"[\ud800-\udfff]", p)) for p in payloads)
        bundle["controlEscapes"] += sum(len(re.findall(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", p)) for p in payloads)
        bundle["crlfEntries"] += sum("\r\n" in p for p in payloads)
        page["examples"] = len(payloads)
        page["sections"] = len(source["categories"])
        page["sourcePayloadSha256"] = record["payloadListSha256"]
    if bundle["totalPayloads"] != 3149:
        raise ValueError("Unexpected source total")
    catalog["scope"] = "Complete owner-site payload import from Payload Playground; existing original page introductions and navigation preserved."
    catalog["verification"] = "All 97 payload lists and category orders compared with verified source snapshots; no target execution."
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
        SOURCE_FILE.write_text(json.dumps(bundle, ensure_ascii=True, indent=2) + "\n", encoding="utf-8", newline="\n")
        CATALOG_FILE.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        verify_installed()
    print(f"{'Imported' if args.write else 'Staged'} 97 pages / {bundle['totalPayloads']} payloads. Output: {args.output}")


if __name__ == "__main__":
    main()
