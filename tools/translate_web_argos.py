from pathlib import Path
import json
import re
import subprocess

import argostranslate.translate as translate

ROOT = Path("web")
CACHE_PATH = Path(".translation-cache-web-v2.json")

langs = translate.get_installed_languages()
EN = next(l for l in langs if l.name == "English")
FR = next(l for l in langs if l.name == "French")
ES = next(l for l in langs if l.name == "Spanish")
FR_EN = FR.get_translation(EN)
ES_EN = ES.get_translation(EN)

cache = json.loads(CACHE_PATH.read_text(encoding="utf-8")) if CACHE_PATH.exists() else {}

FRENCH_HINT = re.compile(
    r"[éèêàùçÉÀ]|(?<![A-Za-z])("
    r"avec|dans|pour|sans|cela|permet|permettant|Voici|Puis|Ensuite|Nous|nous|Vous|vous|"
    r"Le|La|Les|Ce|Cette|Cet|Objectif|Analyse|Résultat|Réponse|requête|réponse|utilisateur|"
    r"mot de passe|identifiants|suppression|contournement|vulnérabilité|Téléverser|Créer|Envoyer|"
    r"exécuter|accéder|récupérer|données|fichier|chemin|labo|laboratoire|fonctionnalité"
    r")(?![A-Za-z])",
    re.IGNORECASE,
)

SPANISH_HINT = re.compile(r"(?<![A-Za-z])(usuario|contraseña|archivo|objetivo|analisis|análisis|respuesta|petición|solicitud|cabecera|inicio de sesión)(?![A-Za-z])", re.I)

CATEGORY_ICON = {
    "access-control": "user-lock",
    "api-testing": "plug",
    "attaques-llm-web": "brain",
    "llm-web-attacks": "brain",
    "authentication": "key",
    "business-logic": "lightbulb",
    "cache-disillusionment": "shield-halved",
    "web-cache-deception": "shield-halved",
    "cache-poisoning": "face-woozy",
    "clickjacking": "arrow-pointer",
    "command-injection": "terminal",
    "cors": "shuffle",
    "csrf": "repeat",
    "deserialization": "box-open",
    "directory-traversal": "folder-tree",
    "path-traversal": "folder-tree",
    "dom": "code-branch",
    "essential-skills": "suitcase",
    "file-upload": "file-arrow-up",
    "uploading-files": "file-arrow-up",
    "graphql": "diagram-project",
    "host-header": "globe",
    "information-disclosure": "eye",
    "injection-nosql": "database",
    "injection-sql": "database",
    "sql-injection": "database",
    "jwt": "id-card",
    "oauth-authentication": "key",
    "pollution-de-prototype": "code-branch",
    "prototype-pollution": "code-branch",
    "query-smuggling": "arrow-right-arrow-left",
    "request-smuggling": "arrow-right-arrow-left",
    "race-conditions": "stopwatch",
    "ssrf": "server",
    "ssti": "brackets-curly",
    "tests-dapi": "plug",
    "websockets": "plug",
    "xss": "code",
    "xxe": "file-code",
}

PROTECT_PATTERNS = [
    r"`[^`]*`",
    r"https?://[^\s)\"']+",
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    r"\b[a-zA-Z0-9_.-]+:[a-zA-Z0-9_.!@#$%^&*+=?/-]+\b",
    r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}",
    r"<[^>]+>",
    r"\{\%[^%]*\%\}",
]

GLOSSARY = [
    ("customer-side", "client-side"),
    ("Customer-side", "Client-side"),
    ("server exploit", "exploit server"),
    ("Server Exploit", "Exploit Server"),
    ("parameter   KEEP", "parameter KEEP"),
    ("Angle Rafters", "Angle Brackets"),
    ("Rafters", "Angle Brackets"),
    ("rafters", "angle brackets"),
    ("Antislash", "Backslash"),
    ("antislash", "backslash"),
    ("JavaScript Channel", "JavaScript String"),
    ("channel JavaScript", "JavaScript string"),
    ("Channel", "String"),
    ("channel", "string"),
    ("canonical beacon", "canonical tag"),
    ("Canonical Beacon", "Canonical Tag"),
    ("CSRF Windows", "CSRF Defenses"),
    ("CSP Attack by Hanging Marking", "CSP Dangling Markup Attack"),
    ("hanging marking", "dangling markup"),
    ("Hanging Marking", "Dangling Markup"),
    ("Confidence Protocols", "Trusted Protocols"),
    ("non-secure", "insecure"),
    ("White List", "Whitelist"),
    ("white list", "whitelist"),
    ("Black List", "Blacklist"),
    ("black list", "blacklist"),
    ("Low Key", "Weak Key"),
    ("low key", "weak key"),
    ("Default Logic", "Flawed Logic"),
    ("default logic", "flawed logic"),
    ("Debit Limitation", "Rate Limit"),
    ("debit limitation", "rate limit"),
    ("gross forcing", "brute forcing"),
    ("Gross Forcing", "Brute Forcing"),
    ("anti-gross force", "anti-brute-force"),
    ("gross force", "brute force"),
    ("brute strength", "brute force"),
    ("Xss", "XSS"),
    ("xss", "XSS"),
    ("Xxe", "XXE"),
    ("xxe", "XXE"),
    ("Ssrf", "SSRF"),
    ("ssrf", "SSRF"),
    ("Ssti", "SSTI"),
    ("ssti", "SSTI"),
    ("Csrf", "CSRF"),
    ("csrf", "CSRF"),
    ("Cors", "CORS"),
    ("cors", "CORS"),
    ("Jwt", "JWT"),
    ("jwt", "JWT"),
    ("Oauth", "OAuth"),
    ("oauth", "OAuth"),
    ("Graphql", "GraphQL"),
    ("graphql", "GraphQL"),
    ("Sql", "SQL"),
    ("sql", "SQL"),
    ("Nosql", "NoSQL"),
    ("nosql", "NoSQL"),
    ("Javascript", "JavaScript"),
    ("javascript", "JavaScript"),
    ("Html", "HTML"),
    ("html", "HTML"),
    ("Xml", "XML"),
    ("xml", "XML"),
    ("Url", "URL"),
    ("url", "URL"),
    ("Http", "HTTP"),
    ("http", "HTTP"),
    ("Oob", "OOB"),
    ("oob", "OOB"),
    ("Dbms", "DBMS"),
    ("dbms", "DBMS"),
    ("Csp", "CSP"),
    ("csp", "CSP"),
    ("Burp continuation", "Burp Repeater"),
    ("Exploit server", "exploit server"),
    ("laboratory", "lab"),
    ("Laboratory", "Lab"),
    ("mail address", "email address"),
    ("e-mail address", "email address"),
    ("cookie of session", "session cookie"),
    ("request POST", "POST request"),
    ("request GET", "GET request"),
    ("header Referer", "Referer header"),
    ("the user Carlos", "the user carlos"),
]

TITLE_GLOSSARY = [
    ("Clause Where", "WHERE Clause"),
    ("Without Encoding", "without Encoding"),
    ("With Encoding", "with Encoding"),
    ("Not Linked to Session", "not Linked to the Session"),
    ("Linked to a Cookie Not Linked to Session", "Linked to a Cookie not Linked to the Session"),
    ("Not Verified", "Unverified"),
    ("Key Low", "Weak Key"),
    ("Cote Server", "Server-Side"),
    ("Cote Client", "Client-Side"),
    ("Side Server", "Server-Side"),
    ("Side Client", "Client-Side"),
    ("Sandbox Angularjs", "AngularJS Sandbox"),
    ("Angularjs", "AngularJS"),
    ("Jquery", "jQuery"),
    ("Innerhtml", "innerHTML"),
    ("Location.search", "location.search"),
    ("Document.write", "document.write"),
    ("Onclick", "onclick"),
    ("Href", "href"),
    ("Kid", "kid"),
    ("Jku", "jku"),
    ("Jwk", "JWK"),
    ("Dtd", "DTD"),
    ("Crlf", "CRLF"),
    ("Samesite", "SameSite"),
    ("Innerhtml", "innerHTML"),
    ("Angularjs", "AngularJS"),
    ("Jquery", "jQuery"),
    ("Php", "PHP"),
    ("Apis", "APIs"),
    ("Ip", "IP"),
    ("Mysql", "MySQL"),
    ("Mssql", "MSSQL"),
    ("Postgresql", "PostgreSQL"),
    ("Sgbd", "DBMS"),
]

def apply_glossary(text: str, title: bool = False) -> str:
    for a, b in GLOSSARY:
        text = re.sub(r"\b" + re.escape(a) + r"\b", b, text)
    if title:
        for a, b in TITLE_GLOSSARY:
            text = text.replace(a, b)
    return text

def seo_frontmatter(icon: str, desc: str) -> str:
    return f"""---
description: >-
  {desc}
icon: {icon}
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
    visible: true
  actions:
    visible: true
---
"""

def original_text(path: Path) -> str:
    rel = path.as_posix()
    try:
        cp = subprocess.run(["git", "show", f"HEAD:{rel}"], check=True, capture_output=True)
        return cp.stdout.decode("utf-8", errors="ignore")
    except Exception:
        return path.read_text(encoding="utf-8", errors="ignore")

def protect(text: str):
    items = []
    def repl(m):
        token = f"CODETOKEN{len(items)}X"
        items.append(m.group(0))
        return token
    for pat in PROTECT_PATTERNS:
        text = re.sub(pat, repl, text)
    return text, items

def unprotect(text: str, items):
    for i, value in enumerate(items):
        text = text.replace(f"CODETOKEN{i}X", value)
    return text

def cleanup_prose(text: str) -> str:
    replacements = [
        ("#### Objectif", "#### Objective"),
        ("#### Identifiants", "#### Credentials"),
        ("#### Analyse", "#### Analysis"),
        ("#### Résultat", "#### Result"),
        ("#### Exploitation", "#### Exploitation"),
        ("**Objectif**", "**Objective**"),
        ("**Identifiants**", "**Credentials**"),
        ("Vous pouvez vous connecter avec le compte suivant :", "You can log in with the following account:"),
        ("Vous pouvez vous connecter avec les comptes suivants :", "You can log in with the following accounts:"),
        ("Identifiants fournis :", "Provided credentials:"),
        ("Identifiants fournis", "Provided credentials"),
        ("But du lab", "Lab objective"),
        ("But of the lab", "Lab objective"),
        ("**But of the lab:**", "**Lab objective:**"),
        ("**But du lab:**", "**Lab objective:**"),
        ("chevrons", "angle brackets"),
        ("Chevrons", "Angle brackets"),
        ("accolade", "brace"),
        ("accolades", "braces"),
        ("nulle key", "null key"),
        ("SGBD", "DBMS"),
        ("SGDB", "DBMS"),
        ("vamos to hack a tipo intruder attack", "configure a Burp Intruder attack"),
        ("the visitor user's email address without his or her consent", "the victim user's email address without consent"),
        ("without that it is linked to its session", "without it being tied to their session"),
        ("his AU", "the victim's User-Agent"),
        ("AU", "User-Agent"),
    ]
    for a, b in replacements:
        text = text.replace(a, b)
    text = re.sub(r"\*\* Interpretation:\*\*", "**Interpretation:**", text)
    text = re.sub(r"\*\* ?trusts\*\*", "**trusts**", text)
    text = re.sub(r"\*\* ?strictly\*\*", "**strictly**", text)
    text = re.sub(r"\*\* ?every minute\*\*", "**every minute**", text)
    text = re.sub(r"\*\* ?his language", "**the victim's language", text)
    return text

def should_translate(text: str) -> str | None:
    if not text.strip():
        return None
    if text.lstrip().startswith(("{%", "<figure", "<table", "<tr", "<td", "<thead", "<tbody", "</")):
        return None
    if FRENCH_HINT.search(text):
        return "fr"
    if SPANISH_HINT.search(text):
        return "es"
    return None

def translate_text(text: str, lang: str) -> str:
    key = f"{lang}:{text}"
    if key in cache:
        return cache[key]
    masked, items = protect(text)
    engine = FR_EN if lang == "fr" else ES_EN
    translated = engine.translate(masked)
    translated = unprotect(translated, items)
    translated = apply_glossary(translated)
    translated = translated.replace(" ,", ",").replace(" .", ".").replace(" :", ":")
    translated = cleanup_prose(translated)
    cache[key] = translated
    return translated

def normalize_slug(stem: str) -> str:
    s = stem.replace("-", " ").replace("_", " ")
    fixes = {
        "dutilisateurs": "d'utilisateurs",
        "dutilisateur": "d'utilisateur",
        "dune": "d'une",
        "dun": "d'un",
        "dautres": "d'autres",
        "dimage": "d'image",
        "derreur": "d'erreur",
        "dinformations": "d'informations",
        "dobjets": "d'objets",
        "dalgorithme": "d'algorithme",
        "dauthentification": "d'authentification",
        "lauthentification": "l'authentification",
        "lapplication": "l'application",
        "ladresse": "l'adresse",
        "len": "l'en",
        "lurl": "l'URL",
        "linterieur": "l'intérieur",
        "lorigine": "l'origine",
        "laveugle": "l'aveugle",
        "cote": "côté",
        "securite": "sécurité",
        "securises": "sécurisés",
        "requetes": "requêtes",
        "reponse": "réponse",
        "reponses": "réponses",
        "vulnerabilite": "vulnérabilité",
        "vulnerabilites": "vulnérabilités",
        "donnees": "données",
        "cle": "clé",
        "reinitialisation": "réinitialisation",
        "televersement": "téléversement",
        "evasion": "évasion",
        "reflechi": "réfléchi",
        "stocke": "stocké",
        "protege": "protégé",
        "tres": "très",
        "encodes": "encodés",
        "echappes": "échappés",
        "echappee": "échappée",
        "bloquees": "bloquées",
        "autorisees": "autorisées",
        "personnalisees": "personnalisées",
        "champs": "champs",
    }
    for a, b in sorted(fixes.items(), key=lambda x: len(x[0]), reverse=True):
        s = re.sub(r"\b" + re.escape(a) + r"\b", b, s)
    return s

def title_case(text: str) -> str:
    keep_lower = {"a", "an", "and", "as", "at", "by", "for", "from", "in", "of", "on", "or", "the", "to", "via", "with", "without"}
    out = []
    for i, w in enumerate(text.split()):
        bare = w.strip("()")
        if re.fullmatch(r"(XSS|XXE|SSRF|SSTI|CSRF|CORS|JWT|OAuth|GraphQL|API|DOM|SQL|NoSQL|CL\.TE|TE\.CL|H2\.CL|H2\.TE|OOB|URL|HTTP|RCE|JWK|JKU|DBMS|PHAR|CSP|CRLF|DTD)", bare, re.I):
            out.append(w.upper().replace("OAUTH", "OAuth").replace("GRAPHQL", "GraphQL").replace("NOSQL", "NoSQL"))
        elif i > 0 and w.lower() in keep_lower:
            out.append(w.lower())
        elif "." in w and not w.endswith("."):
            out.append(w)
        else:
            out.append(w[:1].upper() + w[1:])
    return " ".join(out)

def title_from_stem(stem: str) -> str:
    exact = {
        "README": None,
        "bscp-certification-guide-pratique": "BSCP Certification Practical Guide",
        "writeup-practice-exam-1-bscp": "BSCP Practice Exam 1 Writeup",
        "writeup-practice-exam-2-bscp": "BSCP Practice Exam 2 Writeup",
    }
    if stem in exact:
        return exact[stem]
    phrase = normalize_slug(stem)
    lang = "fr" if FRENCH_HINT.search(phrase) or re.search(r"\b(avec|dans|pour|sans|d'|l'|côté|vulnérabilité|requête|réponse)\b", phrase, re.I) else "en"
    if lang == "fr":
        title = FR_EN.translate(phrase)
    else:
        title = phrase
    title = apply_glossary(title, title=True)
    title = title.replace("sql injection", "SQL injection")
    title = re.sub(r"\s+", " ", title).strip(" .")
    return title_case(title)

def split_frontmatter(text: str):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[: i + 1]), "\n".join(lines[i + 1 :]).lstrip("\n")
    return "", text

def translate_body(path: Path):
    source = original_text(path)
    old_fm, body = split_frontmatter(source)
    rel = path.relative_to(ROOT)
    cat = rel.parts[0] if len(rel.parts) > 1 else ""
    icon = CATEGORY_ICON.get(cat, "shield")
    title_for_desc = title_from_stem(path.stem) if path.name != "README.md" else title_from_stem(path.parent.name)
    desc = f"{title_for_desc} notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context."
    fm = seo_frontmatter(icon, desc)
    lines = body.splitlines()
    out = []
    paragraph = []
    in_code = False

    def flush():
        nonlocal paragraph
        if not paragraph:
            return
        block = "\n".join(paragraph)
        lang = should_translate(block)
        if lang:
            block = translate_text(block, lang)
        out.extend(block.splitlines())
        paragraph = []

    for line in lines:
        if line.lstrip().startswith("```"):
            flush()
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue
        if line.startswith("# "):
            flush()
            title = title_from_stem(path.stem)
            out.append(f"# {title}" if title else line)
            continue
        if line.startswith("#"):
            flush()
            content = re.sub(r"^#+\s*", "", line)
            lang = should_translate(content)
            if lang:
                content = translate_text(content, lang)
            out.append(re.sub(r"^(#+)\s*.*$", lambda m: f"{m.group(1)} {title_case(apply_glossary(content, True))}", line))
            continue
        if not line.strip() or line.lstrip().startswith(("{%", "<figure", "<table", "<tr", "<td", "<thead", "<tbody", "</")):
            flush()
            out.append(line)
            continue
        paragraph.append(line)
    flush()
    new = fm + "\n".join(out).rstrip() + "\n"
    new = cleanup_prose(new)
    current = path.read_text(encoding="utf-8", errors="ignore")
    if new != current:
        path.write_text(new, encoding="utf-8", newline="\n")

def update_readme_tables(path: Path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    def repl(m):
        href = m.group(1)
        title = title_from_stem(Path(href).stem)
        return f'<a href="{href}">{title}</a>'
    new = re.sub(r'<a href="([^"]+\.md)">[^<]+</a>', repl, text)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")

def update_summary():
    path = Path("SUMMARY.md")
    text = path.read_text(encoding="utf-8", errors="ignore")
    def repl(m):
        link = m.group(2)
        if not link.startswith("web/"):
            return m.group(0)
        p = Path(link)
        if p.name == "README.md":
            # Keep top-level and category titles as they already come from the README migration.
            title = title_from_stem(p.parent.name)
            if p.parent.name == "web":
                title = "Web Security - PortSwigger"
        else:
            title = title_from_stem(p.stem)
        return f"[{title}]({link})"
    new = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, text)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")

def main():
    for path in ROOT.rglob("*.md"):
        if path.name == "README.md":
            continue
        translate_body(path)
    for path in ROOT.glob("*/README.md"):
        update_readme_tables(path)
    update_summary()
    CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
