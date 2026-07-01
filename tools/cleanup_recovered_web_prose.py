from pathlib import Path
import re

REPLACEMENTS = [
    ("#### **1. Contexte**", "#### **1. Context**"),
    ("#### Contexte Du Lab", "#### Lab Context"),
    ("#### Contexte du Lab", "#### Lab Context"),
    ("#### Contexte Technique", "#### Technical Context"),
    ("#### Contexte", "#### Context"),
    ("### **Contexte Du Lab**", "### **Lab Context**"),
    ("**Contexte de l’authentification 2FA**", "**2FA Authentication Context**"),
    ("**Contexte de l'application**", "**Application Context**"),
    ("**Contexte de l’application**", "**Application Context**"),
    ("**Contexte du lab**", "**Lab Context**"),
    ("**Contexte**", "**Context**"),
    ("Contexte Initial", "Initial Context"),
    ("Contexte / Observations", "Context / Observations"),
    ("Cookie de session obtenu", "Session Cookie Obtained"),
    ("Cookie de session de", "Session cookie for"),
    ("il est possible d’enchaîner plusieurs commandes en utilisant un point-virgule :", "it is possible to chain multiple commands using a semicolon:"),
    ("Exemple :", "Example:"),
    ("On constate que :", "We observe that:"),
    ("On constate que", "We observe that"),
    ("le parser accepts", "the parser accepts"),
    ("`__proto__.clé`", "`__proto__.key`"),
    ("header **Refer**", "header **Referer**"),
    ("the header **Refer**", "the **Referer** header"),
    ("**Refer** pointing", "**Referer** pointing"),
    ("Control of access", "access control"),
    ("control of access", "access control"),
    ("a control of access", "access control"),
    ("Contouring the Referer Control", "Bypassing the Referer Check"),
    ("system controls", "system commands"),
    ("The purpose of the lab", "The goal of the lab"),
    ("The past value", "The passed value"),
    ("Accessing directly to:", "Accessing the following directly:"),
    ("requests **GET with a body (body)**", "**GET requests with a body**"),
]


def clean_text(text: str) -> str:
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
        for src, dst in REPLACEMENTS:
            line = line.replace(src, dst)
        line = re.sub(r"\bRefer\b", "Referer", line)
        line = re.sub(r"\bidentifiers\b", "credentials", line)
        line = re.sub(r"\bIdentifiers\b", "Credentials", line)
        out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def main():
    for path in Path("web").rglob("*.md"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        cleaned = clean_text(text)
        if cleaned != text:
            path.write_text(cleaned, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
