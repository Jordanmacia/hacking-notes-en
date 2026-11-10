"""Validate APIs, deploy a disabled Worker, add secrets, and activate the daily cron."""
import getpass
import json
import os
import re
from pathlib import Path
import subprocess
import sys


def status(stage, **details):
    directory = Path(__file__).parent / ".wrangler"
    directory.mkdir(exist_ok=True)
    path = directory / "setup-status.json"
    if stage == "failed":
        try:
            previous = json.loads(path.read_text())
            if previous.get("pid") == os.getpid():
                details = {key: previous[key] for key in ("code", "diagnostic") if key in previous}
        except (OSError, ValueError):
            pass
    path.write_text(json.dumps({"stage": stage, "pid": os.getpid(), **details}))


def run(command, **kwargs):
    subprocess.run(command, check=True, cwd=Path(__file__).parent, **kwargs)


def main():
    if not sys.stdin.isatty():
        raise RuntimeError("Ejecuta este instalador en una terminal interactiva.")
    runtime = subprocess.run(["node", "--version"], capture_output=True, text=True, check=True).stdout.strip()
    if not re.fullmatch(r"v\d+\.\d+\.\d+", runtime) or int(runtime[1:].split(".")[0]) < 22:
        raise RuntimeError("Este instalador necesita Node.js 22 o posterior; no introduzcas tokens en esta ventana.")
    print("Node.js:", runtime)
    print("Usa un token fine-grained de GitHub limitado a hacking-notes-en (Contents: Read and write).")
    print("Los tokens se leen con entrada oculta; no se guardan en archivos locales.")
    status("waiting-for-tokens")
    github = getpass.getpass("Token de GitHub: ").strip()
    gitbook = getpass.getpass("Token de GitBook: ").strip()
    if not github or not gitbook:
        raise RuntimeError("Faltan tokens; no se ha desplegado nada.")
    while True:
        api_env = {**os.environ, "GITHUB_TOKEN": github, "GITBOOK_TOKEN": gitbook}
        print("Comprobando las dos APIs sin publicar cambios...")
        status("checking-apis")
        result = subprocess.run(["node", "verify.mjs"], env=api_env, timeout=180,
                                cwd=Path(__file__).parent, capture_output=True, text=True)
        if result.returncode == 0:
            print("GitHub y GitBook comprobados correctamente.")
            break
        try:
            diagnostic = json.loads(result.stderr.strip())
        except (ValueError, TypeError):
            diagnostic = {}
        safe = {}
        for key in ("code", "diagnostic"):
            value = diagnostic.get(key, "UNAVAILABLE")
            safe[key] = value if isinstance(value, str) and re.fullmatch(r"[A-Z][A-Z0-9_]{0,99}", value) else "UNAVAILABLE"
        status("preflight-failed", **safe)
        print("Comprobacion detenida:", safe["code"], "-", safe["diagnostic"])
        if safe["code"] == "INVALID_GITHUB_TOKEN_FORMAT":
            print("Pega solo el valor completo que empieza por github_pat_, sin comillas, nombre ni puntos suspensivos.")
        print("Los tokens siguen solo en memoria; no se ha activado ni publicado nada.")
        choice = input("[Enter/r] Reintentar sin volver a pegarlos; [c] cambiar tokens; [s] salir: ").strip().lower() or "r"
        if choice == "c":
            github = getpass.getpass("Token de GitHub: ").strip()
            gitbook = getpass.getpass("Token de GitBook: ").strip()
        elif choice != "r":
            raise RuntimeError("Instalacion cancelada; actualizaciones sin activar.")
    print("Desplegando con las actualizaciones desactivadas...")
    status("deploying-disabled")
    run(["npm", "exec", "--", "wrangler", "deploy", "--var", "UPDATES_ENABLED:false"])
    print("Guardando los secretos en Cloudflare...")
    status("uploading-secrets")
    run(["npm", "exec", "--", "wrangler", "secret", "bulk"],
        input=json.dumps({"GITHUB_TOKEN": github, "GITBOOK_TOKEN": gitbook}), text=True)
    print("Activando la actualizacion diaria a las 00:00 de Espana peninsular (Europe/Madrid)...")
    status("activating-cron")
    run(["npm", "exec", "--", "wrangler", "deploy"])
    print("Publicando la primera actualizacion desde esta terminal...")
    status("publishing-first-update")
    run(["node", "verify.mjs", "--publish"], env=api_env, timeout=180)
    print("Instalacion terminada. Revisa la primera ejecucion programada en Cloudflare > Observability.")
    status("complete")


if __name__ == "__main__":
    exit_code = 0
    try:
        main()
    except (RuntimeError, OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
        # Do not print exceptions containing command input or API diagnostics.
        if isinstance(error, RuntimeError):
            print(str(error), file=sys.stderr)
        else:
            print("Instalacion interrumpida. Revisa el ultimo paso; no se imprimiran credenciales.", file=sys.stderr)
        status("failed")
        exit_code = 1
    except KeyboardInterrupt:
        print("\nInstalacion cancelada.", file=sys.stderr)
        status("cancelled")
        exit_code = 130
    if "--keep-open" in sys.argv and sys.stdin.isatty():
        try:
            input("Pulsa Enter para cerrar esta ventana.")
        except (EOFError, KeyboardInterrupt):
            pass
    sys.exit(exit_code)
