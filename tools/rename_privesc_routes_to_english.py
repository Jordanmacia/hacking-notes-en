from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


ROUTE_MAP = {
    "privesc/dirtypipe.md": "privesc/dirty-pipe-linux-privilege-escalation.md",
    "privesc/capacites/README.md": "privesc/capabilities/README.md",
    "privesc/capacites/capabilities-perl-linux-privilege-escalation.md": "privesc/capabilities/capabilities-perl-linux-privilege-escalation.md",
    "privesc/capacites/capabilities-tac-linux-privilege-escalation.md": "privesc/capabilities/capabilities-tac-linux-privilege-escalation.md",
    "privesc/capacites/capabilities-tars-linux-privilege-escalation.md": "privesc/capabilities/capabilities-tar-linux-privilege-escalation.md",
    "privesc/capacites/capabilities-vim-linux-privilege-escalation.md": "privesc/capabilities/capabilities-vim-linux-privilege-escalation.md",
    "privesc/capacites/capabilities-python/README.md": "privesc/capabilities/python-capabilities/README.md",
    "privesc/capacites/capabilities-python/capabilites-python3.8-linux-privilege-escalation.md": "privesc/capabilities/python-capabilities/capabilities-python3.8-linux-privilege-escalation.md",
    "privesc/capacites/capabilities-python/capabilities-python3.10-linux-privilege-escalation.md": "privesc/capabilities/python-capabilities/capabilities-python3.10-linux-privilege-escalation.md",
    "privesc/detournement-de-bibliotheques-python/README.md": "privesc/python-library-hijacking/README.md",
    "privesc/detournement-de-bibliotheques-python/python-library-hijacking-hashlib-linux-privilege-escalation.md": "privesc/python-library-hijacking/python-library-hijacking-hashlib-linux-privilege-escalation.md",
    "privesc/evasion-docker/README.md": "privesc/docker-escape/README.md",
    "privesc/evasion-docker/docker-escape-default-toolbox-credentials-linux-privilege-escalation.md": "privesc/docker-escape/docker-toolbox-default-credentials-linux-privilege-escalation.md",
    "privesc/evasion-docker/docker-escape-manipulation-permissions-suid-linux-privilege-escalation.md": "privesc/docker-escape/docker-suid-permission-manipulation-linux-privilege-escalation.md",
    "privesc/evasion-docker/docker-escape-reutilisation-password-linux-privilege-escalation.md": "privesc/docker-escape/docker-password-reuse-linux-privilege-escalation.md",
    "privesc/evasion-docker/docker-escape-ssh-keys-linux-privilege-escalation.md": "privesc/docker-escape/docker-ssh-keys-linux-privilege-escalation.md",
    "privesc/exploitation-du-noyau/README.md": "privesc/kernel-exploitation/README.md",
    "privesc/exploitation-du-noyau/exploitation-du-kernel-dirty-cow-linux-privilege-escalation.md": "privesc/kernel-exploitation/dirty-cow-kernel-exploit-linux-privilege-escalation.md",
    "privesc/exploitation-du-noyau/explotation-du-kernel-overlayfs-linux-privilege-escalation.md": "privesc/kernel-exploitation/overlayfs-kernel-exploit-linux-privilege-escalation.md",
    "privesc/exploitation-du-noyau/explotation-du-kernel-ubuntu-23.04-linux-privilege-escalation.md": "privesc/kernel-exploitation/ubuntu-23.04-kernel-exploit-linux-privilege-escalation.md",
    "privesc/exploitation-du-noyau/outil-linux-exploit-suggester-privilege-escalation.md": "privesc/kernel-exploitation/linux-exploit-suggester-linux-privilege-escalation.md",
    "privesc/groupes-utilisateurs/README.md": "privesc/user-groups/README.md",
    "privesc/groupes-utilisateurs/groupe-utilisateur-adm-linux-privilege-escalation.md": "privesc/user-groups/adm-group-linux-privilege-escalation.md",
    "privesc/groupes-utilisateurs/groupe-utilisateur-docker-linux-privilege-escalation.md": "privesc/user-groups/docker-group-linux-privilege-escalation.md",
    "privesc/groupes-utilisateurs/groupe-utilisateur-lxd-linux-privilege-escalation.md": "privesc/user-groups/lxd-group-linux-privilege-escalation.md",
    "privesc/groupes-utilisateurs/groupe-utilisateur-proxy-linux-privilege-escalation.md": "privesc/user-groups/proxy-group-linux-privilege-escalation.md",
    "privesc/path-hijacking-escalation-techniques/README.md": "privesc/path-hijacking/README.md",
    "privesc/path-hijacking-escalation-techniques/path-hijacking-gzip-linux-privilege-escalation.md": "privesc/path-hijacking/path-hijacking-gzip-linux-privilege-escalation.md",
    "privesc/path-hijacking-escalation-techniques/path-hijacking-tar-linux-privilege-escalation.md": "privesc/path-hijacking/path-hijacking-tar-linux-privilege-escalation.md",
    "privesc/path-hijacking-escalation-techniques/path-hijacking-test.c-linux-privilege-escalation.md": "privesc/path-hijacking/path-hijacking-test.c-linux-privilege-escalation.md",
    "privesc/permissions/gestion-des-droits-etc-passwd-linux-privilege-escalation.md": "privesc/permissions/etc-passwd-write-abuse-linux-privilege-escalation.md",
    "privesc/permissions/outil-smart-enumeration-linux-privilege-escalation.md": "privesc/permissions/smart-enumeration-linux-privilege-escalation.md",
    "privesc/shared-library-hijacking-escalation-techniques/README.md": "privesc/shared-library-hijacking/README.md",
    "privesc/shared-library-hijacking-escalation-techniques/sequestration-bibliotheques-partagees-libwelcome.so-linux-privilege-escalation.md": "privesc/shared-library-hijacking/libwelcome-shared-library-hijacking-linux-privilege-escalation.md",
    "privesc/sudoers/sudo-ip-tables-linux-privilege-escalation.md": "privesc/sudoers/sudo-iptables-linux-privilege-escalation.md",
    "privesc/sudoers/sudo-no-such-file-linux-privilege-escalation.md": "privesc/sudoers/sudo-missing-file-linux-privilege-escalation.md",
    "privesc/sudoers/sudo-acl-symbolic-link-linux-privilege-escalation.md": "privesc/sudoers/sudo-acl-symlink-linux-privilege-escalation.md",
    "privesc/sudoers/sudo-double-symbolic-link-linux-privilege-escalation.md": "privesc/sudoers/sudo-double-symlink-linux-privilege-escalation.md",
    "privesc/sudoers/sudo-backup-binary-symbolic-link-linux-privilege-escalation.md": "privesc/sudoers/sudo-backup-binary-symlink-linux-privilege-escalation.md",
    "privesc/sudoers/sudo-sudo-version-linux-privilege-escalation/README.md": "privesc/sudoers/sudo-version-vulnerabilities-linux-privilege-escalation/README.md",
    "privesc/sudoers/sudo-sudo-version-linux-privilege-escalation/sudo-version-1.8.27-cve-2019-14287.md": "privesc/sudoers/sudo-version-vulnerabilities-linux-privilege-escalation/sudo-version-1.8.27-cve-2019-14287.md",
    "privesc/sudoers/sudo-sudo-version-linux-privilege-escalation/sudo-version-1.9.17-cve-2025-32463.md": "privesc/sudoers/sudo-version-vulnerabilities-linux-privilege-escalation/sudo-version-1.9.17-cve-2025-32463.md",
    "privesc/suid/suid-binaire-backup-linux-privilege-escalation.md": "privesc/suid/suid-backup-binary-linux-privilege-escalation.md",
    "privesc/suid/suid-binaire-no-such-file-linux-privilege-escalation.md": "privesc/suid/suid-missing-file-linux-privilege-escalation.md",
    "privesc/taches-cron/README.md": "privesc/cron-jobs/README.md",
    "privesc/taches-cron/outil-pspy64-linux-privilege-escalation.md": "privesc/cron-jobs/pspy64-cron-enumeration-linux-privilege-escalation.md",
    "privesc/taches-cron/taches-cron-exploitation-dimagemagick.md": "privesc/cron-jobs/imagemagick-cron-abuse-linux-privilege-escalation.md",
    "privesc/taches-cron/taches-cron-logstash-linux-privilege-escalation.md": "privesc/cron-jobs/logstash-cron-abuse-linux-privilege-escalation.md",
    "privesc/taches-cron/taches-cron-script-modifie-bash-linux-privilege-escalation.md": "privesc/cron-jobs/modified-bash-script-cron-job-linux-privilege-escalation.md",
    "privesc/taches-cron/taches-cron-script-modifie-python-linux-privilege-escalation.md": "privesc/cron-jobs/modified-python-script-cron-job-linux-privilege-escalation.md",
}


TEXT_REPLACEMENTS = {
    "privesc/taches-cron": "privesc/cron-jobs",
    "privesc/capacites": "privesc/capabilities",
    "privesc/detournement-de-bibliotheques-python": "privesc/python-library-hijacking",
    "privesc/evasion-docker": "privesc/docker-escape",
    "privesc/exploitation-du-noyau": "privesc/kernel-exploitation",
    "privesc/groupes-utilisateurs": "privesc/user-groups",
    "privesc/path-hijacking-escalation-techniques": "privesc/path-hijacking",
    "privesc/shared-library-hijacking-escalation-techniques": "privesc/shared-library-hijacking",
    "taches-cron/": "cron-jobs/",
    "capacites/": "capabilities/",
    "detournement-de-bibliotheques-python/": "python-library-hijacking/",
    "evasion-docker/": "docker-escape/",
    "exploitation-du-noyau/": "kernel-exploitation/",
    "groupes-utilisateurs/": "user-groups/",
    "path-hijacking-escalation-techniques/": "path-hijacking/",
    "shared-library-hijacking-escalation-techniques/": "shared-library-hijacking/",
    "taches-cron": "cron-jobs",
    "capacites": "capabilities",
    "detournement-de-bibliotheques-python": "python-library-hijacking",
    "evasion-docker": "docker-escape",
    "exploitation-du-noyau": "kernel-exploitation",
    "groupes-utilisateurs": "user-groups",
    "path-hijacking-escalation-techniques": "path-hijacking",
    "shared-library-hijacking-escalation-techniques": "shared-library-hijacking",
}


def run_git_mv(old: str, new: str) -> None:
    old_path = ROOT / old
    new_path = ROOT / new
    if not old_path.exists():
        return
    new_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "mv", old, new], cwd=ROOT, check=True)


def update_links() -> None:
    replacements = dict(TEXT_REPLACEMENTS)
    for old, new in ROUTE_MAP.items():
        replacements[old] = new
        replacements[Path(old).name] = Path(new).name
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts or "node_modules" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        original = text
        for old, new in sorted(replacements.items(), key=lambda item: len(item[0]), reverse=True):
            text = text.replace(old, new)
        if text != original:
            path.write_text(text, encoding="utf-8", newline="\n")


def remove_empty_dirs() -> None:
    for path in sorted((ROOT / "privesc").rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if path.is_dir() and not any(path.iterdir()):
            path.rmdir()


def main() -> None:
    update_links()
    for old, new in sorted(ROUTE_MAP.items(), key=lambda item: len(item[0]), reverse=True):
        run_git_mv(old, new)
    remove_empty_dirs()
    print(f"RENAMED {len(ROUTE_MAP)} privesc routes")


if __name__ == "__main__":
    main()
