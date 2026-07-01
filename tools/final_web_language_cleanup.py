from pathlib import Path
import re

from translate_web_argos import ES_EN, FR_EN, apply_glossary


ROOT = Path("web")

PROTECT_PATTERNS = [
    r"`[^`]*`",
    r"https?://[^\s)\"']+",
    r"<[^>]+>",
    r"\{\%[^%]*\%\}",
]

LINE_HINT = re.compile(
    r"[àâäçéèêëîïôöùûüÿœÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŸŒ]"
    r"|(?<![A-Za-z])("
    r"Contexte|Objectif|Etape|Requete|Reponse|Connexion|Soumission|Fonctionnement|"
    r"Observation Du|Modification Du|Achat Du|Manipulation Du|Validation du|"
    r"Construction du|Cha[iî]ne|Envoi par|Sur l|On remplace|On commence|"
    r"On demande|Au lieu|Un payload|serveur D.exploit|Exploit Serveur|"
    r"Lecture De|Description Du|Recherche De|Forge Du|Contenu du|"
    r"du payload|du token|du compte|du formulaire|du JWT|du web shell|"
    r"Exploitation de l|Exploitation du|Injection De Commandes|Web Shell Par|"
    r"vemos que|pagina|contenido"
    r")(?![A-Za-z])",
    re.IGNORECASE,
)

SPANISH_HINT = re.compile(
    r"(?<![A-Za-z])(vemos|pagina|contenido|usuario|contraseña|petici[oó]n|respuesta)(?![A-Za-z])",
    re.IGNORECASE,
)

TITLE_FIXES = {
    "Exploitation by Dangerous Management of Exits in Llm": "Exploiting Unsafe LLM Output Handling",
    "Exploitation of Llm Apis with Excessive Agency": "Exploiting LLM APIs with Excessive Agency",
    "Exploitation of Vulnerabilities in Llm Apis": "Exploiting Vulnerabilities in LLM APIs",
    "Exploitation of Llm Apis with Excessive Agentivitis": "Exploiting LLM APIs with Excessive Agency",
    "Explosion by Hazardous Management of Exits in Llm": "Exploiting Unsafe LLM Output Handling",
    "Injection Indirecte De Prompts": "Indirect Prompt Injection",
    "Empoisonnement De Cache Cible via Un Header Inconnu": "Targeted Cache Poisoning via an Unknown Header",
    "Poisoning of the Cache with Several Heads": "Cache Poisoning with Multiple Headers",
    "Poisoning of the Cache with an Unindexed Head": "Cache Poisoning with an Unkeyed Header",
    "Poisoning of the Cache to Exploit a XSS DOM with Strict Cache": "Cache Poisoning to Exploit DOM XSS with Strict Cache",
    "Normalisation Durl": "URL Normalization",
    "Poisoning with Cookie Non Index": "Cache Poisoning with an Unkeyed Cookie",
    "Poisoning with Non Indexed Cookie": "Cache Poisoning with an Unkeyed Cookie",
    "Injection De Commandes Cas Simple": "Basic OS Command Injection",
    "Injection of Blind Commands with Time Delay": "Blind OS Command Injection with Time Delay",
    "Injection of Blind Controls with OOB Exfiltration": "Blind OS Command Injection with OOB Exfiltration",
    "Injection of Blind Commands with Interaction OOB": "Blind OS Command Injection with OOB Interaction",
    "Injection of Blind Bone Controls with Output Redirection": "Blind OS Command Injection with Output Redirection",
    "Command Injection Simple Case": "Basic OS Command Injection",
    "Blind Os Command Injection with Output Redirection": "Blind OS Command Injection with Output Redirection",
    "CORS with Insecure Confidence Protocols": "CORS with Trusted Insecure Protocols",
    "Customize String for Php Gadget Chain Deserialization": "Custom String for a PHP Deserialization Gadget Chain",
    "Deserialization Php with a Pre-built Gadget Chain": "PHP Deserialization with a Prebuilt Gadget Chain",
    "Ruby Deserialization with Document Gadget": "Ruby Deserialization with a Documented Gadget",
    "Development of a Customised Gadgets Chain for Java Deserialization": "Developing a Custom Gadget Chain for Java Deserialization",
    "Modification of Serialised Data Types": "Changing Serialized Data Types",
    "Modification of Serialised Objects": "Editing Serialized Objects",
    "Operation via Application Functionalities": "Exploiting Application Functionality",
    "Injecting Arbitrary Objects in Php": "Injecting Arbitrary Objects in PHP",
    "Injection of Arbitrary Objects in Php": "Injecting Arbitrary Objects in PHP",
    "Php Deserialization with a Prebuilt Gadget Chain": "PHP Deserialization with a Prebuilt Gadget Chain",
    "XSS DOM via Web Messages Et URL JavaScript": "DOM XSS via Web Messages and a JavaScript URL",
    "Web Shell Par Condition De Course": "Web Shell via Race Condition",
    "Bypass SSRF via Redirection Ouverte": "SSRF Bypass via Open Redirect",
    "XXE Aveugle Exfiltration via DTD Externe": "Blind XXE Exfiltration via External DTD",
    "XXE to Play Files with External Entries": "XXE File Read via External Entities",
    "XXE to Achieve SSRF Attacks": "XXE to Perform SSRF Attacks",
    "Deceive the Cache with Delimiters in the Path": "Web Cache Deception with Path Delimiters",
    "To Deceive the Cache by Manipulation of Paths": "Web Cache Deception via Path Manipulation",
    "Cheating Cache via Original Server-side Normalization": "Web Cache Deception via Origin Server-Side Normalization",
    "Cheating Cache via Cache Server-side Normalization": "Web Cache Deception via Cache Server-Side Normalization",
    "Deceitful Cache with Exact Match Rules": "Web Cache Deception with Exact-Match Rules",
    "Circumvention of a Rate Limit via Race Condition": "Rate Limit Bypass via Race Condition",
    "Circumvention of a Limitation via Race Condition": "Limit Bypass via Race Condition",
    "List of the Oracle Database": "Oracle Database Enumeration",
    "Enumeration of Non-oracle Databases": "Non-Oracle Database Enumeration",
    "SQL Injection in Clause Where": "SQL Injection in the WHERE Clause",
    "Data Exfiltration via OOB String in SQL Injection": "SQL Injection Data Exfiltration via an OOB Channel",
    "Delay Blind SQL Injection Exfiltration": "Time-Based Blind SQL Injection Data Exfiltration",
    "Pollution of Parameters in a Server-side URL Rest": "Server-Side Parameter Pollution in a REST URL",
    "Discovered and Operated an API Endpoint Not Used": "Discovery and Exploitation of an Unused API Endpoint",
    "Using Documentation": "Exploiting an Endpoint Using Documentation",
    "Client Side Pollution Prototype via Browser Apis": "Client-Side Prototype Pollution via Browser APIs",
    "Customer Side Pollution Prototype via Defective Sanitation": "Client-Side Prototype Pollution via Flawed Sanitization",
    "Prototype Client Side Pollution in Third Party Libraries": "Client-Side Prototype Pollution in Third-Party Libraries",
    "XSS DOM via Client Side Pollution Prototype": "DOM XSS via Client-Side Prototype Pollution",
    "Reflection Free Detection of Changed Properties": "Reflection-Free Detection of Changed Properties",
    "Bypassing Filters for Server Side Pollution Prototype": "Bypassing Filters for Server-Side Prototype Pollution",
    "Privilege Escalation by Server Side Pollution Prototype": "Privilege Escalation via Server-Side Prototype Pollution",
    "Remote Code Execution via Server Side Pollution Prototype": "Remote Code Execution via Server-Side Prototype Pollution",
    "Client Side Desync": "Client-Side Desync",
    "Front End Security Bypass CL.TE": "Front-End Security Bypass via CL.TE",
    "Front End Security Bypass TE.CL": "Front-End Security Bypass via TE.CL",
    "Server Side Pause Based Smuggling": "Server-Side Pause-Based Request Smuggling",
    "Smuggling by Hiding the Te Header": "HTTP Request Smuggling by Hiding the TE Header",
    "Tail Poisoning Poisoning with H2.TE": "Queue Poisoning with H2.TE",
    "TE.CL Vulnerability Smuggling HTTP Request": "TE.CL HTTP Request Smuggling Vulnerability",
    "Web Cache Poisoning via HTTP HTTP Request Smuggling": "Web Cache Poisoning via HTTP Request Smuggling",
    "Parameter Pollution in a Server Side Rest URL": "Server-Side Parameter Pollution in a REST URL",
    "Server Side Parameter Pollution in Query String": "Server-Side Parameter Pollution in a Query String",
}

PHRASE_FIXES = [
    ("#### 2. Bypass Du WAF & Exfiltration", "#### 2. WAF Bypass and Exfiltration"),
    ("Payload final (Exfiltration via Collaborator) :", "Final payload (exfiltration via Collaborator):"),
    ("#### 3. Payload D'exfiltration", "#### 3. Exfiltration Payload"),
    ("#### 2. Payload D'exfiltration", "#### 2. Exfiltration Payload"),
    ("#### Modification Du Prix via PATCH", "#### Price Modification via PATCH"),
    ("#### Achat Du Produit", "#### Product Purchase"),
    ("#### Observation Du Fonctionnement Normal", "#### Normal Behavior Observation"),
    ("#### 5. Exploitation De L’API Interne", "#### 5. Internal API Exploitation"),
    ("On demande au LLM d’afficher des avis d’un produit (exemple) :", "Ask the LLM to display product reviews, for example:"),
    ("**Attaque par force brute du code MFA**", "**MFA Code Brute-Force Attack**"),
    ("### **Mise En Place Du Brute-force**", "### **Brute-Force Setup**"),
    ("### 2. Fonctionnement Du Cookie _stay-logged-in_", "### 2. How the _stay-logged-in_ Cookie Works"),
    ("1. **Encodage Base64 du tout**", "1. **Base64-encode the whole value**"),
    ("#### Exploitation Par Force Brute Du Code 2FA", "#### Brute-Forcing the 2FA Code"),
    ("#### 3. Soumission Du Formulaire", "#### 3. Form Submission"),
    ("**Observation du fonctionnement**", "**Behavior Observation**"),
    ("#### Contrainte Sur L’inscription", "#### Registration Constraint"),
    ("Construction du payload :", "Payload construction:"),
    ("* L’application valide l’adresse car elle se termine par `@ginandjuice.shop`", "* The application validates the address because it ends with `@ginandjuice.shop`"),
    ("#### Manipulation Des Blocs De Chiffrement", "#### Cipher Block Manipulation"),
    ("**Validation du compte**", "**Account Validation**"),
    ("**Ajustement du calcul final**", "**Final Calculation Adjustment**"),
    ("Envoi par lots (quantity = 99) :", "Batch submission (`quantity = 99`):"),
    ("**Composition finale du panier**", "**Final Cart Composition**"),
    ("On remplace l’injection HTML par un script JavaScript :", "Replace the HTML injection with a JavaScript payload:"),
    ("**Injection du payload malveillant**", "**Malicious Payload Injection**"),
    ("Sur l’Exploit Server :", "On the exploit server:"),
    ("**Observation du comportement**", "**Behavior Observation**"),
    ("1\\) Comportement du login", "1\\) Login behavior"),
    ("#### 1) Identification Du Point D’injection", "#### 1) Injection Point Identification"),
    ("**Injection par parameter cloaking**", "**Injection via Parameter Cloaking**"),
    ("#### Observation Du Cookie", "#### Cookie Observation"),
    ("#### Manipulation Du Cookie", "#### Cookie Manipulation"),
    ("On place un texte trompeur (« Click ») exactement au-dessus du bouton _Delete account_ :", "Place misleading text (\"Click\") exactly above the _Delete account_ button:"),
    ("#### Description Du Lab", "#### Lab Description"),
    ("#### Exploitation (lecture De /accountDetails Et Exfiltration)", "#### Exploitation: Reading `/accountDetails` and Exfiltration"),
    ("#### **Exploit Serveur D’exploit**", "#### **Exploit Server Payload**"),
    ("#### Observations Importantes (issues Des Essais)", "#### Important Observations from Testing"),
    ("On commence par tester une chaîne de gadgets Apache Commons :", "Start by testing an Apache Commons gadget chain:"),
    ("### 5) Chaîne (gadget Chain) Construite", "### 5) Built Gadget Chain"),
    ("**Construction du payload Ruby**", "**Ruby Payload Construction**"),
    ("Chaîne finale obtenue :", "Final chain obtained:"),
    ("**Construction du payload Java**", "**Java Payload Construction**"),
    ("**Exploitation de l’injection SQL**", "**SQL Injection Exploitation**"),
    ("Un payload fonctionnel utilise donc des chaînes telles que :", "A working payload therefore uses strings such as:"),
    ("#### Exploit Par Iframe (serveur D’exploit)", "#### Iframe Exploit on the Exploit Server"),
    ("#### Configuration Du Scan Burp", "#### Burp Scan Configuration"),
    ("#### Exploitation : Lecture De `/etc/passwd`", "#### Exploitation: Reading `/etc/passwd`"),
    ("**Exploitation du web shell**", "**Web Shell Exploitation**"),
    ("### 1) Reconnaissance Du Trafic GraphQL", "### 1) GraphQL Traffic Reconnaissance"),
    ("**Tests des routes GraphQL classiques**", "**Testing Common GraphQL Routes**"),
    ("**Test de manipulation du Host**", "**Host Header Manipulation Test**"),
    ("vemos que la pagina me lo interpreta igual el contenido de la pagina del host normal", "The page interprets the content the same way as the normal host page."),
    ("### Recherche De L’hôte Interne", "### Internal Host Discovery"),
    ("**Exploitation de l’injection NoSQL**", "**NoSQL Injection Exploitation**"),
    ("#### Confirmation Du Champ `passwordReset`", "#### Confirmation of the `passwordReset` Field"),
    ("**Modification du JWT**", "**JWT Modification**"),
    ("**Modification du payload**", "**Payload Modification**"),
    ("**Signature du token**", "**Token Signing**"),
    ("Contenu du JWK public :", "Public JWK content:"),
    ("#### Forge Du JWT Administrateur", "#### Forging the Administrator JWT"),
    ("**Enregistrement d’un client OAuth**", "**OAuth Client Registration**"),
    ("**Exploitation du jeton OAuth**", "**OAuth Token Exploitation**"),
    ("Au lieu d’utiliser `__proto__`, on passe par :", "Instead of using `__proto__`, use:"),
    ("Exemple de modification du prototype via un objet :", "Example prototype modification via an object:"),
]


def protect(text: str):
    protected = []

    def repl(match):
        protected.append(match.group(0))
        return f"@@PROTECT{len(protected)-1}@@"

    for pattern in PROTECT_PATTERNS:
        text = re.sub(pattern, repl, text)
    return text, protected


def unprotect(text: str, protected):
    for index, value in enumerate(protected):
        text = text.replace(f"@@PROTECT{index}@@", value)
    return text


def translate_line(line: str) -> str:
    if not LINE_HINT.search(line):
        return line
    stripped = line.strip()
    if not stripped or stripped.startswith("|") or stripped.startswith("{% embed"):
        return line
    leading = line[: len(line) - len(line.lstrip())]
    candidate, protected = protect(line.strip())
    translator = ES_EN if SPANISH_HINT.search(candidate) else FR_EN
    translated = translator.translate(candidate)
    translated = unprotect(translated, protected)
    translated = apply_glossary(translated)
    translated = translated.replace("D'exfiltration", "Exfiltration")
    translated = translated.replace("D’API", "API")
    return leading + translated


def fix_title_line(line: str) -> str:
    m = re.match(r"^(#+\s+)(.+)$", line)
    if not m:
        return line
    title = m.group(2).strip()
    fixed = TITLE_FIXES.get(title, title)
    fixed = apply_glossary(fixed, title=True)
    return m.group(1) + fixed


def fix_description(line: str) -> str:
    for old, new in TITLE_FIXES.items():
        line = line.replace(old + " notes for", new + " notes for")
    return apply_glossary(line, title=False)


def clean_text(text: str) -> str:
    for src, dst in PHRASE_FIXES:
        text = text.replace(src, dst)
    out = []
    in_code = False
    in_frontmatter = text.startswith("---\n")
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue
        fixed = fix_title_line(line)
        fixed = fix_description(fixed)
        fixed = translate_line(fixed)
        fixed = apply_glossary(fixed, title=fixed.lstrip().startswith("#"))
        out.append(fixed)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def main():
    for path in ROOT.rglob("*.md"):
        original = path.read_text(encoding="utf-8", errors="ignore")
        cleaned = clean_text(original)
        if cleaned != original:
            path.write_text(cleaned, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
