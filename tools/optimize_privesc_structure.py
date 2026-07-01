from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIVESC = ROOT / "privesc"


CATEGORY_DATA = {
    "sudoers": {
        "intro": "Sudoers privilege escalation starts with the commands a user can run through `sudo`. Misconfigured binaries, unsafe script arguments, symlink handling, and vulnerable sudo versions can turn limited sudo rights into a root shell.",
        "workflow": [
            "Run `sudo -l` and document every allowed command, target user, and NOPASSWD rule.",
            "Check GTFOBins for shell escapes, file writes, and argument-controlled execution.",
            "Review scripts for writable paths, symlink handling, wildcard expansion, and missing file references.",
            "Check `sudo --version` when the path depends on a known sudo CVE.",
        ],
        "commands": ["sudo -l", "sudo --version"],
    },
    "suid": {
        "intro": "SUID binaries execute with the privileges of their owner, often root. A vulnerable, outdated, or overly flexible SUID binary can read protected files, spawn a privileged shell, or execute attacker-controlled code.",
        "workflow": [
            "Enumerate SUID binaries and compare unusual entries with GTFOBins.",
            "Prioritize custom binaries, old versions, writable dependencies, and binaries located outside standard system paths.",
            "Test read, write, command execution, and library loading primitives before running destructive payloads.",
        ],
        "commands": ["find / -perm -4000 -type f 2>/dev/null"],
    },
    "taches-cron": {
        "intro": "Cron jobs create privilege escalation paths when recurring root tasks execute writable scripts, unsafe relative paths, or vulnerable processors. The key is to prove that a low-privileged user controls something that a privileged scheduled task will run.",
        "workflow": [
            "Review system crontabs, cron directories, timers, and writable scripts.",
            "Use pspy64 to observe short-lived processes without root.",
            "Check whether the job uses unsafe PATH values, writable files, or attacker-controlled input directories.",
        ],
        "commands": ["cat /etc/crontab", "ls -la /etc/cron.*", "systemctl list-timers --all"],
    },
    "permissions": {
        "intro": "Permission-based privilege escalation abuses writable files, weak ownership, exposed secrets, or sensitive paths that should only be controlled by root. Small permission mistakes can become direct root access when they affect authentication files or privileged execution paths.",
        "workflow": [
            "Find writable files and directories outside expected user-controlled locations.",
            "Check ownership and group permissions on sensitive files such as `/etc/passwd`, backups, scripts, and service configs.",
            "Use automated enumeration to catch hidden permission mistakes, then validate manually.",
        ],
        "commands": ["find / -writable 2>/dev/null", "ls -la /etc/passwd /etc/shadow 2>/dev/null"],
    },
    "capacites": {
        "intro": "Linux capabilities split root privileges into granular rights that can be assigned to binaries. Dangerous capabilities such as `cap_setuid+ep`, `cap_dac_read_search+ep`, or file write capabilities can bypass normal user restrictions.",
        "workflow": [
            "Enumerate file capabilities and identify binaries with dangerous privilege bits.",
            "Check GTFOBins and language-specific payloads for shell, read, write, or setuid abuse.",
            "Prefer minimal validation commands before attempting a root shell.",
        ],
        "commands": ["getcap -r / 2>/dev/null"],
    },
    "path-hijacking-escalation-techniques": {
        "intro": "PATH hijacking abuses privileged programs or scripts that call commands without absolute paths. If the attacker controls a directory earlier in `PATH`, the privileged process can execute the attacker's binary.",
        "workflow": [
            "Identify privileged scripts or binaries that call tools by name instead of full path.",
            "Confirm the execution environment and writable directories in `PATH`.",
            "Place a controlled executable with the expected name and trigger the privileged workflow.",
        ],
        "commands": ["echo $PATH", "strings <binary> | head", "ltrace <binary> 2>/dev/null"],
    },
    "exploitation-du-noyau": {
        "intro": "Kernel privilege escalation targets local vulnerabilities in the Linux kernel or distribution-specific patches. These exploits can be unstable, so version validation and lab testing matter before execution.",
        "workflow": [
            "Identify the exact kernel, distribution, architecture, and patch level.",
            "Use exploit suggesters as a starting point, then verify CVE applicability manually.",
            "Compile and run proof of concept code only after confirming the target is vulnerable.",
        ],
        "commands": ["uname -a", "cat /etc/os-release", "lsb_release -a 2>/dev/null"],
    },
    "detournement-de-bibliotheques-python": {
        "intro": "Python library hijacking abuses Python import resolution when a privileged script imports modules from a writable location. By placing a malicious module earlier in the import path, the attacker can execute code as the privileged user.",
        "workflow": [
            "Identify privileged Python scripts and imported modules.",
            "Check `sys.path`, the working directory, and writable module directories.",
            "Create a controlled module with the expected name and trigger the privileged script.",
        ],
        "commands": ["python3 -c \"import sys; print('\\n'.join(sys.path))\"", "find / -name '*.py' -writable 2>/dev/null"],
    },
    "groupes-utilisateurs": {
        "intro": "Dangerous local group memberships can expose privileged resources without requiring a kernel exploit. Groups such as docker, lxd, adm, or proxy may grant host control, sensitive log access, or configuration paths useful for lateral movement and root escalation.",
        "workflow": [
            "Run `id` and `groups` to identify privileged local memberships.",
            "Map each group to the resource it exposes, such as Docker sockets, LXD containers, logs, or proxy configuration.",
            "Exploit only the confirmed group path and keep command output for reporting.",
        ],
        "commands": ["id", "groups"],
    },
    "evasion-docker": {
        "intro": "Docker escape paths abuse container misconfiguration, mounted host resources, default credentials, reused passwords, or excessive container privileges. The objective is to move from the container context to host-level access.",
        "workflow": [
            "Identify whether the shell is inside a container and inspect mounts, capabilities, and exposed sockets.",
            "Check for mounted host paths, SSH keys, reused credentials, and writable SUID binaries.",
            "Use the least intrusive escape path that proves host access.",
        ],
        "commands": ["id", "cat /proc/1/cgroup", "mount", "ls -la /var/run/docker.sock 2>/dev/null"],
    },
    "shared-library-hijacking-escalation-techniques": {
        "intro": "Shared library hijacking abuses the dynamic loader when a privileged binary loads a missing, writable, or attacker-controlled shared object. A malicious `.so` can execute code with the privileges of the loading process.",
        "workflow": [
            "Use `ldd`, `strace`, or error output to find missing or writable libraries.",
            "Confirm the library search path and whether the privileged binary loads the controlled object.",
            "Compile a minimal shared object payload and trigger the privileged binary.",
        ],
        "commands": ["ldd <binary>", "strace -f <binary> 2>&1 | grep -i open"],
    },
}


TITLE_DESCRIPTIONS = {
    "Sudo ACL Symlink Abuse": "Abuse sudo-controlled ACL changes against symlinks to affect protected files.",
    "Sudo ALL:ALL": "Escalate when sudo allows running commands as any user or group.",
    "Sudo awk": "Use awk GTFOBins primitives to spawn a root shell through sudo.",
    "Sudo Backup Binary Symlink": "Exploit backup tools that follow attacker-controlled symlinks as root.",
    "Sudo backy.sh Script": "Review unsafe backup script arguments and writable paths executed through sudo.",
    "Sudo bbot Binary": "Abuse sudo execution of bbot when its options allow command or file control.",
    "Sudo bee Binary": "Turn allowed bee execution into privileged command execution or file access.",
    "Sudo Double Symlink": "Use double symlink handling to redirect privileged file operations.",
    "Sudo GitPython": "Abuse GitPython behavior inside sudo-run scripts for root execution.",
    "Sudo Go": "Compile or run Go code through sudo to execute commands as root.",
    "Sudo iptables": "Use iptables side effects and writable restore files for privileged execution.",
    "Sudo journalctl": "Escape from journalctl pager execution when it is allowed through sudo.",
    "Sudo Knife": "Use Chef Knife execution features to obtain a root shell.",
    "Sudo Metasploit": "Abuse msfconsole command execution when Metasploit is allowed through sudo.",
    "Sudo mosh-server": "Leverage mosh-server execution through sudo for root shell access.",
    "Sudo Nmap": "Use Nmap script or interactive features to execute commands through sudo.",
    "Sudo Missing File": "Exploit sudo-run scripts that reference missing or attacker-controlled files.",
    "Sudo Perl": "Use Perl one-liners through sudo to spawn a privileged shell.",
    "Sudo su": "Escalate directly when sudo permits switching to root with su.",
    "Sudo Version CVEs": "Check sudo versions against known local privilege escalation vulnerabilities.",
    "SUID Base64": "Read protected files through a SUID base64 binary.",
    "SUID Backup Binary": "Exploit custom backup binaries with SUID permissions.",
    "SUID Missing File": "Abuse SUID programs that call missing files or relative paths.",
    "SUID Core Dump /opt/count": "Recover secrets from core dumps generated by SUID programs.",
    "SUID Enlightenment": "Exploit vulnerable Enlightenment SUID binaries for root access.",
    "SUID Nmap": "Use legacy Nmap interactive mode or GTFOBins payloads with SUID.",
    "SUID PHP": "Run PHP payloads through a SUID PHP binary.",
    "SUID pkexec / PwnKit": "Exploit pkexec PwnKit CVE-2021-4034 on vulnerable polkit versions.",
    "SUID screen": "Exploit vulnerable SUID screen versions for local root.",
    "pspy64 Cron Enumeration": "Monitor cron jobs and short-lived root processes without root access.",
    "ImageMagick Cron Abuse": "Hijack scheduled ImageMagick processing with controlled input files.",
    "Logstash Cron Abuse": "Abuse Logstash tasks and writable pipelines executed by cron.",
    "Modified Bash Script Cron Job": "Replace or modify writable bash scripts executed by root cron jobs.",
    "Modified Python Script Cron Job": "Modify writable Python scripts executed by root cron jobs.",
    "Smart Enumeration": "Run structured Linux enumeration to find permission weaknesses.",
    "/etc/passwd Write Abuse": "Add or modify users when `/etc/passwd` is writable.",
    "Perl Capabilities": "Use dangerous Perl capabilities to read files or execute as root.",
    "tac Capabilities": "Read protected files through a capability-enabled tac binary.",
    "tar Capabilities": "Abuse tar capabilities for protected file access or execution.",
    "Vim Capabilities": "Use capability-enabled Vim to read or modify protected files.",
    "Python Capabilities": "Use Python capabilities such as cap_setuid to obtain root execution.",
    "adm Group Log Access": "Read privileged logs to recover credentials and tokens.",
    "docker Group Abuse": "Use docker group access to mount the host filesystem and gain root.",
    "lxd Group Abuse": "Use lxd group access to mount host paths inside privileged containers.",
    "proxy Group Abuse": "Abuse proxy group access to inspect or alter proxy-controlled traffic.",
}


GENERIC_README_DESC = {
    "capabilities-python": "Python capability abuse examples for Linux privilege escalation.",
    "sudo-sudo-version-linux-privilege-escalation": "Known sudo version CVEs and local privilege escalation checks.",
}


def split_frontmatter(text: str) -> tuple[str, str, str]:
    if not text.startswith("---\n"):
        return "", "", text
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", "", text
    return text[: end + 5], text[4:end], text[end + 5 :]


def ensure_frontmatter_description(text: str, description: str) -> str:
    fm, inner, body = split_frontmatter(text)
    if not fm:
        return f"---\ndescription: >-\n  {description}\n---\n{body}"
    if re.search(r"(?m)^description\s*:", inner):
        return text
    lines = fm.splitlines()
    lines.insert(1, "description: >-")
    lines.insert(2, f"  {description}")
    return "\n".join(lines) + "\n" + body


def get_h1(body: str) -> str:
    match = re.search(r"(?m)^#\s+(.+?)\s*$", body)
    return match.group(1).strip() if match else "Linux Privilege Escalation"


def detect_category(path: Path) -> str:
    rel = path.relative_to(PRIVESC)
    parts = rel.parts
    if len(parts) == 1:
        return "root"
    if parts[0] == "capacites" and len(parts) > 2 and parts[1] == "capabilities-python":
        return "capacites"
    if parts[0] == "sudoers" and len(parts) > 2:
        return "sudoers"
    return parts[0]


def category_description(category: str, title: str) -> str:
    if category in CATEGORY_DATA:
        clean = re.sub(r"\s+", " ", title.replace(" - Linux Privilege Escalation", "")).strip()
        return f"{clean} notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation."
    if category == "root":
        return "Linux privilege escalation technique notes with practical enumeration, exploitation examples, and validation."
    return f"{title} notes for Linux privilege escalation."


def insert_after_h1(body: str, insertion: str) -> str:
    match = re.search(r"(?m)^#\s+.+?\s*$", body)
    if not match:
        return insertion.rstrip() + "\n\n" + body
    pos = match.end()
    return body[:pos] + "\n\n" + insertion.rstrip() + body[pos:]


def has_any_heading(body: str, names: list[str]) -> bool:
    pattern = r"(?mi)^##\s+(" + "|".join(re.escape(n) for n in names) + r")\s*$"
    return re.search(pattern, body) is not None


def build_page_insertion(category: str, title: str) -> str:
    data = CATEGORY_DATA.get(category)
    if not data:
        data = {
            "intro": "This page documents a Linux privilege escalation technique with practical validation steps and exploitation examples.",
            "commands": ["id", "uname -a"],
        }
    technique = title.replace(" - Linux Privilege Escalation", "").strip()
    commands = "\n".join(data["commands"])
    return (
        "## What It Is\n\n"
        f"{data['intro']} This specific page focuses on **{technique}** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.\n\n"
        "## Enumeration\n\n"
        "Start by confirming the local context and the exact misconfiguration before running the exploit path.\n\n"
        "```bash\n"
        f"{commands}\n"
        "```\n\n"
        "## Examples"
    )


def optimize_page(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    original = text
    fm, inner, body = split_frontmatter(text)
    title = get_h1(body)
    category = detect_category(path)
    desc = category_description(category, title)
    text = ensure_frontmatter_description(text, desc)
    fm, inner, body = split_frontmatter(text)
    if "## What It Is" not in body and "## Examples" not in body:
        body = insert_after_h1(body, build_page_insertion(category, title))
        text = fm + body
    if "ZXQMASK1ZQ" in text:
        text = text.replace("ZXQMASK1ZQ ", "")
    if text != original:
        path.write_text(text, encoding="utf-8", newline="\n")
        return True
    return False


def fill_card_descriptions(text: str) -> str:
    def repl(match: re.Match[str]) -> str:
        title = re.sub(r"<.*?>", "", match.group("title")).strip()
        desc = TITLE_DESCRIPTIONS.get(title)
        if not desc:
            desc = f"Practical {title.lower()} checks and exploitation examples for Linux privilege escalation."
        return f'{match.group("prefix")}<td>{desc}</td><td><a href="{match.group("href")}"'

    pattern = re.compile(
        r'(?P<prefix><td><h4>(?P<title>.*?)</h4></td>)<td>\s*</td><td><a href="(?P<href>[^"]+)"',
        re.DOTALL,
    )
    return pattern.sub(repl, text)


def build_readme_insertion(category: str, path: Path) -> str:
    data = CATEGORY_DATA.get(category)
    if not data:
        desc = GENERIC_README_DESC.get(path.parent.name, "Linux privilege escalation examples for this technique family.")
        return f"{desc}\n\n## Methodology\n\n* Identify the vulnerable condition.\n* Validate the execution context.\n* Run the example payload only after confirming impact."
    commands = "\n".join(data["commands"])
    checks = "\n".join(f"* {item}" for item in data["workflow"])
    return (
        f"{data['intro']}\n\n"
        "## Methodology\n\n"
        f"{checks}\n\n"
        "## Quick Checks\n\n"
        "```bash\n"
        f"{commands}\n"
        "```"
    )


def optimize_readme(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    original = text
    category = detect_category(path)
    text = fill_card_descriptions(text)
    fm, inner, body = split_frontmatter(text)
    if path == PRIVESC / "README.md":
        if text != original:
            path.write_text(text, encoding="utf-8", newline="\n")
            return True
        return False
    title = get_h1(body)
    desc = category_description(category, title)
    text = ensure_frontmatter_description(text, desc)
    fm, inner, body = split_frontmatter(text)
    if "## Methodology" not in body:
        body = insert_after_h1(body, build_readme_insertion(category, path))
        text = fm + body
    if text != original:
        path.write_text(text, encoding="utf-8", newline="\n")
        return True
    return False


def main() -> None:
    changed = []
    for path in sorted(PRIVESC.rglob("*.md")):
        if path.name == "README.md":
            did = optimize_readme(path)
        else:
            did = optimize_page(path)
        if did:
            changed.append(path.relative_to(ROOT).as_posix())
    print(f"UPDATED {len(changed)}")
    for item in changed:
        print(item)


if __name__ == "__main__":
    main()
