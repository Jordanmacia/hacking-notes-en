from __future__ import annotations

import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


CANONICAL = {
    "web/business-logic/high-level-logic-vulnerability.md": [
        "web/business-logic/high-level-logical-vulnerability.md",
    ],
    "web/business-logic/low-level-logic-flaw.md": [
        "web/business-logic/low-level-logic-failure.md",
    ],
    "web/essential-skills/analyzing-non-standard-data-structures.md": [
        "web/essential-skills/analysis-of-non-standard-data-structures.md",
    ],
    "web/sql-injection/blind-sql-injection-with-conditional-errors.md": [
        "web/sql-injection/blind-sql-injection-by-conditional-errors.md",
    ],
    "web/sql-injection/time-based-blind-sql-injection.md": [
        "web/sql-injection/blind-sql-injection-by-delays-time-based.md",
    ],
    "web/sql-injection/non-oracle-database-enumeration.md": [
        "web/sql-injection/database-enumeration-non-oracle.md",
    ],
    "web/sql-injection/database-enumeration-on-oracle.md": [
        "web/sql-injection/database-enumeration-oracle.md",
    ],
    "web/sql-injection/oracle-dbms-version-detection.md": [
        "web/sql-injection/identification-of-the-dbms-and-its-version-oracle.md",
    ],
    "web/sql-injection/error-based-sql-injection.md": [
        "web/sql-injection/sql-injection-based-on-visible-errors.md",
    ],
    "web/sql-injection/sql-injection-data-exfiltration-via-oob-channel.md": [
        "web/sql-injection/sql-injection-data-exfiltration-via-an-oob-string.md",
    ],
    "web/sql-injection/sql-injection-filter-bypass-via-xml-encoding.md": [
        "web/sql-injection/bypassing-filters-with-xml-encoding-in-sql-injections.md",
    ],
    "web/sql-injection/union-attack-determining-number-of-columns.md": [
        "web/sql-injection/determining-the-number-of-columns-union-attack.md",
    ],
    "web/sql-injection/union-attack-retrieving-data-from-other-tables.md": [
        "web/sql-injection/union-attack-extract-data-from-other-tables.md",
    ],
    "web/sql-injection/union-attack-to-extract-multiple-values-in-one-column.md": [
        "web/sql-injection/union-attack-extract-multiple-values-into-a-single-column.md",
    ],
    "web/sql-injection/union-attack-to-find-a-text-compatible-column.md": [
        "web/sql-injection/union-attack-find-text-compatible-column.md",
    ],
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def update_refs(replacements: dict[str, str]) -> None:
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


def main() -> None:
    replacements: dict[str, str] = {}
    removed: list[str] = []
    for keep, drops in CANONICAL.items():
        if not (ROOT / keep).exists():
            continue
        for drop in drops:
            drop_path = ROOT / drop
            if not drop_path.exists():
                continue
            replacements[drop] = keep
            subprocess.run(["git", "rm", "-f", drop], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
            removed.append(drop)
    update_refs(replacements)
    print(f"REMOVED {len(removed)}")
    for item in removed:
        print(item)


if __name__ == "__main__":
    main()
