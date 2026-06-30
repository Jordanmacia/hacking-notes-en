from pathlib import Path
import json
import re
import time

from deep_translator import GoogleTranslator


ROOTS = [
    Path("writeups-ctf/hackthebox/linux-easy"),
    Path("writeups-ctf/hackthebox/linux-medium"),
    Path("writeups-ctf/hackthebox/windows-easy"),
    Path("writeups-ctf/hackthebox/windows-medium"),
    Path("writeups-ctf/vulnhub/linux-vulnhub"),
    Path("writeups-ctf/vulnhub/windows-vulnhub.md"),
]

CACHE_PATH = Path(".translation-cache-ctf.json")
TRANSLATOR = GoogleTranslator(source="auto", target="en")

NEEDS_TRANSLATION = re.compile(
    r"[éèêàùçñáíóúÉÈÀÇÑÁÍÓÚ]|"
    r"\b(Nous|nous|Vous|vous|Utilisation|Recherche|Création|Vérification|Analyse|Exploration|"
    r"répertoire|fichier|commande|requête|connexion|identifiants|mot de passe|privilège|"
    r"élévation|vulnérabilité|serveur|outil|données|accès|télécharg|Exécution|Méthode|"
    r"Énumération|Accès|Connexion|système|depuis|avec|dans|pour|sur|vers|"
    r"configuración|archivo|contraseña|usuario|comando|carpeta|servidor)\b",
    re.I,
)

SKIP_LINE = re.compile(
    r"^\s*$|^\s*```|^\s*{%|^\s*<figure|^\s*</?div|^\s*<table|^\s*</?tr|^\s*</?td|"
    r"^\s*<img|^\s*!\[|^\s*\|"
)

COMMANDISH = re.compile(
    r"^\s*(nmap|gobuster|ffuf|wfuzz|curl|wget|python\d?|sudo|ssh|nc|netcat|smbmap|smbclient|"
    r"crackmapexec|impacket-|john|hashcat|cat|ls|cd|chmod|chown|cp|mv|rm|echo|bash|powershell|"
    r"cmd\.exe|certutil|reg|sc\.exe|whoami|ipconfig|ifconfig|arp-scan|mysql|psql|docker)\b"
)

PROTECT_PATTERNS = [
    re.compile(r"`[^`]*`"),
    re.compile(r"https?://[^\s)\]\"'>]+"),
    re.compile(r"\[[^\]]+\]\([^)]+\)"),
    re.compile(r"<a\b[^>]*>.*?</a>", re.I),
]


def iter_paths():
    for root in ROOTS:
        if root.is_file():
            yield root
        elif root.exists():
            yield from root.glob("*.md")


def split_frontmatter(text):
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", text
    return text[: end + 5], text[end + 5 :]


def split_fenced(text):
    return re.split(r"(```.*?```)", text, flags=re.S)


def protect(text):
    values = []

    def repl(match):
        values.append(match.group(0))
        return f"__KEEP_{len(values)-1}__"

    for pattern in PROTECT_PATTERNS:
        text = pattern.sub(repl, text)
    return text, values


def unprotect(text, values):
    for i, value in enumerate(values):
        text = text.replace(f"__KEEP_{i}__", value)
    return text


def preserve_prefix(line):
    m = re.match(r"^(\s*(?:[-*]|\d+\.)\s+)?(#+\s+)?(>+\s*)?", line)
    if not m:
        return "", line
    prefix = "".join(part or "" for part in m.groups())
    return prefix, line[len(prefix) :]


def postprocess(text):
    replacements = {
        "Privilege elevation": "Privilege escalation",
        "privilege elevation": "privilege escalation",
        "rights elevation": "privilege escalation",
        "reverse hull": "reverse shell",
        "web hull": "web shell",
        "BurpSuite": "Burp Suite",
        "Metasploit Framework": "Metasploit",
        "Identifiers": "Credentials",
        "identifiers": "credentials",
        "Directory crossing": "Directory traversal",
        "SQL Injection": "SQL injection",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = re.sub(r"\s+([:;,.])", r"\1", text)
    return text


def should_translate(line):
    stripped = line.strip()
    if SKIP_LINE.search(line):
        return False
    if COMMANDISH.search(line):
        return False
    if len(stripped) < 3:
        return False
    return bool(NEEDS_TRANSLATION.search(line))


def translate_line(line, cache):
    newline = "\n" if line.endswith("\n") else ""
    body = line[:-1] if newline else line
    if not should_translate(body):
        return line
    prefix, content = preserve_prefix(body)
    if not content.strip():
        return line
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
            print(f"SKIP_TRANSLATION_TIMEOUT {key[:90]!r} :: {last_error}")
            return line
        cache[key] = translated
        time.sleep(0.18)
    translated = unprotect(translated, values)
    translated = postprocess(translated)
    if content.startswith("**") and content.endswith("**") and not translated.startswith("**"):
        translated = f"**{translated.strip('* ')}**"
    return prefix + translated + newline


def translate_markdown(text, cache):
    front, body = split_frontmatter(text)
    parts = split_fenced(body)
    for i in range(0, len(parts), 2):
        parts[i] = "".join(translate_line(line, cache) for line in parts[i].splitlines(True))
    return front + "".join(parts)


def load_cache():
    if CACHE_PATH.exists():
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    return {}


def save_cache(cache):
    CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    cache = load_cache()
    changed = []
    for path in iter_paths():
        if "academy-htb" in path.as_posix():
            continue
        original = path.read_text(encoding="utf-8")
        translated = translate_markdown(original, cache)
        if translated != original:
            path.write_text(translated, encoding="utf-8", newline="\n")
            changed.append(path.as_posix())
            save_cache(cache)
            print(f"TRANSLATED {path.as_posix()}")
    save_cache(cache)
    print(f"TRANSLATED_FILES {len(changed)}")
    print(f"CACHE_ENTRIES {len(cache)}")


if __name__ == "__main__":
    main()
