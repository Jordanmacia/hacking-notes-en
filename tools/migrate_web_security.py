from pathlib import Path
import re

ROOT = Path("web")

CATEGORY = {
    "access-control": ("Access Control", "user-lock", "Broken access control, IDOR, privilege escalation, role manipulation, authorization bypass, and admin panel exposure."),
    "api-testing": ("API Testing", "plug", "API testing, server-side parameter pollution, REST endpoint discovery, mass assignment, OpenAPI documentation abuse, and hidden API exploitation."),
    "attaques-llm-web": ("LLM Web Attacks", "brain", "Prompt injection, insecure LLM tool use, excessive agency, output handling flaws, and LLM API exploitation."),
    "llm-web-attacks": ("LLM Web Attacks", "brain", "Prompt injection, insecure LLM tool use, excessive agency, output handling flaws, and LLM API exploitation."),
    "authentication": ("Authentication", "key", "Authentication bypass, user enumeration, password reset flaws, 2FA bypass, brute force, session cookies, and account takeover."),
    "business-logic": ("Business Logic", "lightbulb", "Business logic flaws, workflow bypass, client-side trust abuse, inconsistent controls, and application logic exploitation."),
    "cache-disillusionment": ("Web Cache Deception", "shield-halved", "Web cache deception, path mapping quirks, cacheable private responses, delimiter abuse, and origin normalization issues."),
    "web-cache-deception": ("Web Cache Deception", "shield-halved", "Web cache deception, path mapping quirks, cacheable private responses, delimiter abuse, and origin normalization issues."),
    "cache-poisoning": ("Web Cache Poisoning", "face-woozy", "Web cache poisoning, cache key injection, unkeyed headers, unkeyed cookies, parameter cloaking, and cache-based XSS."),
    "clickjacking": ("Clickjacking", "arrow-pointer", "Clickjacking, UI redressing, iframe abuse, CSRF-assisted attacks, prefilled forms, and anti-frame bypass."),
    "command-injection": ("Command Injection", "terminal", "OS command injection, blind command injection, time delays, output redirection, OOB detection, and command exfiltration."),
    "cors": ("CORS", "shuffle", "CORS misconfiguration, origin reflection, null origin trust, insecure protocols, and cross-origin credential theft."),
    "csrf": ("CSRF", "repeat", "Cross-site request forgery, SameSite bypass, token validation flaws, Referer validation bypass, and exploit server payloads."),
    "deserialization": ("Deserialization", "box-open", "Insecure deserialization, serialized object tampering, gadget chains, PHAR, Java, PHP, Ruby, and object injection."),
    "directory-traversal": ("Directory Traversal", "folder-tree", "Directory traversal, path traversal, file read, traversal sequence bypass, URL decoding bypass, and null byte tricks."),
    "path-traversal": ("Path Traversal", "folder-tree", "Path traversal, file read, traversal sequence bypass, URL decoding bypass, null byte tricks, and path validation weaknesses."),
    "dom": ("DOM Vulnerabilities", "code-branch", "DOM XSS, DOM clobbering, Web Messages, open redirects, cookie manipulation, sinks, and sources."),
    "essential-skills": ("Essential Skills", "suitcase", "Burp Suite workflow, targeted scanning, non-standard data analysis, browser testing, and PortSwigger lab methodology."),
    "file-upload": ("File Upload", "file-arrow-up", "File upload bypass, web shell upload, race conditions, validation bypass, and server-side execution."),
    "uploading-files": ("File Upload", "file-arrow-up", "File upload bypass, web shell upload, race conditions, validation bypass, and server-side execution."),
    "graphql": ("GraphQL", "diagram-project", "GraphQL testing, introspection, private fields, CSRF, brute force bypass, cached endpoints, and IDOR."),
    "host-header": ("Host Header Attacks", "globe", "Host header attacks, password reset poisoning, routing-based SSRF, cache poisoning, and ambiguous request handling."),
    "information-disclosure": ("Information Disclosure", "eye", "Information disclosure, verbose errors, debug pages, backup files, exposed source code, and version control leaks."),
    "injection-nosql": ("NoSQL Injection", "database", "NoSQL injection, MongoDB operator injection, authentication bypass, hidden field extraction, and data exfiltration."),
    "injection-sql": ("SQL Injection", "database", "SQL injection, UNION attacks, blind SQLi, error-based SQLi, time-based SQLi, OOB exfiltration, and DBMS enumeration."),
    "sql-injection": ("SQL Injection", "database", "SQL injection, UNION attacks, blind SQLi, error-based SQLi, time-based SQLi, OOB exfiltration, and DBMS enumeration."),
    "jwt": ("JWT Attacks", "id-card", "JWT authentication bypass, algorithm confusion, weak keys, JWK injection, JKU injection, kid path traversal, and signature validation flaws."),
    "oauth-authentication": ("OAuth Authentication", "key", "OAuth misconfiguration, implicit flow bypass, redirect_uri abuse, token theft, account hijacking, and OpenID SSRF."),
    "pollution-de-prototype": ("Prototype Pollution", "code-branch", "Prototype pollution, client-side DOM XSS, server-side prototype pollution, filter bypass, privilege escalation, and RCE."),
    "prototype-pollution": ("Prototype Pollution", "code-branch", "Prototype pollution, client-side DOM XSS, server-side prototype pollution, filter bypass, privilege escalation, and RCE."),
    "query-smuggling": ("HTTP Request Smuggling", "arrow-right-arrow-left", "HTTP request smuggling, CL.TE, TE.CL, HTTP/2 desync, front-end bypass, tunneling, and cache poisoning."),
    "request-smuggling": ("HTTP Request Smuggling", "arrow-right-arrow-left", "HTTP request smuggling, CL.TE, TE.CL, HTTP/2 desync, front-end bypass, tunneling, and cache poisoning."),
    "race-conditions": ("Race Conditions", "stopwatch", "Race conditions, single-packet attacks, rate-limit bypass, partial construction races, time-sensitive flaws, and Burp Repeater workflows."),
    "ssrf": ("SSRF", "server", "Server-side request forgery, blind SSRF, blacklist bypass, whitelist bypass, internal service access, and Shellshock-based exfiltration."),
    "ssti": ("SSTI", "brackets-curly", "Server-side template injection, sandbox escape, template engine detection, documented exploits, custom payloads, and RCE."),
    "tests-dapi": ("API Testing", "plug", "API testing, server-side parameter pollution, REST endpoint discovery, mass assignment, OpenAPI documentation abuse, and hidden API exploitation."),
    "websockets": ("WebSockets", "plug", "WebSocket testing, message manipulation, handshake abuse, cross-site WebSocket hijacking, and real-time application attacks."),
    "xss": ("XSS", "code", "Cross-site scripting, reflected XSS, stored XSS, DOM XSS, CSP bypass, AngularJS sandbox escape, cookie theft, and credential capture."),
    "xxe": ("XXE", "file-code", "XML external entity injection, file read, SSRF via XXE, blind XXE, OOB exfiltration, local DTD reuse, and XInclude."),
}

PHRASES = [
    ("cross site scripting xss", "Cross-Site Scripting (XSS)"),
    ("cross-site scripting xss", "Cross-Site Scripting (XSS)"),
    ("injection sql", "SQL Injection"),
    ("injections sql", "SQL Injection"),
    ("sql injection", "SQL Injection"),
    ("injection nosql", "NoSQL Injection"),
    ("server side parameter pollution", "server-side parameter pollution"),
    ("pollution de parametres cote serveur", "server-side parameter pollution"),
    ("pollution de paramètres côté serveur", "server-side parameter pollution"),
    ("dans la query string", "in the query string"),
    ("dans une url rest", "in a REST URL"),
    ("cote serveur", "server-side"),
    ("côté serveur", "server-side"),
    ("cote client", "client-side"),
    ("côté client", "client-side"),
    ("contournement", "bypass"),
    ("contourner", "bypass"),
    ("bypass de", "bypass of"),
    ("authentification", "authentication"),
    ("authentification jwt", "JWT authentication"),
    ("mot de passe", "password"),
    ("mots de passe", "passwords"),
    ("reinitialisation", "reset"),
    ("réinitialisation", "reset"),
    ("utilisateur", "user"),
    ("utilisateurs", "users"),
    ("administrateur", "administrator"),
    ("fonctionnalite", "functionality"),
    ("fonctionnalité", "functionality"),
    ("controle d'acces", "access control"),
    ("contrôle d'accès", "access control"),
    ("controle dacces", "access control"),
    ("contrôle dacces", "access control"),
    ("role", "role"),
    ("rôle", "role"),
    ("parametre", "parameter"),
    ("paramètre", "parameter"),
    ("parametres", "parameters"),
    ("paramètres", "parameters"),
    ("requete", "request"),
    ("requête", "request"),
    ("requetes", "requests"),
    ("requêtes", "requests"),
    ("reponse", "response"),
    ("réponse", "response"),
    ("reponses", "responses"),
    ("réponses", "responses"),
    ("entete", "header"),
    ("en-tete", "header"),
    ("en-tête", "header"),
    ("fichier", "file"),
    ("fichiers", "files"),
    ("lecture", "read"),
    ("lire", "read"),
    ("ecriture", "write"),
    ("écriture", "write"),
    ("televersement", "upload"),
    ("téléversement", "upload"),
    ("donnees", "data"),
    ("données", "data"),
    ("divulgation", "disclosure"),
    ("exfiltration", "exfiltration"),
    ("attaque", "attack"),
    ("attaques", "attacks"),
    ("vulnerabilite", "vulnerability"),
    ("vulnérabilité", "vulnerability"),
    ("aveugle", "blind"),
    ("base", "based"),
    ("basique", "basic"),
    ("stocke", "stored"),
    ("stocké", "stored"),
    ("reflechi", "reflected"),
    ("réfléchi", "reflected"),
    ("chaine", "string"),
    ("chaîne", "string"),
    ("chevrons", "angle brackets"),
    ("guillemets", "quotes"),
    ("apostrophe", "apostrophe"),
    ("antislash", "backslash"),
    ("echappe", "escaped"),
    ("échappé", "escaped"),
    ("echappes", "escaped"),
    ("échappés", "escaped"),
    ("encodes", "encoded"),
    ("encodés", "encoded"),
    ("balise", "tag"),
    ("balises", "tags"),
    ("bloquees", "blocked"),
    ("bloquées", "blocked"),
    ("personnalisees", "custom"),
    ("personnalisées", "custom"),
    ("protection", "protection"),
    ("filtre", "filter"),
    ("filtres", "filters"),
    ("liste blanche", "whitelist"),
    ("blacklist", "blacklist"),
    ("redirection ouverte", "open redirect"),
    ("redirection", "redirect"),
    ("origine", "origin"),
    ("fiable", "trusted"),
    ("protocole", "protocol"),
    ("protocoles", "protocols"),
    ("non securises", "insecure"),
    ("non sécurisés", "insecure"),
    ("course", "race"),
    ("condition de course", "race condition"),
    ("conditions de course", "race conditions"),
    ("limitation de debit", "rate limit"),
    ("limitation de débit", "rate limit"),
    ("cache", "cache"),
    ("empoisonnement", "poisoning"),
    ("deserialisation", "deserialization"),
    ("désérialisation", "deserialization"),
    ("serialise", "serialized"),
    ("sérialisé", "serialized"),
    ("objet", "object"),
    ("objets", "objects"),
    ("chaine de gadgets", "gadget chain"),
    ("chaîne de gadgets", "gadget chain"),
    ("traversee de repertoires", "directory traversal"),
    ("traversée de répertoires", "directory traversal"),
    ("chemin", "path"),
    ("chemins", "paths"),
    ("repertoires", "directories"),
    ("répertoires", "directories"),
    ("suppression", "deletion"),
    ("supprimees", "removed"),
    ("supprimées", "removed"),
    ("sans", "without"),
    ("avec", "with"),
    ("dans", "in"),
    ("via", "via"),
    ("pour", "to"),
    ("par", "by"),
]

EXACT_TITLES = {
    "README": None,
    "bscp-certification-guide-pratique": "BSCP Certification Practical Guide",
    "writeup-practice-exam-1-bscp": "BSCP Practice Exam 1 Writeup",
    "writeup-practice-exam-2-bscp": "BSCP Practice Exam 2 Writeup",
}

def smart_title(raw: str) -> str:
    stem = raw[:-3] if raw.endswith(".md") else raw
    if stem in EXACT_TITLES and EXACT_TITLES[stem]:
        return EXACT_TITLES[stem]
    if stem in CATEGORY:
        return CATEGORY[stem][0]
    s = stem.replace("_", " ")
    s = s.replace("2fa", "2FA")
    s = s.replace("cl.te", "CL.TE").replace("te.cl", "TE.CL").replace("h2.cl", "H2.CL").replace("h2.te", "H2.TE")
    s = re.sub(r"(?i)\bxss\b", "XSS", s)
    s = re.sub(r"(?i)\bxxe\b", "XXE", s)
    s = re.sub(r"(?i)\bssrf\b", "SSRF", s)
    s = re.sub(r"(?i)\bssti\b", "SSTI", s)
    s = re.sub(r"(?i)\bcsrf\b", "CSRF", s)
    s = re.sub(r"(?i)\bcors\b", "CORS", s)
    s = re.sub(r"(?i)\bjwt\b", "JWT", s)
    s = re.sub(r"(?i)\boauth\b", "OAuth", s)
    s = re.sub(r"(?i)\bgraphql\b", "GraphQL", s)
    s = re.sub(r"(?i)\bapi\b", "API", s)
    s = re.sub(r"(?i)\bdom\b", "DOM", s)
    s = s.replace("-", " ")
    s = s.replace("dune", "of").replace("dun", "of").replace("dutilisateurs", "of users").replace("dutilisateur", "of user")
    s = s.replace("lauthentification", "authentication").replace("lenregistrement", "registration").replace("ladresse", "address")
    s = s.replace("linterieur", "inside").replace("lorigine", "origin").replace("lurl", "URL").replace("laveugle", "blind")
    s = s.replace("dapi", "API").replace("dimage", "image").replace("derreur", "error").replace("dautres", "other")
    lower = s.lower()
    for fr, en in sorted(PHRASES, key=lambda x: len(x[0]), reverse=True):
        lower = re.sub(r"\b" + re.escape(fr.lower()) + r"\b", en, lower)
    words = []
    keep = {"XSS","XXE","SSRF","SSTI","CSRF","CORS","JWT","OAuth","GraphQL","API","DOM","SQL","NoSQL","CL.TE","TE.CL","H2.CL","H2.TE","OOB","URL","HTTP","RCE","JWK","JKU","DBMS","PHAR","CSP"}
    for w in re.split(r"\s+", lower.strip()):
        if not w:
            continue
        up = w.upper().strip("()")
        if up in keep:
            words.append(up)
        elif w in {"with","by","via","to","in","of","the","a","an","and","or","for","from","on","without","inside","against"}:
            words.append(w)
        else:
            words.append(w[:1].upper() + w[1:])
    title = " ".join(words)
    title = title.replace("Sql", "SQL").replace("Nosql", "NoSQL").replace("Oauth", "OAuth")
    title = title.replace("Javascript", "JavaScript").replace("Html", "HTML").replace("Xml", "XML")
    title = title.replace("Url", "URL").replace("Http", "HTTP").replace("Oob", "OOB")
    title = title.replace("Dbms", "DBMS").replace("Csp", "CSP")
    return re.sub(r"\s+", " ", title).strip()

def split_frontmatter(text: str):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return lines[1:i], "\n".join(lines[i+1:]).lstrip("\n")
    return [], text

def frontmatter(icon: str, desc: str) -> str:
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

def extract_icon(fm_lines, fallback):
    for line in fm_lines:
        if line.strip().startswith("icon:"):
            return line.split(":", 1)[1].strip() or fallback
    return fallback

def page_description(title: str, category_title: str) -> str:
    return f"{title} notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context."

def translate_visible_line(line: str) -> str:
    if line.startswith("#"):
        marks = re.match(r"^(#+)\s+(.*)$", line)
        if marks:
            prefix, title = marks.groups()
            cleaned = translate_label(title)
            return f"{prefix} {cleaned}"
    replacements = {
        "### Toutes les notes": "## All Notes",
        "#### Objectif": "#### Objective",
        "### Objectif": "### Objective",
        "#### Objectif du lab": "#### Lab Objective",
        "### Objectif du lab": "### Lab Objective",
        "#### Objectif du laboratoire": "#### Lab Objective",
        "### Objectif du laboratoire": "### Lab Objective",
        "#### Analyse": "#### Analysis",
        "### Analyse": "### Analysis",
        "#### Analyse et exploitation": "#### Analysis and Exploitation",
        "### Analyse et exploitation": "### Analysis and Exploitation",
        "#### Exploitation": "#### Exploitation",
        "### Exploitation": "### Exploitation",
        "#### Résultat": "#### Result",
        "### Résultat": "### Result",
        "#### Conclusion": "#### Conclusion",
        "### Conclusion": "### Conclusion",
        "#### Identifiants": "#### Credentials",
        "### Identifiants": "### Credentials",
        "#### Observations principales": "#### Key Observations",
        "### Observations principales": "### Key Observations",
        "Compte utilisé dans le labo": "Lab account",
        "Compte à utiliser": "Account to Use",
        "Vous pouvez vous connecter avec": "You can log in with",
        "Pour résoudre le lab": "To solve the lab",
        "Pour résoudre le labo": "To solve the lab",
        "L’objectif": "The objective",
        "L'objectif": "The objective",
        "Objectif": "Objective",
        "Analyse": "Analysis",
        "Résultat": "Result",
        "Réponse": "Response",
        "Suppression de l’utilisateur": "Delete the User",
        "Suppression de l'utilisateur": "Delete the User",
        "Réinitialisation du mot de passe": "Password Reset",
        "Mot de passe oublié": "Forgot Password",
        "Fonctionnalité": "Functionality",
        "Contournement": "Bypass",
    }
    out = line
    for a, b in sorted(replacements.items(), key=lambda x: len(x[0]), reverse=True):
        out = out.replace(a, b)
    return out

def translate_label(label: str) -> str:
    original = label
    s = label.strip()
    s = re.sub(r"\s+", " ", s)
    # If the label is clearly a filename-ish French title, use the same converter.
    if re.search(r"[éèêàùç]|\\b(avec|dans|pour|contournement|vulnerabilite|vulnérabilité|requete|requête|utilisateur|mot de passe|attaque|injection sql|aveugle|dune|dun|cote|côté)\\b", s, re.I):
        slug = s.lower()
        slug = slug.replace("—", "-").replace("–", "-").replace("/", " ")
        slug = re.sub(r"[()]", " ", slug)
        slug = slug.replace(" ", "-")
        s = smart_title(slug)
    else:
        s = s.replace("Injection SQL", "SQL Injection")
        s = s.replace("injection SQL", "SQL injection")
        s = s.replace("Smuggling de requêtes", "HTTP Request Smuggling")
        s = s.replace("Failles DOM", "DOM Vulnerabilities")
        s = s.replace("Téléversement de fichiers", "File Upload")
        s = s.replace("Conditions de course", "Race Conditions")
        s = s.replace("Désillusion du cache", "Web Cache Deception")
        s = s.replace("Divulgation d'informations", "Information Disclosure")
        s = s.replace("Attaques LLM Web", "LLM Web Attacks")
        s = s.replace("Tests d'API", "API Testing")
    s = s.replace("Par Injection SQL", "by SQL Injection")
    s = s.replace("Avec", "with").replace("Dans", "in").replace("Pour", "to")
    s = s.replace(" Et ", " and ").replace(" Du ", " of ").replace(" De ", " of ")
    s = s.replace("Jwt", "JWT").replace("Oauth", "OAuth").replace("Sql", "SQL")
    s = s.replace("Xss", "XSS").replace("Ssti", "SSTI").replace("Ssrf", "SSRF").replace("Csrf", "CSRF").replace("Xxe", "XXE")
    return re.sub(r"\s+", " ", s).strip() or original

def is_code_fence(line: str) -> bool:
    return line.lstrip().startswith("```")

def process_page(path: Path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    fm, body = split_frontmatter(text)
    rel = path.relative_to(ROOT)
    cat = rel.parts[0] if len(rel.parts) > 1 else ""
    cat_title, icon, _ = CATEGORY.get(cat, ("Web Security", "shield", "Web security testing notes."))
    title = smart_title(path.stem)
    if path.name == "README.md":
        return
    desc = page_description(title, cat_title)
    icon = extract_icon(fm, icon)
    lines = body.splitlines()
    in_code = False
    saw_h1 = False
    out = []
    for line in lines:
        if is_code_fence(line):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue
        if line.startswith("# ") and not saw_h1:
            out.append(f"# {title}")
            saw_h1 = True
            continue
        out.append(translate_visible_line(line))
    if not saw_h1:
        out.insert(0, f"# {title}")
        out.insert(1, "")
    new = frontmatter(icon, desc) + "\n".join(out).rstrip() + "\n"
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")

def link_table(files):
    rows = []
    for f in sorted(files, key=lambda p: smart_title(p.stem).lower()):
        rows.append(f'<tr><td><a href="{f.name}">{smart_title(f.stem)}</a></td></tr>')
    return '<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody>' + "".join(rows) + "</tbody></table>"

def process_readme(path: Path):
    rel = path.relative_to(ROOT)
    cat = rel.parts[0] if rel.parts else ""
    if path == ROOT / "README.md":
        return
    title, icon, keywords = CATEGORY.get(cat, (smart_title(cat), "shield", f"{smart_title(cat)} PortSwigger web security labs and exploitation notes."))
    files = [p for p in path.parent.glob("*.md") if p.name != "README.md"]
    body = [
        f"# {title}",
        "",
        f"{title} notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.",
        "",
        "## Keywords",
        "",
        keywords,
        "",
        "## Testing Workflow",
        "",
        "1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.",
        "2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.",
        "3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.",
        "4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.",
        "",
        "## Labs",
        "",
        link_table(files) if files else "No lab pages are currently linked in this section.",
        "",
    ]
    new = frontmatter(icon, keywords) + "\n".join(body)
    old = path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""
    if new != old:
        path.write_text(new, encoding="utf-8", newline="\n")

def card(icon, title, desc, href):
    return f'<tr><td><h3><i class="fa-{icon}" style="color:$primary;">:{icon}:</i></h3></td><td><h4>{title}</h4></td><td>{desc}</td><td><a href="{href}">{href.rstrip("/")}</a></td></tr>'

def process_web_readme():
    ordered = [
        "injection-sql","xss","csrf","clickjacking","dom","cors","xxe","ssrf","query-smuggling","command-injection","ssti","directory-traversal","access-control","authentication","websockets","cache-poisoning","deserialization","information-disclosure","business-logic","host-header","oauth-authentication","uploading-files","jwt","essential-skills","prototype-pollution","graphql","race-conditions","injection-nosql","api-testing","llm-web-attacks","web-cache-deception"
    ]
    rows = []
    for d in ordered:
        p = ROOT / d
        if not p.exists():
            continue
        title, icon, desc = CATEGORY[d]
        rows.append(card(icon, title, desc, f"{d}/"))
    table = '<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody>' + "".join(rows) + "</tbody></table>"
    cert_rows = [
        card("shield-halved", "BSCP Certification Guide", "Burp Suite Certified Practitioner preparation, methodology, exam workflow, and study references.", "bscp-certification-guide-pratique.md"),
        card("shield-halved", "BSCP Practice Exam 1", "Practice exam writeup covering XSS, SQL injection, Java deserialization, and exploitation chain validation.", "writeup-practice-exam-1-bscp.md"),
        card("shield-halved", "BSCP Practice Exam 2", "Practice exam writeup focused on PortSwigger-style exploitation paths and exam execution flow.", "writeup-practice-exam-2-bscp.md"),
    ]
    cert_table = '<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody>' + "".join(cert_rows) + "</tbody></table>"
    body = f"""# Web Security - PortSwigger

{{% embed url="https://portswigger.net/web-security/all-labs" %}}

PortSwigger Web Security Academy notes for practical web application security testing, Burp Suite workflows, vulnerability exploitation, payload validation, and BSCP preparation.

## Keywords

PortSwigger Web Security Academy, Burp Suite, BSCP, web application penetration testing, SQL injection, XSS, CSRF, SSRF, XXE, HTTP request smuggling, access control, authentication bypass, deserialization, web cache poisoning, OAuth, JWT, GraphQL, API testing, race conditions, file upload, DOM vulnerabilities.

## Testing Workflow

1. Map the feature, request, parameter, cookie, header, browser sink, or API endpoint involved in the lab.
2. Reproduce the vulnerability in Burp Suite with the smallest payload that proves control.
3. Escalate only when the behavior is confirmed, keeping payloads and lab credentials exact.
4. Capture the exploitation path with concise notes: trigger, impact, final proof, and remediation context.

## Vulnerability Categories

{table}

## Certification and Exam Preparation

{cert_table}
"""
    new = frontmatter("shield", "PortSwigger Web Security Academy notes for Burp Suite labs, web application vulnerabilities, exploitation workflows, payload validation, and BSCP preparation.") + body
    (ROOT / "README.md").write_text(new, encoding="utf-8", newline="\n")

def process_summary():
    path = Path("SUMMARY.md")
    text = path.read_text(encoding="utf-8", errors="ignore")
    def repl(m):
        label, link = m.group(1), m.group(2)
        if not link.startswith("web/"):
            return m.group(0)
        p = Path(link)
        if p.name == "README.md":
            key = p.parent.name
            title = CATEGORY.get(key, (smart_title(key),))[0]
        else:
            title = smart_title(p.stem)
        return f"[{title}]({link})"
    new = re.sub(r"\[([^\]]+)\]\((web/[^)]+)\)", repl, text)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")

def main():
    process_web_readme()
    for readme in ROOT.glob("*/README.md"):
        process_readme(readme)
    for page in ROOT.rglob("*.md"):
        process_page(page)
    process_summary()

if __name__ == "__main__":
    main()
