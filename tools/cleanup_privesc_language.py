from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIVESC = ROOT / "privesc"


REPLACEMENTS = {
    "# sudoers": "# Sudoers",
    "## Outil Pspy64 :": "## pspy64 Tool",
    "## Exemple de Kernel (dirty cow):": "## Dirty COW Kernel Example",
    "## Exploitation de journalctl :": "## journalctl Exploitation",
    "This is a serious error if we **amend the $PATH**": "This is a serious issue if we **modify the $PATH**",
    "Practical docker toolbox default credentials checks and exploitation examples for Linux privilege escalation.": "Check Docker Toolbox default credentials that can expose container or host access.",
    "Practical docker suid permission manipulation checks and exploitation examples for Linux privilege escalation.": "Abuse writable SUID permissions inside Docker contexts to pivot toward host access.",
    "Practical docker password reuse checks and exploitation examples for Linux privilege escalation.": "Test reused credentials between containers, users, and host services.",
    "Practical docker escape with ssh keys checks and exploitation examples for Linux privilege escalation.": "Recover SSH keys from container-accessible paths and pivot to the host.",
    "Practical linux exploit suggester checks and exploitation examples for Linux privilege escalation.": "Use Linux Exploit Suggester to identify kernel CVE candidates and verify them manually.",
    "Practical dirty cow kernel exploit checks and exploitation examples for Linux privilege escalation.": "Validate and exploit Dirty COW kernel privilege escalation conditions.",
    "Practical ubuntu 23.04 kernel exploit checks and exploitation examples for Linux privilege escalation.": "Check Ubuntu 23.04 kernel-specific local privilege escalation paths.",
    "Practical overlayfs kernel exploit checks and exploitation examples for Linux privilege escalation.": "Validate OverlayFS kernel vulnerabilities before running a proof of concept.",
    "Practical libwelcome.so shared library hijacking checks and exploitation examples for Linux privilege escalation.": "Hijack the missing libwelcome.so shared object loaded by a privileged binary.",
}


def cleanup_spacing(text: str) -> str:
    text = text.replace("# Sudoers\n\n\n", "# Sudoers\n\n")
    text = text.replace("# SUID Binaries\n\n\n", "# SUID Binaries\n\n")
    text = text.replace("# Cron Jobs\n\n\n", "# Cron Jobs\n\n")
    text = text.replace("# Linux Capabilities\n\n\n", "# Linux Capabilities\n\n")
    text = text.replace("# Linux Permissions\n\n\n", "# Linux Permissions\n\n")
    text = text.replace("# Kernel Exploitation\n\n\n", "# Kernel Exploitation\n\n")
    text = text.replace("# Docker Escape\n\n\n", "# Docker Escape\n\n")
    text = text.replace("# User Groups\n\n\n", "# User Groups\n\n")
    text = text.replace("# PATH Hijacking\n\n\n", "# PATH Hijacking\n\n")
    text = text.replace("# Python Library Hijacking\n\n\n", "# Python Library Hijacking\n\n")
    text = text.replace("# Shared Library Hijacking\n\n\n", "# Shared Library Hijacking\n\n")
    text = text.replace("\n\n\n## What It Is", "\n\n## What It Is")
    text = text.replace("\n```\n<table", "\n```\n\n<table")
    text = text.replace("\n```\n{% hint", "\n```\n\n{% hint")
    text = text.replace("\n## Examples\n{% hint", "\n## Examples\n\n{% hint")
    text = text.replace("\n## Examples\nRun ", "\n## Examples\n\nRun ")
    text = text.replace("\n## Examples\nWe ", "\n## Examples\n\nWe ")
    text = text.replace("\n## Examples\nCreate ", "\n## Examples\n\nCreate ")
    text = text.replace("\n## Examples\n## ", "\n## Examples\n\n## ")
    return text


def main() -> None:
    changed = []
    for path in PRIVESC.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        original = text
        for old, new in REPLACEMENTS.items():
            text = text.replace(old, new)
        text = cleanup_spacing(text)
        if text != original:
            path.write_text(text, encoding="utf-8", newline="\n")
            changed.append(path.relative_to(ROOT).as_posix())
    print(f"CLEANED {len(changed)}")
    for item in changed:
        print(item)


if __name__ == "__main__":
    main()
