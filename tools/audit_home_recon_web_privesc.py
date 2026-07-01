from __future__ import annotations

import re
import urllib.parse
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except Exception:  # pragma: no cover
    yaml = None


ROOT = Path(__file__).resolve().parents[1]
TARGETS = [ROOT / "README.md", ROOT / "reconnaissance", ROOT / "web", ROOT / "privesc"]

FRENCH_SPANISH_PATTERNS = [
    r"\b(contournement|controle|contrôle|dacces|daccès|donnees|données|mot[s]?-de-passe|mots de passe)\b",
    r"\b(entete|en-tete|en-tête|requete|requête|aveugle|fuite|lecture|fichiers|televersement)\b",
    r"\b(reutilisation|réutilisation|vulnerabilite|vulnérabilité|exploitation-du|attaque-union)\b",
    r"\b(utilisateur|utilisateurs|parametre|paramètre|reinitialisation|réinitialisation)\b",
    r"\b(cote|côté|serveur|client|chaine|chaîne|chiffrement|sortie|delai|délai)\b",
    r"\b(avec|sans|dans|pour|par|via|des|une|sur|non|basee|basée|basique)\b",
    r"\b(contraseña|privilegios|enumeracion|explotacion|vulnerabilidad|contenido|pagina)\b",
]
LANG_RE = re.compile("|".join(FRENCH_SPANISH_PATTERNS), re.I)


def target_files() -> list[Path]:
    files: list[Path] = []
    for target in TARGETS:
        if target.is_file():
            files.append(target)
        elif target.is_dir():
            files.extend(p for p in target.rglob("*.md") if ".git" not in p.parts)
    return sorted(files)


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`]*`", "", text)
    return text


def frontmatter(text: str) -> tuple[dict | None, str | None]:
    if not text.startswith("---\n"):
        return None, None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, "unclosed"
    raw = text[4:end]
    if yaml is None:
        return {}, None
    try:
        return yaml.safe_load(raw) or {}, None
    except Exception as exc:
        return None, str(exc)


def links_in(text: str) -> list[str]:
    no_code = strip_code(text)
    return re.findall(r"\[[^\]]*]\(([^)]+)\)", no_code) + re.findall(
        r"<a\s+[^>]*href=[\"']([^\"']+)[\"']", no_code, flags=re.I
    )


def resolve_link(owner: Path, href: str) -> bool:
    raw = href.strip()
    if not raw or raw.startswith("#") or raw.startswith("{"):
        return True
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", raw):
        return True
    target = raw[1:-1] if raw.startswith("<") and raw.endswith(">") else raw
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target:
        return True
    decoded = urllib.parse.unquote(target)
    cand = (ROOT / decoded.lstrip("/")) if decoded.startswith("/") else (owner.parent / decoded)
    return cand.exists() or (cand / "README.md").exists()


def h1(text: str) -> str:
    match = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    return match.group(1).strip() if match else ""


def visible_language_hits(path: Path, text: str) -> list[str]:
    body = strip_code(text)
    hits = []
    for line_no, line in enumerate(body.splitlines(), 1):
        if not line.strip():
            continue
        if line.lstrip().startswith("<figure") or "data-card-target" in line:
            continue
        if LANG_RE.search(line):
            hits.append(f"{path.relative_to(ROOT).as_posix()}:{line_no}:{line.strip()[:180]}")
            if len(hits) >= 5:
                break
    return hits


def main() -> None:
    files = target_files()
    by_area = defaultdict(int)
    no_frontmatter = []
    bad_frontmatter = []
    no_h1 = []
    empty = []
    unbalanced_fences = []
    broken_links = []
    suspect_paths = []
    suspect_titles = []
    suspect_content = []
    duplicate_slugs = defaultdict(list)
    descriptions_missing = []

    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        area = rel.split("/", 1)[0] if "/" in rel else "home"
        by_area[area] += 1
        text = path.read_text(encoding="utf-8", errors="ignore")
        if len(text.strip()) < 40:
            empty.append(rel)
        fm, fm_error = frontmatter(text)
        if fm_error:
            bad_frontmatter.append(f"{rel}: {fm_error}")
        if fm is None and path.name == "README.md":
            no_frontmatter.append(rel)
        if isinstance(fm, dict) and not fm.get("description"):
            descriptions_missing.append(rel)
        title = h1(text)
        if not title:
            no_h1.append(rel)
        elif LANG_RE.search(title):
            suspect_titles.append(f"{rel}: {title}")
        if text.count("```") % 2:
            unbalanced_fences.append(rel)
        for href in links_in(text):
            if not resolve_link(path, href):
                broken_links.append(f"{rel} -> {href}")
        if LANG_RE.search(rel):
            suspect_paths.append(rel)
        suspect_content.extend(visible_language_hits(path, text))
        if rel.startswith("web/") and path.name != "README.md":
            normalized = re.sub(
                r"\b(contournement|controle|dacces|donnees|mots?-de-passe|mot-de-passe|utilisateur|parametre|requete|aveugle|avec|sans|dans|pour|par|sur|du|de|des|une|un|le|la|les|dun|dune|base|basee|vulnerabilite|exploitation|attaque|injection|cache|csrf|xss|xxe)\b",
                "",
                path.stem,
                flags=re.I,
            )
            normalized = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")
            duplicate_slugs[(path.parent.relative_to(ROOT).as_posix(), normalized)].append(rel)

    dupes = []
    for (_folder, key), group in duplicate_slugs.items():
        if key and len(group) > 1:
            dupes.append(group)

    print("AUDIT_SCOPE")
    print(f"files_total={len(files)}")
    for area, count in sorted(by_area.items()):
        print(f"{area}={count}")
    print("\nSTRUCTURE")
    print(f"empty_pages={len(empty)}")
    print(f"missing_h1={len(no_h1)}")
    print(f"bad_frontmatter={len(bad_frontmatter)}")
    print(f"missing_description={len(descriptions_missing)}")
    print(f"unbalanced_fences={len(unbalanced_fences)}")
    print(f"broken_links={len(broken_links)}")
    print("\nLANGUAGE")
    print(f"suspect_paths={len(suspect_paths)}")
    print(f"suspect_titles={len(suspect_titles)}")
    print(f"suspect_content_samples={len(suspect_content)}")
    print(f"possible_web_duplicate_groups={len(dupes)}")
    for label, values, limit in [
        ("BROKEN_LINK", broken_links, 30),
        ("SUSPECT_PATH", suspect_paths, 80),
        ("SUSPECT_TITLE", suspect_titles, 60),
        ("SUSPECT_CONTENT", suspect_content, 80),
        ("DUPLICATE_GROUP", [" | ".join(g) for g in dupes], 50),
    ]:
        if values:
            print(f"\n{label}")
            for item in values[:limit]:
                print(item)


if __name__ == "__main__":
    main()
