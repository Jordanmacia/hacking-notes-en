from pathlib import Path
from difflib import SequenceMatcher
import json
import re
import sys

from translate_web_argos import (
    apply_glossary,
    cleanup_prose,
    seo_frontmatter,
    should_translate,
    title_case,
    title_from_stem,
    translate_text,
    split_frontmatter,
    CACHE_PATH,
    cache,
)

ROOT = Path("web")
BACKUP = Path(r"C:\Users\jorda\Desktop\hacking-notes\hacking-notes-fr\web")

DIR_MAP = {
    "access-control": ["controle-dacces"],
    "api-testing": ["tests-dapi"],
    "tests-dapi": ["tests-dapi"],
    "attaques-llm-web": ["attaques-llm-web"],
    "llm-web-attacks": ["attaques-llm-web"],
    "authentication": ["authentication"],
    "business-logic": ["logique-metier"],
    "cache-disillusionment": ["desillusion-du-cache"],
    "web-cache-deception": ["desillusion-du-cache"],
    "cache-poisoning": ["empoisonnement-du-cache"],
    "clickjacking": ["clickjacking"],
    "command-injection": ["injection-de-commandes"],
    "cors": ["cors"],
    "csrf": ["csrf"],
    "deserialization": ["deserialisation"],
    "directory-traversal": ["traversee-de-repertoires"],
    "path-traversal": ["traversee-de-repertoires"],
    "dom": ["dom"],
    "essential-skills": ["competences-essentielles"],
    "file-upload": ["televersement-de-fichiers"],
    "uploading-files": ["televersement-de-fichiers"],
    "graphql": ["graphql"],
    "host-header": ["en-tete-host"],
    "information-disclosure": ["information-disclosure"],
    "injection-nosql": ["injection-nosql"],
    "injection-sql": ["injection-sql"],
    "sql-injection": ["injection-sql"],
    "jwt": ["jwt"],
    "oauth-authentication": ["oauth-authentication"],
    "pollution-de-prototype": ["pollution-de-prototype"],
    "prototype-pollution": ["pollution-de-prototype"],
    "query-smuggling": ["smuggling-de-requetes"],
    "request-smuggling": ["smuggling-de-requetes"],
    "race-conditions": ["race-conditions"],
    "ssrf": ["ssrf"],
    "ssti": ["ssti"],
    "websockets": ["websockets"],
    "xss": ["xss"],
    "xxe": ["xxe"],
}

MANUAL_OVERRIDES = {
    "web/access-control/insecure-direct-references-to-objects.md": "controle-dacces/references-directes-non-securisees-aux-objets.md",
    "web/access-control/password-filtering-via-parameter-controlled-id.md": "controle-dacces/filtration-du-mot-de-passe-via-un-id-controle-par-parametre.md",
    "web/access-control/unprotected-admin-functionality.md": "controle-dacces/fonctionnalite-dadministration-non-protegee.md",
    "web/attaques-llm-web/indirect-prompt-injection.md": "attaques-llm-web/injection-indirecte-de-prompts.md",
    "web/business-logic/failed-state-machine-workaround.md": "logique-metier/contournement-par-machine-a-etats-defaillante.md",
    "web/business-logic/inconsistent-management-of-exceptional-entries.md": "logique-metier/gestion-incoherente-des-entrees-exceptionnelles.md",
    "web/business-logic/insufficient-workflow-validation.md": "logique-metier/validation-insuffisante-du-flux-de-travail.md",
    "web/business-logic/low-isolation-on-a-dual-use-endpoint.md": "logique-metier/isolement-faible-sur-un-endpoint-a-double-usage.md",
    "web/business-logic/low-level-logic-failure.md": "logique-metier/echec-logique-de-bas-niveau.md",
    "web/business-logic/overconfidence-on-the-client-side.md": "logique-metier/confiance-excessive-cote-client.md",
    "web/business-logic/poorly-applied-business-rules.md": "logique-metier/regles-metier-mal-appliquees.md",
    "web/cache-poisoning/cache-poisoning-via-abnormal-get-request.md": "empoisonnement-du-cache/empoisonnement-du-cache-via-une-requete-get-anormale.md",
    "web/cache-poisoning/cache-poisoning-via-an-unindexed-query-string.md": "empoisonnement-du-cache/empoisonnement-du-cache-via-une-query-string-non-indexee.md",
    "web/cache-poisoning/cache-poisoning-via-unindexed-query-parameter.md": "empoisonnement-du-cache/empoisonnement-du-cache-via-un-parametre-de-requete-non-indexe.md",
    "web/cache-poisoning/cache-poisoning-with-multiple-headers.md": "empoisonnement-du-cache/empoisonnement-du-cache-avec-plusieurs-en-tetes.md",
    "web/cache-poisoning/internal-cache-poisoning.md": "empoisonnement-du-cache/empoisonnement-du-cache-interne.md",
    "web/cache-poisoning/targeted-cache-poisoning-via-an-unknown-header.md": "empoisonnement-du-cache/empoisonnement-de-cache-cible-via-un-header-inconnu.md",
    "web/command-injection/command-injection-simple-case.md": "injection-de-commandes/injection-de-commandes-cas-simple.md",
    "web/host-header/routing-based-ssrf.md": "en-tete-host/ssrf-base-sur-le-routage.md",
    "web/injection-sql/blind-sql-injection-by-delays-time-based.md": "injection-sql/injection-sql-aveugle-par-delais-time-based.md",
    "web/injection-sql/database-enumeration-oracle.md": "injection-sql/enumeration-de-la-base-de-donnees-oracle.md",
    "web/injection-sql/delay-blind-sql-injection-exfiltration.md": "injection-sql/injection-sql-aveugle-par-delai-exfiltration.md",
    "web/injection-sql/determining-the-number-of-columns-union-attack.md": "injection-sql/determination-du-nombre-de-colonnes-attaque-union.md",
    "web/pollution-de-prototype/privilege-escalation-by-server-side-pollution-prototype.md": "pollution-de-prototype/escalade-de-privileges-par-prototype-pollution-cote-serveur.md",
    "web/pollution-de-prototype/reflection-free-detection-of-changed-properties.md": "pollution-de-prototype/detection-sans-reflet-de-proprietes-modifiees.md",
    "web/query-smuggling/front-end-security-bypass-cl.te.md": "smuggling-de-requetes/contournement-de-securite-front-end-cl.te.md",
    "web/query-smuggling/server-side-pause-based-smuggling.md": "smuggling-de-requetes/smuggling-base-sur-les-pauses-cote-serveur.md",
    "web/query-smuggling/web-cache-deception-via-http-request-smuggling.md": "smuggling-de-requetes/deception-du-cache-web-via-request-smuggling.md",
    "web/query-smuggling/web-cache-poisoning-via-http-http-request-smuggling.md": "smuggling-de-requetes/empoisonnement-du-cache-web-via-http-request-smuggling.md",
}


def strip_frontmatter(text: str) -> str:
    return split_frontmatter(text)[1].strip()


def meaningful(text: str) -> str:
    body = strip_frontmatter(text)
    lines = []
    for line in body.splitlines():
        st = line.strip()
        if not st:
            continue
        if st.startswith("#"):
            continue
        if st.startswith("{% embed"):
            continue
        lines.append(st)
    return "\n".join(lines)


def heading_title(text: str, fallback_stem: str) -> str:
    body = strip_frontmatter(text)
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return title_from_stem(fallback_stem)


def norm(s: str) -> str:
    s = title_from_stem(s) if "-" in s or "_" in s else s
    s = apply_glossary(s, title=True).lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    s = re.sub(r"\b(the|a|an|of|by|with|via|in|on|to|and|or|for|from)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def translate_heading(line: str) -> str:
    m = re.match(r"^(#{1,6})\s+(.*)$", line)
    if not m:
        return line
    hashes, text = m.groups()
    lang = should_translate(text)
    if lang:
        text = translate_text(text, lang)
    return f"{hashes} {title_case(apply_glossary(cleanup_prose(text), title=True))}"


def translate_body_from_backup(source_body: str, target_title: str) -> str:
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

    first_h1_done = False
    for line in source_body.splitlines():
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
            if not first_h1_done:
                out.append(f"# {target_title}")
                first_h1_done = True
            else:
                out.append(translate_heading(line))
            continue
        if line.startswith("#"):
            flush()
            out.append(translate_heading(line))
            continue
        if not line.strip() or line.lstrip().startswith(("{%", "<figure", "<table", "<tr", "<td", "<thead", "<tbody", "</")):
            flush()
            out.append(line)
            continue
        paragraph.append(line)
    flush()
    if not first_h1_done:
        out.insert(0, f"# {target_title}")
    return cleanup_prose("\n".join(out).rstrip() + "\n")


def candidate_files(category: str) -> list[Path]:
    files = []
    for d in DIR_MAP.get(category, [category]):
        base = BACKUP / d
        if base.exists():
            files.extend(p for p in base.glob("*.md") if p.name != "README.md")
    return files


def find_match(target: Path) -> tuple[Path | None, float]:
    manual = MANUAL_OVERRIDES.get(target.as_posix())
    if manual:
        match = BACKUP / manual
        if match.exists() and meaningful(match.read_text(encoding="utf-8", errors="ignore")):
            return match, 1.0
    rel = target.relative_to(ROOT)
    category = rel.parts[0]
    target_text = target.read_text(encoding="utf-8", errors="ignore")
    target_title = heading_title(target_text, target.stem)
    target_norm = norm(target_title)

    # Prefer exact same slug in mapped backup directory when present.
    for d in DIR_MAP.get(category, [category]):
        exact = BACKUP / d / target.name
        if exact.exists() and meaningful(exact.read_text(encoding="utf-8", errors="ignore")):
            return exact, 1.0

    best = (None, 0.0)
    for cand in candidate_files(category):
        text = cand.read_text(encoding="utf-8", errors="ignore")
        if not meaningful(text):
            continue
        cand_title = heading_title(text, cand.stem)
        cand_norms = {norm(cand.stem), norm(cand_title)}
        for c_norm in cand_norms:
            score = SequenceMatcher(None, target_norm, c_norm).ratio()
            if score > best[1]:
                best = (cand, score)
    return best


def build_frontmatter(target: Path, title: str) -> str:
    old_fm, _ = split_frontmatter(target.read_text(encoding="utf-8", errors="ignore"))
    if old_fm:
        return old_fm + "\n"
    return seo_frontmatter("shield", f"{title} notes for PortSwigger Web Security Academy labs.")


def main() -> int:
    if not BACKUP.exists():
        print(f"Backup path not found: {BACKUP}", file=sys.stderr)
        return 1
    recovered = []
    skipped = []
    for target in ROOT.rglob("*.md"):
        if target.name == "README.md":
            continue
        force = target.as_posix() in MANUAL_OVERRIDES
        if meaningful(target.read_text(encoding="utf-8", errors="ignore")) and not force:
            continue
        match, score = find_match(target)
        if not match or score < 0.58:
            skipped.append((str(target), str(match) if match else "", score))
            continue
        source = match.read_text(encoding="utf-8", errors="ignore")
        _, source_body = split_frontmatter(source)
        target_title = heading_title(target.read_text(encoding="utf-8", errors="ignore"), target.stem)
        new_body = translate_body_from_backup(source_body, target_title)
        fm = build_frontmatter(target, target_title)
        target.write_text(fm + new_body, encoding="utf-8", newline="\n")
        recovered.append((str(target), str(match), score))

    CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"RECOVERED {len(recovered)}")
    for item in recovered:
        print(f"{item[0]} <= {item[1]} ({item[2]:.2f})")
    print(f"SKIPPED {len(skipped)}")
    for item in skipped:
        print(f"{item[0]} <= {item[1]} ({item[2]:.2f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
