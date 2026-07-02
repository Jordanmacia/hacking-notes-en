from __future__ import annotations

import hashlib
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"


PREFERRED_DUPES = {
    "web/business-logic/flawed-business-rules.md": [
        "web/business-logic/poorly-applied-business-rules.md",
    ],
    "web/cache-poisoning/web-cache-poisoning-with-unkeyed-cookie.md": [
        "web/cache-poisoning/poisoning-with-non-indexed-cookie.md",
    ],
    "web/cache-poisoning/targeted-cache-poisoning-via-unknown-header.md": [
        "web/cache-poisoning/targeted-cache-poisoning-via-an-unknown-header.md",
    ],
    "web/deserialization/developing-custom-gadget-chain-for-java-deserialization.md": [
        "web/deserialization/developing-a-custom-gadget-chain-for-java-deserialization.md",
    ],
    "web/deserialization/php-deserialization-with-prebuilt-gadget-chain.md": [
        "web/deserialization/php-deserialization-with-a-prebuilt-gadget-chain.md",
    ],
    "web/host-header/basic-password-reset-poisoning.md": [
        "web/host-header/basic-poisoning-of-the-password-reset-mechanism.md",
    ],
    "web/prototype-pollution/dom-xss-via-alternative-prototype-pollution-vector.md": [
        "web/prototype-pollution/dom-xss-via-an-alternative-prototype-pollution-vector.md",
    ],
    "web/request-smuggling/basic-te-cl-request-smuggling.md": [
        "web/request-smuggling/te-cl-http-request-smuggling-vulnerability.md",
    ],
    "web/request-smuggling/cl-0-request-smuggling.md": [
        "web/request-smuggling/smuggling-via-cl.0.md",
    ],
    "web/request-smuggling/h2-cl-request-smuggling.md": [
        "web/request-smuggling/smuggling-h2.cl.md",
    ],
    "web/sql-injection/blind-sql-injection-with-time-delay-and-exfiltration.md": [
        "web/sql-injection/time-based-blind-sql-injection-data-exfiltration.md",
    ],
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def normalize_content(path: Path) -> str:
    text = read(path)
    text = re.sub(r"^---.*?---\s*", "", text, flags=re.S)
    return re.sub(r"\s+", " ", text).strip().lower()


def content_hash(path: Path) -> str:
    return hashlib.sha1(normalize_content(path).encode()).hexdigest()


def update_all_refs(replacements: dict[str, str]) -> None:
    items = sorted(replacements.items(), key=lambda item: len(item[0]), reverse=True)
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts or "node_modules" in path.parts:
            continue
        text = read(path)
        original = text
        for old, new in items:
            text = text.replace(old, new)
            text = text.replace(Path(old).name, Path(new).name)
        if text != original:
            write(path, text)


def git_rm(rel: str) -> None:
    subprocess.run(["git", "rm", "-f", rel], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)


def main() -> None:
    replacements: dict[str, str] = {}
    removed: list[str] = []

    # Remove numbered collision copies when their canonical base exists.
    for path in sorted(WEB.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if path.name in {"README-2.md", "README-3.md"}:
            canonical = path.with_name("README.md")
        else:
            canonical_name = re.sub(r"-(2|3)(\.md)$", r"\2", path.name)
            if canonical_name == path.name:
                continue
            canonical = path.with_name(canonical_name)
        if canonical.exists():
            canonical_rel = canonical.relative_to(ROOT).as_posix()
            replacements[rel] = canonical_rel
            git_rm(rel)
            removed.append(rel)

    # Remove known exact/semantic duplicate pages.
    for keep, drops in PREFERRED_DUPES.items():
        keep_path = ROOT / keep
        if not keep_path.exists():
            continue
        for drop in drops:
            drop_path = ROOT / drop
            if not drop_path.exists():
                continue
            replacements[drop] = keep
            git_rm(drop)
            removed.append(drop)

    update_all_refs(replacements)
    print(f"REMOVED {len(removed)}")
    for item in removed:
        print(item)


if __name__ == "__main__":
    main()
