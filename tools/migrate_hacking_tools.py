from pathlib import Path
import json
import re
import time

from deep_translator import GoogleTranslator


ROOT = Path(".")
SECTION = ROOT / "hacking-tools"
CACHE_PATH = ROOT / ".translation-cache-tools.json"
TRANSLATOR = GoogleTranslator(source="auto", target="en")


FR_HINT = re.compile(
    r"[éèêàùçÉÈÊÀÙÇ]|"
    r"\b(est|sont|avec|dans|pour|sans|sur|depuis|vers|cela|permet|permettent|"
    r"outil|outils|requête|réponse|utilisateur|mot de passe|identifiants|"
    r"énumération|vulnérabilité|exploitation|élévation|privilèges|fichier|"
    r"commande|recherche|analyse|serveur|données|accès|cible|hôte|réseau)\b",
    re.I,
)

SKIP_LINE = re.compile(
    r"^\s*$|^\s*```|^\s*{%|^\s*<figure|^\s*</?div|^\s*<table|^\s*</?tr|"
    r"^\s*</?td|^\s*</?thead|^\s*</?tbody|^\s*<img|^\s*!\[|^\s*\|"
)

COMMANDISH = re.compile(
    r"^\s*(sqlmap|msfconsole|msfvenom|searchsploit|git-dumper|nessus|nmap|curl|"
    r"wget|python\d?|sudo|ssh|nc|netcat|cat|ls|cd|chmod|chown|cp|mv|rm|echo|"
    r"bash|powershell|cmd\.exe|reg|sc\.exe|whoami|ipconfig|ifconfig|use|set|"
    r"run|exploit|sessions|workspace|services|hosts|creds|db_|show|search)\b"
)

PROTECT_PATTERNS = [
    re.compile(r"`[^`]*`"),
    re.compile(r"https?://[^\s)\]\"'>]+"),
    re.compile(r"\[[^\]]+\]\([^)]+\)"),
    re.compile(r"<a\b[^>]*>.*?</a>", re.I),
]

SEO = {
    "hacking-tools/README.md": {
        "title": "Tools",
        "icon": "toolbox",
        "description": "Offensive security tooling methodology for penetration testing, including Burp Suite, Metasploit, SQLMap, Nessus, Searchsploit, Git-Dumper, DNS enumeration, Windows enumeration, Linux privilege escalation tooling, exploit research, payload generation, and external operator references.",
        "tags": ["pentesting-tools", "offensive-security", "security-scanners", "exploitation-frameworks", "burp-suite", "metasploit", "sqlmap", "nessus", "searchsploit", "exploit-db", "git-dumper", "dns-enumeration", "web-vulnerability-scanning", "windows-enumeration", "linux-privilege-escalation", "bloodhound", "sharphound", "winpeas", "linpeas", "gtfobins", "reverse-shells", "payload-generation", "vulnerability-assessment", "post-exploitation"],
    },
    "hacking-tools/metasploit/README.md": {
        "title": "Metasploit",
        "icon": "rocket",
        "description": "Metasploit Framework methodology notes covering msfconsole, module search, auxiliary modules, exploit modules, payloads, encoders, msfvenom, Meterpreter, database workspaces, sessions, service enumeration, SMB exploitation, post-exploitation, and reporting-focused validation.",
        "tags": ["metasploit", "msfconsole", "exploitation-framework", "payloads", "meterpreter", "msfvenom", "exploit-modules", "auxiliary-modules", "post-exploitation", "service-enumeration", "smb-exploitation", "reverse-shell", "encoders", "database-workspaces", "sessions", "vulnerability-validation"],
    },
    "hacking-tools/metasploit/metasploit-enumeration-services.md": {
        "title": "Service Enumeration with Metasploit",
        "icon": "rocket",
        "description": "Metasploit auxiliary module workflow for enumerating FTP, SMB, HTTP, MySQL, SSH, SMTP, and other exposed services.",
        "tags": ["metasploit", "service-enumeration", "auxiliary-modules"],
    },
    "hacking-tools/sqlmap/README.md": {
        "title": "SQLMap",
        "icon": "database",
        "description": "SQLMap penetration testing notes for SQL injection detection, DBMS fingerprinting, database enumeration, table and column discovery, data dumping, cookie-based testing, risk and level tuning, OS shell workflows, SQLite testing, and manual SQL injection validation.",
        "tags": ["sqlmap", "sql-injection", "database-enumeration", "dbms-fingerprinting", "union-sql-injection", "sqlite-injection", "mysql-injection", "data-dumping", "os-shell", "cookie-testing", "burp-suite-request", "manual-sql-injection", "web-application-pentesting", "database-extraction"],
    },
    "hacking-tools/sqlmap/injection-sql-sqlmap-et-manuel.md": {
        "title": "SQL Injection with SQLMap and Manual Testing",
        "icon": "database",
        "description": "SQL injection exploitation workflow combining SQLMap automation with manual validation and database extraction.",
        "tags": ["sqlmap", "sql-injection", "manual-testing"],
    },
    "hacking-tools/sqlmap/injection-sql-sqlite-sqlmap.md": {
        "title": "SQLite SQL Injection with SQLMap",
        "icon": "database",
        "description": "SQLite SQL injection testing with SQLMap, including request capture, DBMS targeting, and data extraction.",
        "tags": ["sqlmap", "sqlite", "sql-injection"],
    },
    "hacking-tools/burpsuite.md": {
        "title": "Burp Suite",
        "icon": "bug",
        "description": "Burp Suite web penetration testing notes for Proxy interception, Repeater validation, Intruder automation, Comparer analysis, HTTP request manipulation, payload testing, authentication testing, vulnerability confirmation, and evidence collection.",
        "tags": ["burp-suite", "web-pentesting", "proxy", "intruder", "repeater", "comparer", "http-proxy", "request-manipulation", "payload-testing", "authentication-testing", "web-vulnerability-validation", "manual-testing", "web-application-security", "evidence-collection"],
    },
    "hacking-tools/searchsploit.md": {
        "title": "Searchsploit",
        "icon": "magnifying-glass",
        "description": "Searchsploit usage notes for querying Exploit-DB locally, finding public exploits, and reviewing proof-of-concept code.",
        "tags": ["searchsploit", "exploit-db", "public-exploits"],
    },
    "hacking-tools/git-dumper.md": {
        "title": "Git-Dumper",
        "icon": "code-branch",
        "description": "Git-Dumper notes for recovering exposed .git directories and reviewing leaked repository history during web assessments.",
        "tags": ["git-dumper", "exposed-git", "information-disclosure"],
    },
    "hacking-tools/nessus-scan-network-and-system.md": {
        "title": "Nessus Network and System Scanning",
        "icon": "shield-halved",
        "description": "Nessus vulnerability scanning notes for network, host, service, application, and operating system assessment.",
        "tags": ["nessus", "vulnerability-scanning", "network-scanning"],
    },
    "hacking-tools/wmap-scan-web-vulnerabilities.md": {
        "title": "WMAP Web Vulnerability Scanning",
        "icon": "globe",
        "description": "WMAP notes for running web vulnerability scans through Metasploit and reviewing discovered application issues.",
        "tags": ["wmap", "metasploit", "web-vulnerability-scanning"],
    },
    "hacking-tools/dns-enumeration/README.md": {
        "title": "DNS Enumeration",
        "icon": "network-wired",
        "description": "DNS enumeration tooling notes for passive DNS discovery, subdomain enumeration, DNS records, zone transfer checks, dnsrecon, dnsenum, DNSDumpster, brute forcing, host discovery, and reconnaissance workflows.",
        "tags": ["dns-enumeration", "subdomains", "reconnaissance", "passive-dns", "zone-transfer", "dns-records", "dnsdumpster", "dnsrecon", "dnsenum", "subdomain-bruteforce", "host-discovery", "attack-surface-mapping"],
    },
    "hacking-tools/tools-windows/README.md": {
        "title": "Windows Tools",
        "icon": "windows",
        "description": "Windows offensive security tooling notes for local enumeration, privilege checks, Active Directory attack path mapping, BloodHound, SharpHound, WinPEAS, PrivescCheck, LOLBAS, PowerUp, Invoke-Obfuscation, Shellter, and post-exploitation validation.",
        "tags": ["windows-tools", "windows-enumeration", "active-directory", "privilege-escalation", "bloodhound", "sharphound", "winpeas", "privesccheck", "lolbas", "powerup", "invoke-obfuscation", "windows-privileges", "whoami", "local-admin-discovery", "attack-path-analysis", "post-exploitation"],
    },
    "hacking-tools/tools-windows/windows-enumeration.md": {
        "title": "Windows Enumeration",
        "icon": "windows",
        "description": "Windows local enumeration commands for users, privileges, groups, services, processes, network state, and system context.",
        "tags": ["windows-enumeration", "whoami", "privilege-checks"],
    },
    "hacking-tools/tools-windows/bloodhound-tool/README.md": {
        "title": "BloodHound",
        "icon": "diagram-project",
        "description": "BloodHound notes for mapping Active Directory relationships and identifying attack paths with graph analysis.",
        "tags": ["bloodhound", "active-directory", "attack-paths"],
    },
    "hacking-tools/tools-windows/bloodhound-tool/sharphound.ps1.md": {
        "title": "SharpHound.ps1",
        "icon": "diagram-project",
        "description": "SharpHound PowerShell collection workflow for gathering Active Directory data and importing it into BloodHound.",
        "tags": ["sharphound", "bloodhound", "active-directory-enumeration"],
    },
    "hacking-tools/tools-windows/bloodhound-tool/bloodhund-python.md": {
        "title": "BloodHound.py",
        "icon": "diagram-project",
        "description": "BloodHound.py collection workflow for gathering Active Directory data from Linux and importing it into BloodHound.",
        "tags": ["bloodhound-python", "bloodhound", "linux-ad-enumeration"],
    },
    "hacking-tools/tools-linux-privilege-escalation/README.md": {
        "title": "Linux Privilege Escalation Tools",
        "icon": "linux",
        "description": "Linux privilege escalation tooling notes for LinPEAS, GTFOBins, Linux Exploit Suggester, LinEnum, Smart Enumeration, kernel CVE checks, local misconfiguration discovery, SUID and sudo validation, capabilities review, cron monitoring, and post-exploitation evidence collection.",
        "tags": ["linux-tools", "linux-privilege-escalation", "linpeas", "gtfobins", "linux-exploit-suggester", "linenum", "smart-enumeration", "kernel-exploits", "sudo-enumeration", "suid-binaries", "linux-capabilities", "cron-jobs", "writable-files", "local-enumeration", "post-exploitation"],
    },
    "hacking-tools/tools-linux-privilege-escalation/linux-exploit-suggester.md": {
        "title": "Linux Exploit Suggester",
        "icon": "linux",
        "description": "Linux Exploit Suggester notes for identifying possible local kernel exploits based on kernel and distribution versions.",
        "tags": ["linux-exploit-suggester", "kernel-exploits", "linux-privilege-escalation"],
    },
}

TITLE_REPLACEMENTS = {
    "# Outils": "# Tools",
    "### Outils principaux": "### Core Tools",
    "### Ressources externes": "### External Resources",
    "# Énumération DNS": "# DNS Enumeration",
    "# Outils Windows": "# Windows Tools",
    "# BloodHound - Outil": "# BloodHound",
    "# Outils Linux pour l'élévation de privilèges": "# Linux Privilege Escalation Tools",
    "# Énumération Windows": "# Windows Enumeration",
    "# Énumération des services avec Metasploit": "# Service Enumeration with Metasploit",
    "#### Méthodologies d'évaluation : Énumération": "#### Assessment Methodology: Enumeration",
    "### Toutes les notes": "### All Notes",
}

GLOSSARY = {
    "Burpsuite": "Burp Suite",
    "burpsuite": "Burp Suite",
    "SQLmap": "SQLMap",
    "Sqlmap": "SQLMap",
    "Sql": "SQL",
    "sql": "SQL",
    "Dbms": "DBMS",
    "dbms": "DBMS",
    "Http": "HTTP",
    "http": "HTTP",
    "Https": "HTTPS",
    "https": "HTTPS",
    "Smb": "SMB",
    "smb": "SMB",
    "Ftp": "FTP",
    "ftp": "FTP",
    "Ssh": "SSH",
    "ssh": "SSH",
    "Smtp": "SMTP",
    "smtp": "SMTP",
    "Mysql": "MySQL",
    "Postgresql": "PostgreSQL",
    "Nmap": "Nmap",
    "Msfconsole": "msfconsole",
    "Msfvenom": "msfvenom",
    "Meterpreter": "Meterpreter",
    "Payload": "payload",
    "Payloads": "payloads",
    "Reverse Shell": "reverse shell",
    "Web Shell": "web shell",
    "Privilege Elevation": "Privilege Escalation",
    "privilege elevation": "privilege escalation",
    "Identifiers": "Credentials",
    "identifiers": "credentials",
    "brute strength": "brute force",
    "gross force": "brute force",
}


def load_cache() -> dict[str, str]:
    if CACHE_PATH.exists():
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    return {}


def save_cache(cache: dict[str, str]) -> None:
    CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")


def rel(path: Path) -> str:
    return path.as_posix()


def split_frontmatter(text: str) -> tuple[str, str]:
    text = text.lstrip("\ufeff")
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", text
    return text[: end + 5], text[end + 5 :].lstrip("\n")


def frontmatter(meta: dict[str, object]) -> str:
    tags = "\n".join(f"  - {tag}" for tag in meta["tags"])
    return f"""---
description: >-
  {meta["description"]}
icon: {meta["icon"]}
tags:
{tags}
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: false
  actions:
    visible: true
---
"""


def protect(text: str) -> tuple[str, list[str]]:
    values: list[str] = []

    def repl(match: re.Match[str]) -> str:
        values.append(match.group(0))
        return f"__KEEP_{len(values) - 1}__"

    for pattern in PROTECT_PATTERNS:
        text = pattern.sub(repl, text)
    return text, values


def unprotect(text: str, values: list[str]) -> str:
    for i, value in enumerate(values):
        text = text.replace(f"__KEEP_{i}__", value)
    return text


def postprocess(text: str) -> str:
    for old, new in GLOSSARY.items():
        text = re.sub(r"\b" + re.escape(old) + r"\b", new, text)
    text = text.replace(" ,", ",").replace(" .", ".").replace(" :", ":")
    text = text.replace("Searchsploit", "Searchsploit")
    text = text.replace("Git Dumper", "Git-Dumper")
    text = text.replace("Bloodhund-python", "BloodHound.py")
    text = text.replace("BloodHund-python", "BloodHound.py")
    text = text.replace("Bloodhound", "BloodHound")
    text = text.replace("Sharphound", "SharpHound")
    text = text.replace("Winpeas", "WinPEAS")
    text = text.replace("Linpeas", "LinPEAS")
    text = text.replace("Gtfobins", "GTFOBins")
    return text


def should_translate(line: str) -> bool:
    stripped = line.strip()
    if SKIP_LINE.search(line) or COMMANDISH.search(line) or len(stripped) < 3:
        return False
    return bool(FR_HINT.search(line))


def preserve_prefix(line: str) -> tuple[str, str]:
    match = re.match(r"^(\s*(?:[-*]|\d+\.)\s+)?(#+\s+)?(>+\s*)?", line)
    if not match:
        return "", line
    prefix = "".join(part or "" for part in match.groups())
    return prefix, line[len(prefix) :]


def translate_line(line: str, cache: dict[str, str]) -> str:
    newline = "\n" if line.endswith("\n") else ""
    body = line[:-1] if newline else line
    for old, new in TITLE_REPLACEMENTS.items():
        if body.strip() == old:
            return body.replace(old, new) + newline
    if not should_translate(body):
        return line
    prefix, content = preserve_prefix(body)
    protected, values = protect(content)
    key = protected.strip()
    if key in cache:
        translated = cache[key]
    else:
        last_error = None
        for attempt in range(4):
            try:
                translated = TRANSLATOR.translate(key)
                break
            except Exception as exc:
                last_error = exc
                time.sleep(2 + attempt * 3)
        else:
            print(f"SKIP_TRANSLATION {key[:90]!r} :: {last_error}")
            return line
        cache[key] = translated
        time.sleep(0.12)
    translated = unprotect(translated, values)
    translated = postprocess(translated)
    return prefix + translated + newline


def translate_markdown(text: str, cache: dict[str, str]) -> str:
    _, body = split_frontmatter(text)
    body = body.lstrip("\ufeff")
    while body.startswith("---\n"):
        _, body = split_frontmatter(body)
        body = body.lstrip("\ufeff")
    parts = re.split(r"(```.*?```|<pre.*?</pre>)", body, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = "".join(translate_line(line, cache) for line in parts[i].splitlines(True))
    return "".join(parts).strip() + "\n"


def translate_html_cards(text: str) -> str:
    replacements = {
        "Framework d'exploitation, modules, payloads et post-exploitation.": "Exploitation framework, modules, payloads, and post-exploitation.",
        "Automatisation de la détection et de l'exploitation des injections SQL.": "Automated SQL injection detection and exploitation.",
        "Proxy web, Repeater, Intruder et workflow de test applicatif.": "Web proxy, Repeater, Intruder, and application testing workflow.",
        "Recherche locale d'exploits et de références Exploit-DB.": "Local exploit and Exploit-DB reference searching.",
        "Récupération de dépôts Git exposés sur des cibles web.": "Recovery of exposed Git repositories on web targets.",
        "Scan de vulnérabilités réseau et système.": "Network and system vulnerability scanning.",
        "Scan de vulnérabilités web depuis Metasploit.": "Web vulnerability scanning from Metasploit.",
        "Énumération DNS": "DNS Enumeration",
        "Outils et méthodes pour découvrir zones, hôtes et sous-domaines.": "Tools and methods to discover zones, hosts, and subdomains.",
        "Recherche et cassage rapide de hachages connus.": "Fast lookup and cracking of known hashes.",
        "Génération de reverse shells pour les environnements courants.": "Reverse shell generation for common environments.",
        "Exploits publics, preuves de concept et références CVE.": "Public exploits, proof-of-concept code, and CVE references.",
        "Modules, avis de sécurité et références d'exposition.": "Modules, security advisories, and exposure references.",
        "Playbooks et chemins d'attaque pour de nombreux environnements.": "Playbooks and attack paths for many environments.",
        "Détection rapide des pare-feu applicatifs web.": "Fast web application firewall detection.",
        "Payloads, contournements et références par vulnérabilité.": "Payloads, bypasses, and vulnerability references.",
        "Recherche d'informations publiques et corrélation d'identités.": "Public information search and identity correlation.",
        "Mots de passe par défaut": "Default Passwords",
        "Recherche d'credentials par défaut pour produits et services.": "Default credential lookup for products and services.",
        "Collecte d'e-mails, hôtes et informations OSINT publiques.": "Collection of emails, hosts, and public OSINT data.",
        "Recherche passive d'enregistrements DNS et de sous-domaines.": "Passive DNS record and subdomain discovery.",
        "Énumération DNS, transferts de zone et brute force de sous-domaines.": "DNS enumeration, zone transfers, and subdomain brute forcing.",
        "Brute force DNS et collecte d'informations sur les domaines.": "DNS brute forcing and domain information gathering.",
        "Énumération Windows": "Windows Enumeration",
        "Commandes et vérifications locales pour identifier les privilèges, groupes et services.": "Local commands and checks to identify privileges, groups, and services.",
        "Cartographie Active Directory et recherche de chemins d'attaque.": "Active Directory mapping and attack path discovery.",
        "Énumération automatisée pour l'élévation de privilèges Windows.": "Automated enumeration for Windows privilege escalation.",
        "Audit PowerShell des mauvaises configurations Windows.": "PowerShell auditing of Windows misconfigurations.",
        "Référence des binaires Windows utilisables pour contourner ou exécuter des actions.": "Reference for Windows binaries usable for bypasses or execution.",
        "Recherche de vulnérabilités locales Windows connues.": "Known local Windows vulnerability discovery.",
        "Recherche d'exploits locaux selon le noyau et la distribution.": "Local exploit discovery based on kernel and distribution.",
        "Référence pour abuser de binaires Unix dans des contextes privilégiés.": "Reference for abusing Unix binaries in privileged contexts.",
        "Énumération automatisée des mauvaises configurations Linux.": "Automated enumeration of Linux misconfigurations.",
        "Script d'énumération locale pour repérer les chemins d'escalade.": "Local enumeration script for finding escalation paths.",
        "Énumération Linux structurée avec priorisation des résultats.": "Structured Linux enumeration with result prioritization.",
        "Fonctionnalités d'analyse, de fuzzing, de détection et d'administration. Offrez une assistance et des fonctionnalités supplémentaires.": "Scanning, fuzzing, detection, and administration features. Provides support and extra functionality.",
        "Assurez-vous que les charges utiles sont intactes jusqu'à leur destination.": "Ensure payloads remain intact until they reach their destination.",
        "Définis comme des modules qui exploitent une vulnérabilité qui permettra la livraison de la charge utile.": "Modules that exploit a vulnerability to deliver the payload.",
        "(Aucun code d'opération) Gardez les tailles de charge utile cohérentes entre les tentatives d'exploitation.": "(No operation code) Keep payload sizes consistent between exploitation attempts.",
        "Le code s'exécute à distance et rappelle la machine de l'attaquant pour établir une connexion (ou un shell).": "Code runs remotely and calls back to the attacker's machine to establish a connection or shell.",
        "Des scripts supplémentaires peuvent être intégrés dans une évaluation `msfconsole`et coexister.": "Additional scripts can be integrated into an `msfconsole` assessment and coexist.",
        "Large gamme de modules pour collecter des informations, approfondir, etc.": "Wide range of modules for gathering information, pivoting deeper, and related post-exploitation tasks.",
        "**Paramètre**": "**Parameter**",
        "L'adresse IP de l'hôte distant, la machine cible.": "The remote host IP address, the target machine.",
        "Le Port de l'hôte distant.": "The remote host port.",
        "L'adresse IP de l'hôte, la machine de l'attaquant.": "The host IP address, the attacker's machine.",
        "Ne nécessite pas de modification, il suffit de vérifier que le port n'est pas déjà utilisé.": "Usually does not need modification; verify that the port is not already in use.",
        "Auditeur générique, multi-usage": "Generic multi-purpose listener",
        "Écouteur générique, multi-usage, shell normal, liaison de connexion TCP": "Generic multi-purpose listener, normal shell, TCP bind connection",
        "Écouteur générique, multi-usage, shell normal, connexion TCP inversée": "Generic multi-purpose listener, normal shell, reverse TCP connection",
        "Exécute une commande arbitraire (Windows x64)": "Executes an arbitrary command (Windows x64)",
        "Charge un chemin de bibliothèque x64 arbitraire": "Loads an arbitrary x64 library path",
        "Génère une boîte de dialogue via MessageBox à l'aide d'un titre, d'un texte et d'une icône personnalisables": "Generates a dialog box through MessageBox with customizable title, text, and icon",
        "Shell normal, charge utile unique, connexion TCP inversée": "Normal shell, single payload, reverse TCP connection",
        "Shell normal, stager + stage, connexion TCP inversée": "Normal shell, stager plus stage, reverse TCP connection",
        "Charge utile Meterpreter + variétés ci-dessus": "Meterpreter payload plus the variants above",
        "Sessions PowerShell interactives + variétés ci-dessus": "Interactive PowerShell sessions plus the variants above",
        "Serveur VNC (injection réflective) + variétés ci-dessus": "VNC server (reflective injection) plus the variants above",
        "capture de frappes, récupération de mots de passe, écoute du microphone, etc.": "keystroke capture, password recovery, microphone listening, and more.",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = text.replace("<h4>Énumération DNS</h4>", "<h4>DNS Enumeration</h4>")
    text = text.replace("<h4>Énumération Windows</h4>", "<h4>Windows Enumeration</h4>")
    return text


def update_readme_links(text: str) -> str:
    labels = {
        "metasploit-enumeration-services.md": "Service Enumeration with Metasploit",
        "injection-sql-sqlite-sqlmap.md": "SQLite SQL Injection with SQLMap",
        "injection-sql-sqlmap-et-manuel.md": "SQL Injection with SQLMap and Manual Testing",
    }
    for href, label in labels.items():
        text = re.sub(rf'<a href="{re.escape(href)}">[^<]+</a>', f'<a href="{href}">{label}</a>', text)
    return text


def migrate_file(path: Path, cache: dict[str, str]) -> bool:
    original = path.read_text(encoding="utf-8", errors="ignore")
    body = translate_markdown(original, cache)
    body = translate_html_cards(body)
    body = update_readme_links(body)
    key = rel(path)
    meta = SEO[key]
    body = re.sub(r"(?m)^#\s+.+$", f"# {meta['title']}", body, count=1)
    new = frontmatter(meta) + "\n" + body
    if new != original:
        path.write_text(new, encoding="utf-8", newline="\n")
        return True
    return False


def update_summary() -> bool:
    path = ROOT / "SUMMARY.md"
    text = path.read_text(encoding="utf-8", errors="ignore")
    original = text
    for link, meta in SEO.items():
        text = re.sub(rf"\[[^\]]+\]\({re.escape(link)}\)", f"[{meta['title']}]({link})", text)
    if text != original:
        path.write_text(text, encoding="utf-8", newline="\n")
        return True
    return False


def main() -> None:
    cache = load_cache()
    changed = []
    for path in sorted(SECTION.rglob("*.md")):
        if rel(path) not in SEO:
            raise SystemExit(f"Missing SEO metadata for {rel(path)}")
        if migrate_file(path, cache):
            changed.append(rel(path))
            save_cache(cache)
    if update_summary():
        changed.append("SUMMARY.md")
    save_cache(cache)
    print(f"UPDATED {len(changed)}")
    for item in changed:
        print(item)


if __name__ == "__main__":
    main()
