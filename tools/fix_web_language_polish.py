from pathlib import Path


REPLACEMENTS = {
    "e-email address": "email address",
    "e-mail parser": "email parser",
    "e-mail to finalize": "email to finalize",
    "This mechanism allows to encode": "This mechanism allows encoding",
    "#### Blocage Initial": "#### Initial Block",
    "#### By-pass Technique": "#### Bypass Technique",
    "Principe :": "Principle:",
    "Payload minimal fonctionnel :": "Minimal working payload:",
    "Adresse de l’attaquant :": "Attacker address:",
    "#### Exemple D’exploitation Initiale": "#### Initial Exploitation Example",
    "### Automatisation De L’attaque (macro)": "### Attack Automation (macro)",
    "Validation of the command ( place order )": "Order validation (`place order`)",
    "since the `cart/order-confirmation` response": "from the `cart/order-confirmation` response",
    "URLscope": "URL scope",
    "queries": "requests",
    "competing request": "concurrent request",
    "Un compte valide est fourni :": "A valid account is provided:",
    "Exemple de test :": "Test example:",
    "Type d’attaque": "Attack type",
    "Exemple fonctionnel :": "Working example:",
    "### Exemple De Message `postMessage`": "### `postMessage` Message Example",
    "#### 2) Payloads Exemples (selon DBMS)": "#### 2) Example Payloads (depending on DBMS)",
    "> Exemple concret (cookie) :": "> Concrete example (cookie):",
    "Exemples fournis :": "Provided examples:",
    "### Exemples Concrets (cookie Complet)": "### Concrete Examples (full cookie)",
    "Supposons `BASE=abc123` et session": "Assume `BASE=abc123` and session",
    "#### Payloads Exemples (Oracle)": "#### Example Payloads (Oracle)",
    "**Exemples d'URL**": "**URL examples**",
    "#### **Exemple De Charge Utile Exploitant TE.CL**": "#### **Example Payload Exploiting TE.CL**",
    "#### Exemple De Payload": "#### Payload Example",
    "#### 2. Automatisation De L'extraction (Blind SQLi)": "#### 2. Extraction Automation (Blind SQLi)",
    "Exemple de charge utile smuggled :": "Example smuggled payload:",
    "**Test de filtrage**": "**Filtering test**",
    "#### Upload D’avatar": "#### Avatar Upload",
    "Point important : `desc` devient directement un **template Twig**, donc on peut viser une **SSTI**.": "Important point: `desc` directly becomes a **Twig template**, so it can be used to target **SSTI**.",
    "`lockFilePath()` construit :": "`lockFilePath()` builds:",
    "En revanche, en envoyant une charge chunked valide :": "However, when sending a valid chunked payload:",
    "Exemple complet :": "Full example:",
    "#### **Automatisation via Un Script JavaScript**": "#### **Automation via a JavaScript Script**",
    "Lorsqu’on tente de se connecter, l’application redirige vers une page OAuth :": "When attempting to log in, the application redirects to an OAuth page:",
    "Depuis **Target → Site map**, utilisation de **Discover content**.": "From **Target -> Site map**, use **Discover content**.",
    "#### Exemple": "#### Example",
    "En testant l’application, l’injection suivante :": "When testing the application, the following injection:",
    "1. Lancer **Scan for gadgets** depuis DOM Invader.": "1. Launch **Scan for gadgets** from DOM Invader.",
    "**Test initial (non fonctionnel)**": "**Initial test (not working)**",
    "**Vecteur alternatif fonctionnel**": "**Working alternative vector**",
    "Exemple **non valide**": "Invalid example",
    "Exemple valide :": "Valid example:",
    "### 4) Automatisation (approche Script)": "### 4) Automation (script approach)",
    "En fournissant l’ID suivant :": "By providing the following ID:",
    "#### 2) Lancer Depuis Repeater": "#### 2) Launch from Repeater",
    "Depuis Burp :": "From Burp:",
    "L’interface d’administration interne devient accessible.": "The internal administration interface becomes accessible.",
    "This lab does **no** de-erialization \"classic\" explicitly.": "This lab does **not** perform explicit classic deserialization.",
    "gadget chain custom": "custom gadget chain",
    "#### Play Files in `/cgi-bin/`": "#### Readable Files in `/cgi-bin/`",
    "we observe a **playability** on several files": "several files are **readable**",
    "`__sleep()` serialise": "`__sleep()` serializes",
    "`__toString()` makes `index`": "`__toString()` renders `index`",
    "a `__destruct()` destroyer": "a `__destruct()` destructor",
    "apply the load via": "trigger the load via",
    "UI-side message": "UI-side message",
    "IU-side message": "UI-side message",
    "Attempt to create an account with the email provided by the lab → reply**": "Attempt to create an account with the email provided by the lab -> response:",
    "#### Operating Analysis": "#### Exploitation Analysis",
    "First Track and Blocking": "First Attempt and Blocking",
    "Tentative de forcer une confirmation vide :": "Attempt to force an empty confirmation:",
    "#### Contouring Protection (alternative Interpretation)": "#### Bypassing Protection (alternative interpretation)",
    "Nouvelle tentative :": "New attempt:",
    "Observation Des Timings": "Timing Observation",
    "## Practical Summary": "## Practical Summary",
}


def main() -> None:
    changed = []
    for path in Path("web").rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        new = text
        for old, repl in REPLACEMENTS.items():
            new = new.replace(old, repl)
        if new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            changed.append(path.as_posix())

    print("UPDATED", len(changed))
    for item in changed:
        print(item)


if __name__ == "__main__":
    main()
