from pathlib import Path
import re

ROOT = Path("web")

TITLE_OVERRIDES = {
    "bypass-de-login-par-injection-sql": "SQL Injection Login Bypass",
    "identification-du-sgbd-et-de-sa-version-mysql-mssql-postgresql": "DBMS Version Detection (MySQL, MSSQL, PostgreSQL)",
    "identification-du-sgbd-et-de-sa-version-oracle": "Oracle DBMS Version Detection",
    "injection-sql-basee-sur-des-erreurs-visibles": "Error-Based SQL Injection",
    "injection-sql-aveugle-par-delai-exfiltration": "Time-Based Blind SQL Injection Data Exfiltration",
    "injection-sql-aveugle-par-delais-time-based": "Time-Based Blind SQL Injection",
    "injection-sql-aveugle-par-erreurs-conditionnelles": "Blind SQL Injection with Conditional Errors",
    "injection-sql-aveugle-interaction-out-of-band-oob": "Blind SQL Injection with Out-of-Band Interaction",
    "determination-du-nombre-de-colonnes-attaque-union": "UNION Attack Column Count Detection",
    "attaque-union-extraire-des-donnees-dautres-tables": "UNION Attack to Extract Data from Other Tables",
    "attaque-union-extraire-plusieurs-valeurs-dans-une-seule-colonne": "UNION Attack to Extract Multiple Values in One Column",
    "attaque-union-trouver-la-colonne-compatible-texte": "UNION Attack to Find a Text-Compatible Column",
    "contournement-des-filtres-avec-codage-xml-dans-les-injections-sql": "SQL Injection Filter Bypass with XML Encoding",
    "exfiltration-de-donnees-via-canal-oob-en-injection-sql": "SQL Injection Data Exfiltration via OOB Channel",
    "capture-de-mots-de-passe-via-xss": "Password Capture via XSS",
    "vol-de-cookies-via-xss": "Cookie Theft via XSS",
    "xss-pour-contourner-les-defenses-csrf": "XSS to Bypass CSRF Defenses",
    "xss-reflechi-dans-une-chaine-javascript-chevrons-html-encodes": "Reflected XSS in a JavaScript String with HTML-Encoded Angle Brackets",
    "xss-dom-dans-angularjs-chevrons-et-guillemets-encodes": "DOM XSS in AngularJS with Encoded Angle Brackets and Quotes",
    "xss-dans-une-chaine-js-chevrons-encodes-guillemets-doubles-encodes-et-apostrophe-echappee": "XSS in a JavaScript String with Encoded Angle Brackets, Encoded Double Quotes, and Escaped Apostrophe",
    "xss-avec-evenements-et-attributs-href-bloques": "XSS with Blocked Events and href Attributes",
    "evasion-du-sandbox-angularjs-avec-csp": "AngularJS Sandbox Escape with CSP",
    "evasion-du-sandbox-angularjs-sans-chaines": "AngularJS Sandbox Escape without Strings",
    "bypass-de-samesite-lax-via-rafraichissement-de-cookie": "SameSite Lax Bypass via Cookie Refresh",
    "bypass-samesite-strict-via-domaine-frere-sibling-domain": "SameSite Strict Bypass via Sibling Domain",
    "contournement-samesite-lax-via-override-de-methode": "SameSite Lax Bypass via Method Override",
    "csrf-avrc-jeton-duplique-dans-un-cookie-double-submit": "CSRF with Duplicated Token in a Double-Submit Cookie",
    "csrf-validation-du-header-referer-si-present": "CSRF with Referer Validation Only When Present",
    "csrf-validation-referer-vulnerable": "CSRF with Broken Referer Validation",
    "csrf-avec-jeton-lie-a-un-cookie-non-lie-a-la-session": "CSRF with Token Tied to a Cookie but not to the Session",
    "csrf-avec-jeton-non-lie-a-la-session": "CSRF with Token not Tied to the Session",
    "csrf-avec-validation-du-jeton-selon-la-methode-http": "CSRF with Token Validation Based on HTTP Method",
    "samesite-strict-contournement-via-redirection-cote-client": "SameSite Strict Bypass via Client-Side Redirect",
    "clickjacking-champs-de-formulaire-preremplis-via-parametre-durl": "Clickjacking with Prefilled Form Fields via URL Parameter",
    "clickjacking-en-plusieurs-etapes": "Multi-Step Clickjacking",
    "exploitation-clickjacking-pour-declencher-une-xss-dom": "Clickjacking to Trigger DOM XSS",
    "manipulation-des-cookies-via-dom": "DOM-Based Cookie Manipulation",
    "xss-par-clobbering-dom": "DOM Clobbering XSS",
    "bypass-des-filtres-html-par-clobbering-dom": "HTML Filter Bypass via DOM Clobbering",
    "redirection-ouverte-basee-sur-le-dom": "DOM-Based Open Redirect",
    "xxe-aveugle-entites-de-parametres-xml-oob": "Blind XXE with Out-of-Band XML Parameter Entities",
    "xinclude-lecture-de-fichiers": "File Reading with XInclude",
    "ssrf-de-base-contre-systeme-interne": "Basic SSRF Against an Internal System",
    "ssrf-basique-contre-le-serveur-local": "Basic SSRF Against the Local Server",
    "ssrf-a-laveugle-avec-detection-out-of-band": "Blind SSRF with Out-of-Band Detection",
    "ssrf-avec-filtrage-base-sur-une-liste-blanche": "SSRF with Whitelist-Based Filtering",
    "ssrf-avec-filtre-base-sur-une-blacklist": "SSRF with Blacklist-Based Filtering",
    "ssrf-aveugle-exploite-via-shellshock": "Blind SSRF Exploited via Shellshock",
    "smuggling-http-2-par-injection-crlf": "HTTP/2 Request Smuggling via CRLF Injection",
    "splitting-http-2-par-injection-crlf": "HTTP/2 Request Splitting via CRLF Injection",
    "ssti-basique-en-contexte-de-code-python": "Basic SSTI in a Python Code Context",
    "ssti-utilisant-la-documentation-du-moteur-java": "SSTI Using Java Template Engine Documentation",
    "ssti-avec-exploit-personnalise": "SSTI with a Custom Exploit",
    "logique-de-2fa-cassee": "Broken 2FA Logic",
    "cracking-offline-de-mots-de-passe": "Offline Password Cracking",
    "empoisonnement-du-reset-de-mot-de-passe-via-un-middleware": "Password Reset Poisoning via Middleware",
    "force-brute-du-mot-de-passe-via-la-fonctionnalite-de-changement-de-mot-de-passe": "Password Brute Force via Password Change Functionality",
    "protection-cassee-plusieurs-identifiants-par-requete": "Broken Brute-Force Protection with Multiple Credentials per Request",
    "2fa-bypass-par-attaque-de-force-brute": "2FA Bypass via Brute Force",
    "manipulation-de-messages-websocket": "WebSocket Message Manipulation",
    "detournement-de-websocket-inter-sites": "Cross-Site WebSocket Hijacking",
    "manipulation-du-handshake-websocket": "WebSocket Handshake Manipulation",
    "divulgation-du-code-source-via-des-fichiers-de-sauvegarde": "Source Code Disclosure via Backup Files",
    "contournement-de-login-via-le-flux-implicite-oauth": "OAuth Login Bypass via Implicit Flow",
    "ssrf-via-lenregistrement-dynamique-de-client-openid": "SSRF via OpenID Dynamic Client Registration",
    "forcage-de-liaison-entre-profils-oauth": "Forced OAuth Profile Linking",
    "detournement-de-compte-oauth-via-redirect_uri": "OAuth Account Hijacking via redirect_uri",
    "vol-de-jeton-oauth-via-une-redirection-ouverte": "OAuth Token Theft via Open Redirect",
    "vol-de-jeton-dacces-oauth-via-une-page-proxy": "OAuth Access Token Theft via Proxy Page",
    "pollution-de-prototype": "Prototype Pollution",
    "acces-a-des-posts-graphql-prives": "Access to Private GraphQL Posts",
    "exposition-accidentelle-de-champs-prives": "Accidental Exposure of Private GraphQL Fields",
    "contournement-de-la-protection-anti-brute-force-en-graphql": "GraphQL Anti-Brute-Force Protection Bypass",
    "exploitation-de-mass-assignment": "Mass Assignment Exploitation",
    "controle-dacces-base-sur-len-tete-referer": "Access Control Based on the Referer Header",
    "fonctionnalite-dadministration-non-protegee": "Unprotected Admin Functionality",
    "references-directes-non-securisees-aux-objets": "Insecure Direct Object References",
    "role-utilisateur-controle-par-un-parametre": "User Role Controlled by a Parameter",
    "fonctionnalite-dadministration-avec-url-imprevisible": "Admin Functionality with Unpredictable URL",
    "id-utilisateur-controle-par-parametre": "User ID Controlled by Parameter",
    "id-utilisateur-controle-par-parametre-guid-imprevisible": "User ID Controlled by Unpredictable GUID Parameter",
    "contournement-par-machine-a-etats-defaillante": "Bypass via Flawed State Machine",
    "contournement-des-controles-dacces-par-parsing-incoherent-des-adresses-e-mail": "Bypassing Access Controls via Inconsistent Email Address Parsing",
    "confiance-excessive-cote-client": "Excessive Trust in Client-Side Controls",
    "controles-de-securite-incoherents": "Inconsistent Security Controls",
    "echec-logique-de-bas-niveau": "Low-Level Logic Failure",
    "gestion-incoherente-des-entrees-exceptionnelles": "Inconsistent Handling of Exceptional Input",
    "isolement-faible-sur-un-endpoint-a-double-usage": "Weak Isolation on a Dual-Use Endpoint",
    "regles-metier-mal-appliquees": "Poorly Applied Business Rules",
    "validation-insuffisante-du-flux-de-travail": "Insufficient Workflow Validation",
    "bypass-par-double-decodage-durl": "Path Traversal Bypass via Double URL Decoding",
    "bypass-avec-octet-nul-et-validation-dextension": "Path Traversal Bypass with Null Byte and Extension Validation",
    "file-path-traversal-sequences-de-traversal-supprimees-sans-traitement-recursif": "Path Traversal Sequences Stripped without Recursive Processing",
    "path-traversal-cas-simple": "Basic Path Traversal",
    "path-traversal-avec-contournement-absolu-lorsque-les-sequences-sont-bloquees": "Path Traversal with Absolute Path Bypass When Sequences Are Blocked",
    "validation-du-debut-du-chemin-traversee-de-repertoires": "Path Traversal with Start-of-Path Validation",
    "dom-xss-via-un-vecteur-alternatif-de-prototype-pollution": "DOM XSS via an Alternative Prototype Pollution Vector",
    "prototype-pollution-cote-client-dans-des-bibliotheques-tierces": "Client-Side Prototype Pollution in Third-Party Libraries",
    "prototype-pollution-cote-client-via-les-apis-du-navigateur": "Client-Side Prototype Pollution via Browser APIs",
    "xss-dom-via-prototype-pollution-cote-client": "DOM XSS via Client-Side Prototype Pollution",
    "bypass-des-controles-dacces-via-le-tunneling-http-2": "Access Control Bypass via HTTP/2 Tunneling",
    "deception-du-cache-web-via-request-smuggling": "Web Cache Deception via HTTP Request Smuggling",
    "empoisonnement-du-cache-web-via-http-request-smuggling": "Web Cache Poisoning via HTTP Request Smuggling",
    "exploiter-un-smuggling-http-pour-livrer-un-xss-reflechi": "HTTP Request Smuggling to Deliver Reflected XSS",
    "smuggling-en-masquant-len-tete-te": "HTTP Request Smuggling by Hiding the TE Header",
    "smuggling-http-2-par-injection-crlf": "HTTP/2 Request Smuggling via CRLF Injection",
    "vulnerabilite-basique-cl.te": "Basic CL.TE Vulnerability",
    "vulnerabilite-te.cl-smuggling-http-request": "TE.CL HTTP Request Smuggling Vulnerability",
    "race-condition-en-construction-partielle": "Partial Construction Race Condition",
    "race-condition-sur-un-endpoint-unique": "Single-Endpoint Race Condition",
    "race-conditions-depassant-les-limites": "Race Conditions that Bypass Limits",
    "cors-origine-null-consideree-comme-fiable": "CORS Null Origin Trusted",
    "bypass-simple-dune-authentification-a-deux-facteurs-2fa": "Simple 2FA Bypass",
    "protection-brisee-blocage-base-sur-ladresse-ip": "Broken Brute-Force Protection with IP-Based Blocking",
    "enumeration-de-nom-dutilisateur-par-verrouillage-de-compte": "Username Enumeration via Account Lockout",
    "enumeration-de-noms-dutilisateur-via-reponses-subtilement-differentes": "Username Enumeration via Subtly Different Responses",
    "enumeration-dutilisateurs-via-des-reponses-differentes": "Username Enumeration via Different Responses",
    "enumeration-dutilisateurs-par-temps-de-reponse": "Username Enumeration via Response Timing",
    "decouverte-dun-endpoint-graphql-cache": "GraphQL Cached Endpoint Discovery",
    "exploitation-csrf-via-graphql": "CSRF Exploitation via GraphQL",
    "contournement-dauthentification-jwt-par-confusion-dalgorithme-cle-publique-non-exposee": "JWT Authentication Bypass via Algorithm Confusion without Exposed Public Key",
    "bypass-dauthentification-jwt-via-path-traversal-dans-kid": "JWT Authentication Bypass via kid Path Traversal",
    "bypass-de-lauthentification-jwt-par-confusion-dalgorithme": "JWT Authentication Bypass via Algorithm Confusion",
    "bypass-de-lauthentification-jwt-par-injection-de-jwk": "JWT Authentication Bypass via JWK Injection",
    "bypass-de-lauthentification-jwt-par-injection-du-parametre-jku": "JWT Authentication Bypass via JKU Parameter Injection",
    "bypass-de-lauthentification-jwt-par-verification-de-signature-defectueuse": "JWT Authentication Bypass via Flawed Signature Verification",
    "bypass-de-lauthentification-jwt-avec-une-cle-faible": "JWT Authentication Bypass with a Weak Key",
    "contournement-de-lauthentification-par-divulgation-dinformations": "Authentication Bypass via Information Disclosure",
    "divulgation-dinformations-dans-les-messages-derreur": "Information Disclosure in Error Messages",
    "divulgation-dinformations-sur-une-page-de-debogage": "Information Disclosure on a Debug Page",
    "divulgation-dinformations-via-lhistorique-du-controle-de-versions": "Information Disclosure via Version Control History",
    "contournement-de-filtres-pour-la-prototype-pollution-cote-serveur": "Server-Side Prototype Pollution Filter Bypass",
    "escalade-de-privileges-par-prototype-pollution-cote-serveur": "Privilege Escalation via Server-Side Prototype Pollution",
    "prototype-pollution-cote-client-via-sanitisation-defectueuse": "Client-Side Prototype Pollution via Flawed Sanitization",
    "bypass-de-la-securite-du-front-end-te.cl": "Front-End Security Bypass via TE.CL",
    "contournement-de-securite-front-end-cl.te": "Front-End Security Bypass via CL.TE",
    "confirmation-dune-vulnerabilite-cl.te-par-reponses-differentielles": "CL.TE Vulnerability Confirmation via Differential Responses",
    "confirmation-dune-vulnerabilite-te.cl-par-reponses-differentiellescls": "TE.CL Vulnerability Confirmation via Differential Responses",
    "desynchronisation-cote-client-client-side-desync": "Client-Side Desync",
    "empoisonnement-queue-poisoning-avec-h2.te": "Queue Poisoning with H2.TE",
    "smuggling-base-sur-les-pauses-cote-serveur": "Server-Side Pause-Based Request Smuggling",
    "smuggling-h2.cl": "H2.CL Request Smuggling",
    "smuggling-via-cl.0": "CL.0 Request Smuggling",
    "web-cache-poisoning-via-http-2-request-tunnelling": "Web Cache Poisoning via HTTP/2 Request Tunnelling",
    "injection-de-template-cote-serveur-basique-ruby": "Basic Ruby Server-Side Template Injection",
    "ssti-dans-un-langage-inconnu-avec-un-exploit-documente-node": "SSTI in an Unknown Language with a Documented Node.js Exploit",
    "ssti-avec-filtrage-dinformations-via-des-objets-utilisateur-python": "SSTI Information Disclosure via Python User Objects",
    "xss-dom-dans-lattribut-href-avec-jquery-et-location.search": "DOM XSS in an href Attribute with jQuery and location.search",
    "xss-dom-avec-innerhtml-et-location.search": "DOM XSS with innerHTML and location.search",
    "xss-dom-avec-jquery-et-evenement-hashchange": "DOM XSS with jQuery and hashchange",
    "xss-dans-une-url-javascript-avec-caracteres-limites": "XSS in a JavaScript URL with Limited Characters",
    "xss-reflechi-balises-svg-autorisees": "Reflected XSS with Allowed SVG Tags",
    "xss-stocke-contexte-html-sans-encodage": "Stored XSS in HTML Context without Encoding",
    "xss-stocke-dans-href-dune-ancre-avec-guillemets-encodes": "Stored XSS in an Anchor href with Encoded Quotes",
    "xss-stocke-dans-onclick-avec-encodage-complet": "Stored XSS in onclick with Full Encoding",
}

CATEGORY_OVERRIDES = {
    "pollution-de-prototype": "Prototype Pollution",
}

TEXT_REPLACEMENTS = [
    ("# CORS Origine Null Consideree Comme Fiable", "# CORS Null Origin Trusted"),
    ("CORS Origine Null Consideree Comme Fiable notes", "CORS Null Origin Trusted notes"),
    ("### HtStealing OAuth Access Tokens via an Open Redirect", "### Stealing OAuth Access Tokens via an Open Redirect"),
    ("# Vol De Jeton OAuth via Une Redirection Ouverte", "# OAuth Token Theft via Open Redirect"),
    ("Vol De Jeton OAuth via Une Redirection Ouverte notes", "OAuth Token Theft via Open Redirect notes"),
    ("# Race Condition Sur Un Endpoint Unique", "# Single-Endpoint Race Condition"),
    ("Race Condition Sur Un Endpoint Unique notes", "Single-Endpoint Race Condition notes"),
    ("### Contexte Du Lab", "### Lab Context"),
    ("### Observation Du Flux “normal” (changement D’e-mail)", "### Normal Email Change Flow"),
    ("### Test in Gust (without Running)", "### Baseline Test without Racing"),
    ("Nouvelle adresse :", "New address:"),
    ("**Objectif du laboratoire**", "**Lab objective**"),
    ("Objectif du laboratoire :", "Lab objective:"),
    ("Objectif :", "Objective:"),
    ("Identifiants :", "Credentials:"),
    ("Construction de l’URL malveillante OAuth", "Malicious OAuth URL Construction"),
    ("Contour of `redirect_uri` validation", "`redirect_uri` Validation Bypass"),
    ("The OAuth service refuses a totally external `redirect_uri`, but accepts an internal URL modified with a **-crossed path**.", "The OAuth service rejects a fully external `redirect_uri`, but accepts an internal URL modified with path traversal."),
    ("It is therefore necessary to use JavaScript on the customer side to capture the token.", "JavaScript on the client side is required to capture the token."),
    ("The fragment from URLn is **never sent to the server** during an HTTP query.", "The URL fragment is **never sent to the server** during an HTTP request."),
    ("When you send the `Origin: jord4n.pro` header, you can't see **not** the reflected domain.", "When the `Origin: jord4n.pro` header is sent, the domain is not reflected."),
    ("Force the sending of a query", "Force a request"),
    ("the answer accepts", "the response accepts"),
    ("Operate a vulnerable CORS configuration", "Exploit a vulnerable CORS configuration"),
    ("** race condition**", "**race condition**"),
    ("** standing invitation**", "**pending invitation**"),
    ("** has not yet created an account**", "**has not yet created an account**"),
    ("** admin rights**", "**admin rights**"),
    ("Access **Administration sign**.", "Access the **Admin panel**."),
    ("Identifiers provided:", "Provided credentials:"),
    ("requests 的change emails", "email change requests"),
    ("The other party with a controlled address:", "Another part with a controlled address:"),
    ("treatment in two phases**", "processing in two phases**"),
    ("The browser is well redirected", "The browser is redirected"),
    ("**Segment problem (`#`) **", "**Fragment problem (`#`)**"),
    ("* The backstick character (`` ` ``) délimite le template literal ; la page échappe la backtick fournie par l'utilisateur (ex: \\`\\`\\` or Unicode equivalent), preventing a simple output.", "* The backtick character (`` ` ``) delimits the template literal; the page escapes the user-supplied backtick (for example, using Unicode escaping), preventing a simple breakout."),
]


def title_for_path(path: str) -> str | None:
    p = Path(path)
    stem = p.stem
    if stem == "README":
        return CATEGORY_OVERRIDES.get(p.parent.name)
    return TITLE_OVERRIDES.get(stem)


def replace_outside_code(text: str) -> str:
    out = []
    in_code = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue
        for a, b in TEXT_REPLACEMENTS:
            line = line.replace(a, b)
        out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def patch_file_titles(path: Path) -> None:
    title = TITLE_OVERRIDES.get(path.stem)
    if not title:
        return
    text = path.read_text(encoding="utf-8", errors="ignore")
    text = re.sub(r"description: >-\n  .*? notes for PortSwigger", f"description: >-\n  {title} notes for PortSwigger", text, count=1, flags=re.S)
    text = re.sub(r"^# .*$", f"# {title}", text, count=1, flags=re.M)
    path.write_text(text, encoding="utf-8", newline="\n")


def patch_readme_tables(path: Path) -> None:
    text = path.read_text(encoding="utf-8", errors="ignore")

    def repl(match):
        href = match.group(1)
        title = title_for_path(href)
        if not title:
            return match.group(0)
        return f'<a href="{href}">{title}</a>'

    new = re.sub(r'<a href="([^"]+\.md)">[^<]+</a>', repl, text)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")


def patch_summary() -> None:
    path = Path("SUMMARY.md")
    text = path.read_text(encoding="utf-8", errors="ignore")

    def repl(match):
        label, href = match.group(1), match.group(2)
        if not href.startswith("web/"):
            return match.group(0)
        title = title_for_path(href)
        if not title:
            return match.group(0)
        return f"[{title}]({href})"

    new = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, text)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")


def main():
    for path in ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        cleaned = replace_outside_code(text)
        if cleaned != text:
            path.write_text(cleaned, encoding="utf-8", newline="\n")
        patch_file_titles(path)
    for path in ROOT.glob("*/README.md"):
        patch_readme_tables(path)
    patch_summary()


if __name__ == "__main__":
    main()
