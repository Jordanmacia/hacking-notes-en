from pathlib import Path
import re
import urllib.parse


ROOT = Path(".")
SKIP_PARTS = {".git", "node_modules"}


def iter_md_files():
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_PARTS for part in path.parts):
            continue
        yield path


def actual_case_path(path: Path) -> Path | None:
    if not path.exists():
        return None
    parts = []
    current = path.anchor and Path(path.anchor) or Path(".")
    if not path.is_absolute():
        current = Path(".")
        raw_parts = path.parts
    else:
        raw_parts = Path(path).parts[1:]
    for part in raw_parts:
        if part in ("", "."):
            continue
        if part == "..":
            current = current / part
            parts.append(part)
            continue
        try:
            children = {child.name.lower(): child.name for child in current.iterdir()}
        except OSError:
            return None
        actual = children.get(part.lower())
        if actual is None:
            return None
        current = current / actual
        parts.append(actual)
    return Path(*parts)


def normalize_href(owner: Path, href: str) -> str:
    original = href
    wrapped = href.startswith("<") and href.endswith(">")
    href = href[1:-1] if wrapped else href
    if (
        not href
        or href.startswith("#")
        or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href)
        or href.startswith("mailto:")
        or href.startswith("{")
    ):
        return original
    split = re.match(r"([^?#]*)(.*)$", href)
    target, suffix = split.group(1), split.group(2)
    if not target:
        return original
    decoded = urllib.parse.unquote(target)
    if decoded.startswith("/"):
        absolute_candidate = ROOT / decoded.lstrip("/")
        base_for_rel = ROOT
    else:
        absolute_candidate = owner.parent / decoded
        base_for_rel = owner.parent
    actual = actual_case_path(absolute_candidate)
    if actual is None:
        return original
    try:
        rel = actual.relative_to(base_for_rel)
    except ValueError:
        rel = actual
    fixed = rel.as_posix()
    if decoded.startswith("/"):
        fixed = "/" + actual.relative_to(ROOT).as_posix()
    if " " in fixed and not wrapped:
        fixed = fixed.replace(" ", "%20")
    if wrapped:
        fixed = f"<{fixed}>"
    return fixed + suffix


def fix_text(path: Path, text: str) -> str:
    def md_repl(match):
        return f"{match.group(1)}{normalize_href(path, match.group(2))}{match.group(3)}"

    def html_repl(match):
        return f"{match.group(1)}{normalize_href(path, match.group(2))}{match.group(3)}"

    text = re.sub(r"(\[[^\]]*\]\()([^)]+)(\))", md_repl, text)
    text = re.sub(r"(<a\s+[^>]*href=[\"'])([^\"']+)([\"'])", html_repl, text, flags=re.I)
    text = text.replace("data-exfiltration-via-OOB-string-in-SQL-injection.md", "data-exfiltration-via-oob-channel-in-sql-injection.md")
    text = text.replace("client-side-pollution-prototype-via-defective-sanitation.md", "customer-side-pollution-prototype-via-defective-sanitation.md")
    return text


def main():
    for path in iter_md_files():
        original = path.read_text(encoding="utf-8", errors="ignore")
        fixed = fix_text(path, original)
        if fixed != original:
            path.write_text(fixed, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
