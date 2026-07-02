from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"


def h1(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="ignore")
    match = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    title = match.group(1).strip() if match else path.stem.replace("-", " ").title()
    title = re.sub(r"<[^>]+>", "", title)
    return title.replace(" - PortSwigger", "").strip()


def table_for(directory: Path) -> str:
    pages = sorted([p for p in directory.glob("*.md") if p.name != "README.md"], key=lambda p: h1(p).lower())
    rows = []
    for page in pages:
        rows.append(f'<tr><td><a href="{page.name}">{h1(page)}</a></td></tr>')
    return '<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody>' + "".join(rows) + "</tbody></table>"


def main() -> None:
    changed = []
    for readme in sorted(WEB.glob("*/README.md")):
        text = readme.read_text(encoding="utf-8", errors="ignore")
        table = table_for(readme.parent)
        if re.search(r"(?m)^## Labs\s*$", text):
            new_text = re.sub(r"(?ms)^## Labs\s*.*$", "## Labs\n\n" + table + "\n", text)
        elif "<table" in text:
            new_text = re.sub(r"<table.*?</table>\s*$", table + "\n", text, flags=re.S)
        else:
            new_text = text.rstrip() + "\n\n## Labs\n\n" + table + "\n"
        if new_text != text:
            readme.write_text(new_text, encoding="utf-8", newline="\n")
            changed.append(readme.relative_to(ROOT).as_posix())
    print(f"UPDATED {len(changed)}")
    for item in changed:
        print(item)


if __name__ == "__main__":
    main()
