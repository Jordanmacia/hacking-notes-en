---
title: "Sudo Vulnerabilities: CVE-2019-14287 and CVE-2025-32463"
description: >-
  Sudo version vulnerability notes for CVE-2019-14287 and CVE-2025-32463 Linux privilege escalation.
icon: terminal
layout:
  title:
    visible: true
---

# Sudo Version Vulnerabilities - Linux Privilege Escalation

Sudoers privilege escalation starts with the commands a user can run through `sudo`. Misconfigured binaries, unsafe script arguments, symlink handling, and vulnerable sudo versions can turn limited sudo rights into a root shell.

## Methodology

* Run `sudo -l` and document every allowed command, target user, and NOPASSWD rule.
* Check GTFOBins for shell escapes, file writes, and argument-controlled execution.
* Review scripts for writable paths, symlink handling, wildcard expansion, and missing file references.
* Check `sudo --version` when the path depends on a known sudo CVE.

## Quick Checks

```bash
sudo -l
sudo --version
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>sudo 1.8.27 CVE-2019-14287</h4></td><td>sudo 1.8.27 [CVE-2019-14287] notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.</td><td><a href="sudo-version-1.8.27-cve-2019-14287.md">sudo-version-1.8.27-cve-2019-14287.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>sudo 1.9.17 CVE-2025-32463</h4></td><td>sudo 1.9.17 [CVE-2025-32463] notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.</td><td><a href="sudo-version-1.9.17-cve-2025-32463.md">sudo-version-1.9.17-cve-2025-32463.md</a></td></tr></tbody></table>
