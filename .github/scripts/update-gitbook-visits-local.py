"""Update published visit stats without GitHub Actions or a local git commit."""

import argparse
import base64
import getpass
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request


REPOSITORY = "Jordanmacia/hacking-notes-en"
API = f"https://api.github.com/repos/{REPOSITORY}"
BLOCK = re.compile(r"<!-- gitbook-visits:start -->.*?<!-- gitbook-visits:end -->", re.S)
LEGACY_BLOCK = re.compile(
    r'<p align="center">(?:(?!</p>).)*Statistics(?:(?!</p>).)*visitors(?:(?!</p>).)*views(?:(?!</p>).)*</p>',
    re.S,
)


def github_request(path, credential, payload=None):
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {credential}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "GitBook-local-stats-update",
    }
    request = urllib.request.Request(API + path, headers=headers)
    if payload is not None:
        request.method = "PUT"
        request.data = json.dumps(payload).encode()
        request.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check GitHub access without publishing")
    parser.add_argument("--dry-run", action="store_true", help="Fetch stats without publishing")
    args = parser.parse_args()

    credential_result = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n",
        text=True,
        capture_output=True,
        timeout=30,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "Never"},
    )
    credentials = dict(
        line.split("=", 1) for line in credential_result.stdout.splitlines() if "=" in line
    )
    credential = credentials.get("password")
    if credential_result.returncode or not credential:
        raise RuntimeError("No hay una credencial local de GitHub disponible.")

    readme = github_request("/contents/README.md?ref=main", credential)
    original = base64.b64decode(readme["content"]).decode("utf-8")
    working_original = original
    if not BLOCK.search(original):
        # GitBook's editor can remove HTML comments during synchronization.
        if len(LEGACY_BLOCK.findall(original)) != 1:
            raise RuntimeError("README.md debe contener exactamente un bloque de estadisticas.")
        working_original = LEGACY_BLOCK.sub(
            lambda match: "<!-- gitbook-visits:start -->\n" + match.group() + "\n<!-- gitbook-visits:end -->",
            original,
        )
    if len(BLOCK.findall(working_original)) != 1:
        raise RuntimeError("README.md debe contener exactamente un bloque de estadisticas.")
    if args.check:
        print("GitHub accesible. Bloque de estadisticas encontrado. No se ha publicado nada.")
        return

    token = os.environ.get("GITBOOK_TOKEN") or getpass.getpass("Token de GitBook (entrada oculta): ")
    if not token.strip():
        raise RuntimeError("Falta el token de GitBook.")

    updater = Path(__file__).with_name("update-gitbook-visits.mjs")
    with tempfile.TemporaryDirectory(prefix="gitbook-visits-") as directory:
        temporary_readme = Path(directory) / "README.md"
        temporary_readme.write_bytes(working_original.encode("utf-8"))
        result = subprocess.run(
            ["node", str(updater)],
            env={
                **os.environ,
                "GITBOOK_TOKEN": token.strip(),
                "GITBOOK_ORG_ID": "65huRZJYKeDBQIB41sNm",
                "GITBOOK_SITE_ID": "site_VMULo",
                "GITBOOK_HOME_PATH": str(temporary_readme),
            },
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=120,
        )
        if result.returncode:
            # Avoid printing subprocess diagnostics that might contain credentials.
            raise RuntimeError("GitBook no ha devuelto estadisticas. Revisa el token y su acceso al sitio.")
        updated = temporary_readme.read_bytes().decode("utf-8")

    if len(BLOCK.findall(updated)) != 1 or BLOCK.sub("", working_original) != BLOCK.sub("", updated):
        raise RuntimeError("Cambio fuera del bloque de estadisticas; publicacion cancelada.")
    print(BLOCK.search(updated).group())
    if args.dry_run:
        print("Comprobacion terminada. No se ha publicado nada.")
        return
    if updated == original:
        print("Las estadisticas publicadas ya estan actualizadas.")
        return

    result = github_request(
        "/contents/README.md",
        credential,
        {
            "message": "Update GitBook visit stats",
            "branch": "main",
            "sha": readme["sha"],
            "content": base64.b64encode(updated.encode("utf-8")).decode("ascii"),
        },
    )
    published = github_request("/contents/README.md?ref=main", credential)
    if base64.b64decode(published["content"]).decode("utf-8") != updated:
        raise RuntimeError("El commit se ha creado, pero README.md ha cambiado de nuevo; revisa GitHub.")
    print("Estadisticas publicadas: " + result["commit"]["html_url"])


if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as error:
        print(f"GitHub ha rechazado la operacion (HTTP {error.code}). No se reintentara automaticamente.", file=sys.stderr)
        sys.exit(1)
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
