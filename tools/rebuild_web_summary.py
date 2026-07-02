from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
SUMMARY = ROOT / "SUMMARY.md"


CATEGORY_ORDER = [
    "sql-injection",
    "xss",
    "csrf",
    "clickjacking",
    "dom",
    "cors",
    "xxe",
    "ssrf",
    "request-smuggling",
    "command-injection",
    "ssti",
    "path-traversal",
    "access-control",
    "authentication",
    "websockets",
    "cache-poisoning",
    "deserialization",
    "information-disclosure",
    "business-logic",
    "host-header",
    "oauth-authentication",
    "file-upload",
    "jwt",
    "essential-skills",
    "prototype-pollution",
    "graphql",
    "race-conditions",
    "nosql-injection",
    "api-testing",
    "llm-web-attacks",
    "web-cache-deception",
]

CATEGORY_LABELS = {
    "sql-injection": "SQL Injection",
    "xss": "Cross-Site Scripting (XSS)",
    "csrf": "Cross-Site Request Forgery (CSRF)",
    "clickjacking": "Clickjacking",
    "dom": "DOM Vulnerabilities",
    "cors": "CORS",
    "xxe": "XXE Injection",
    "ssrf": "SSRF",
    "request-smuggling": "HTTP Request Smuggling",
    "command-injection": "OS Command Injection",
    "ssti": "Server-Side Template Injection",
    "path-traversal": "Path Traversal",
    "access-control": "Access Control",
    "authentication": "Authentication",
    "websockets": "WebSockets",
    "cache-poisoning": "Web Cache Poisoning",
    "deserialization": "Insecure Deserialization",
    "information-disclosure": "Information Disclosure",
    "business-logic": "Business Logic",
    "host-header": "Host Header Attacks",
    "oauth-authentication": "OAuth Authentication",
    "file-upload": "File Upload",
    "jwt": "JWT Attacks",
    "essential-skills": "Essential Skills",
    "prototype-pollution": "Prototype Pollution",
    "graphql": "GraphQL",
    "race-conditions": "Race Conditions",
    "nosql-injection": "NoSQL Injection",
    "api-testing": "API Testing",
    "llm-web-attacks": "LLM Web Attacks",
    "web-cache-deception": "Web Cache Deception",
}


def h1(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="ignore")
    match = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    title = match.group(1).strip() if match else path.stem.replace("-", " ").title()
    title = re.sub(r"<[^>]+>", "", title)
    title = title.replace(" - PortSwigger", "").strip()
    return title


def link(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def main() -> None:
    lines: list[str] = ["* [Web Security - PortSwigger](web/README.md)"]

    seen_dirs = set()
    for dirname in CATEGORY_ORDER:
        directory = WEB / dirname
        if not directory.exists():
            continue
        seen_dirs.add(dirname)
        readme = directory / "README.md"
        if readme.exists():
            lines.append(f"  * [{CATEGORY_LABELS.get(dirname, h1(readme))}]({link(readme)})")
            pages = sorted(
                [p for p in directory.glob("*.md") if p.name != "README.md"],
                key=lambda p: h1(p).lower(),
            )
            for page in pages:
                lines.append(f"    * [{h1(page)}]({link(page)})")

    for directory in sorted([p for p in WEB.iterdir() if p.is_dir() and p.name not in seen_dirs]):
        readme = directory / "README.md"
        if readme.exists():
            lines.append(f"  * [{h1(readme)}]({link(readme)})")
            for page in sorted([p for p in directory.glob("*.md") if p.name != "README.md"], key=lambda p: h1(p).lower()):
                lines.append(f"    * [{h1(page)}]({link(page)})")

    root_pages = sorted([p for p in WEB.glob("*.md") if p.name != "README.md"], key=lambda p: h1(p).lower())
    if root_pages:
        lines.append("  * [BSCP and Practice Exams](web/bscp-certification-practical-guide.md)")
        for page in root_pages:
            lines.append(f"    * [{h1(page)}]({link(page)})")

    summary = SUMMARY.read_text(encoding="utf-8", errors="ignore")
    start = re.search(r"(?m)^\* \[Web Security - PortSwigger\]\(web/README\.md\)$", summary)
    end = re.search(r"(?m)^\* \[Linux Privilege Escalation\]\(privesc/README\.md\)$", summary)
    if not start or not end or start.start() >= end.start():
        raise SystemExit("Could not locate Web block in SUMMARY.md")
    new_summary = summary[: start.start()] + "\n".join(lines) + "\n" + summary[end.start() :]
    SUMMARY.write_text(new_summary, encoding="utf-8", newline="\n")
    print(f"WEB_SUMMARY_LINES {len(lines)}")


if __name__ == "__main__":
    main()
