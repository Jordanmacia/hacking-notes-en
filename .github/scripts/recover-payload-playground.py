"""Recover the owner's public cheat sheets without running JavaScript or payloads.

Writes only to a new snapshot directory. Does not edit published Markdown.
Python standard library only; HTTP retrieval is equivalent to curl -fsSL.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import time
from urllib.request import Request, urlopen


BASE = "https://payloadplayground.com"
DECODER = json.JSONDecoder()


class IndexParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.cards = {}
        self.current = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href", "")
            match = re.fullmatch(r"/cheatsheets/([a-z0-9-]+)/?", href)
            self.current = match.group(1) if match else None
            self.parts = []

    def handle_data(self, data):
        if self.current:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.current:
            text = " ".join(self.parts)
            count = re.search(r"(\d+)\s+payloads?", text)
            if count:
                self.cards[self.current] = int(count.group(1))
            self.current = None


class PayloadParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.payloads = []
        self.parts = None

    def handle_starttag(self, tag, attrs):
        if tag == "code" and "select-all" in dict(attrs).get("class", "").split():
            self.parts = []

    def handle_data(self, data):
        if self.parts is not None:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "code" and self.parts is not None:
            self.payloads.append("".join(self.parts))
            self.parts = None


def display_text(value):
    # HTML cannot display lone UTF-16 surrogates; compare their replacement glyph.
    return re.sub(r"[\ud800-\udfff]", "\ufffd", value).replace("\r\n", "\n")


def fetch(url):
    for attempt in range(3):
        try:
            request = Request(url, headers={"User-Agent": "OwnerCheatSheetRecovery/1.0"})
            with urlopen(request, timeout=45) as response:
                if response.headers.get_content_type() != "text/html":
                    raise ValueError(f"Unexpected content type: {url}")
                return response.read()
        except Exception:
            if attempt == 2:
                raise
            time.sleep(attempt + 1)


def flight_text(html):
    chunks = re.findall(r'self\.__next_f\.push\((\[1,.*?\])\)</script>', html, re.S)
    return "".join(json.loads(chunk)[1] for chunk in chunks)


def text_references(flight):
    """Read React Flight length-prefixed UTF-8 text records, without eval."""
    # Malformed UTF-16 is intentional in some fuzzing payloads. Retain it.
    data = flight.encode("utf-8", errors="surrogatepass")
    result = {}
    position = 0
    while position < len(data):
        marker = re.match(rb"([0-9a-f]+):T([0-9a-f]+),", data[position:])
        if marker:
            start = position + marker.end()
            end = start + int(marker.group(2), 16)
            if end > len(data):
                raise ValueError("Truncated React Flight text record")
            result[marker.group(1).decode()] = data[start:end].decode("utf-8", errors="surrogatepass")
            position = end
        else:
            newline = data.find(b"\n", position)
            if newline < 0:
                break
            position = newline + 1
    return result


def resolve(value, references):
    if isinstance(value, dict):
        return {key: resolve(item, references) for key, item in value.items()}
    if isinstance(value, list):
        return [resolve(item, references) for item in value]
    if isinstance(value, str):
        if value.startswith("$$"):
            return value[1:]
        if re.fullmatch(r"\$[0-9a-f]+", value):
            key = value[1:]
            if key not in references:
                raise ValueError(f"Unresolved React Flight reference: {value}")
            return references[key]
    return value


def extract(html, slug, expected_count):
    flight = flight_text(html)
    candidates = []
    for marker in re.finditer(r'"cheatsheet"\s*:\s*', flight):
        sheet, _ = DECODER.raw_decode(flight, marker.end())
        if isinstance(sheet, dict) and sheet.get("slug") == slug:
            candidates.append(resolve(sheet, text_references(flight)))
    if len(candidates) != 1:
        raise ValueError(f"{slug}: expected one source object, found {len(candidates)}")
    sheet = candidates[0]
    categories = sheet.get("categories")
    if not isinstance(categories, list) or not categories:
        raise ValueError(f"{slug}: missing categories")
    count = 0
    for category in categories:
        if not category.get("name") or not category.get("entries"):
            raise ValueError(f"{slug}: empty category")
        for entry in category["entries"]:
            if not isinstance(entry.get("payload"), str) or not entry["payload"]:
                raise ValueError(f"{slug}: missing payload")
            if not isinstance(entry.get("description"), str):
                raise ValueError(f"{slug}: missing description")
            count += 1
    if count != expected_count:
        raise ValueError(f"{slug}: index advertises {expected_count}, recovered {count}")
    visible = PayloadParser()
    visible.feed(html)
    payloads = [entry["payload"] for group in categories for entry in group["entries"]]
    if [display_text(p) for p in visible.payloads] != [display_text(p) for p in payloads]:
        raise ValueError(f"{slug}: visible HTML payloads differ from source JSON")
    return sheet, count


def save_json(path, value):
    # ASCII JSON escapes preserve even lone UTF-16 surrogates losslessly.
    path.write_text(json.dumps(value, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")


def recover_one(slug, expected_count, output):
    url = f"{BASE}/cheatsheets/{slug}"
    raw = fetch(url)
    sheet, count = extract(raw.decode("utf-8"), slug, expected_count)
    # Preserve raw response as evidence as well as lossless decoded source data.
    (output / "html" / f"{slug}.html").write_bytes(raw)
    save_json(output / "json" / f"{slug}.json", sheet)
    payloads = [entry["payload"] for group in sheet["categories"] for entry in group["entries"]]
    serialized = json.dumps(payloads, ensure_ascii=True, separators=(",", ":")).encode("utf-8")
    # Read the written snapshot back; confirm no encoding or serialization drift.
    if json.loads((output / "json" / f"{slug}.json").read_text(encoding="utf-8")) != sheet:
        raise ValueError(f"{slug}: snapshot round-trip mismatch")
    return {"slug": slug, "url": url, "fetchedAt": datetime.now(timezone.utc).isoformat(),
            "categories": len(sheet["categories"]), "payloads": count,
            "htmlSha256": hashlib.sha256(raw).hexdigest(),
            "payloadListSha256": hashlib.sha256(serialized).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New directory; existing paths are refused")
    parser.add_argument("--slugs", nargs="+", help="Optional pilot selection; default: every index card")
    parser.add_argument("--workers", type=int, default=3, choices=range(1, 5))
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output already exists; choose a new directory (no overwrite)")
    raw_index = fetch(f"{BASE}/cheatsheets/")
    index = IndexParser()
    index.feed(raw_index.decode("utf-8"))
    if len(index.cards) != 97:
        raise ValueError(f"Index changed: expected 97 cards, found {len(index.cards)}; review before proceeding")
    slugs = args.slugs or list(index.cards)
    if len(slugs) != len(set(slugs)) or any(slug not in index.cards for slug in slugs):
        parser.error("Slugs must be unique and present in the live index")
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output / "html").mkdir()
    (args.output / "json").mkdir()
    (args.output / "html" / "index.html").write_bytes(raw_index)
    manifest = {"source": BASE, "indexSha256": hashlib.sha256(raw_index).hexdigest(),
                "verification": "Exact decoded source data; index counts, visible HTML payload order/content, and JSON round-trip checked. HTML surrogate display normalized only for comparison. Not execution-tested.",
                "requestedPages": len(slugs), "complete": False, "pages": [], "errors": []}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = {pool.submit(recover_one, slug, index.cards[slug], args.output): slug for slug in slugs}
        for job in as_completed(jobs):
            slug = jobs[job]
            try:
                result = job.result()
                manifest["pages"].append(result)
                print(f"OK {slug}: {result['payloads']} payloads / {result['categories']} categories", flush=True)
            except Exception as error:
                manifest["errors"].append({"slug": slug, "error": str(error)})
                print(f"ERROR {slug}: {error}", flush=True)
    manifest["pages"].sort(key=lambda page: slugs.index(page["slug"]))
    manifest["complete"] = len(manifest["pages"]) == len(slugs) and not manifest["errors"]
    manifest["totalPayloads"] = sum(page["payloads"] for page in manifest["pages"])
    save_json(args.output / "manifest.json", manifest)
    print(f"Recovered {len(manifest['pages'])}/{len(slugs)} pages, {manifest['totalPayloads']} payloads; complete={manifest['complete']}")
    return 0 if manifest["complete"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
