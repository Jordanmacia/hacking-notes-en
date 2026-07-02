---
description: >-
  Linux privilege escalation notes covering sudo abuse, SUID binaries, cron jobs, Linux capabilities, PATH hijacking, kernel exploits, Docker escape, shared libraries, file permissions, and local group abuse.
icon: linux
tags:
  - linux-privilege-escalation
  - sudo-abuse
  - sudoers-misconfiguration
  - suid-binaries
  - linux-capabilities
  - cron-jobs
  - writable-files
  - path-hijacking
  - shared-library-hijacking
  - python-library-hijacking
  - docker-escape
  - lxd-group-abuse
  - kernel-exploits
  - dirty-pipe
  - dirty-cow
  - overlayfs
  - gtfobins
  - pspy64
  - linpeas
  - linux-exploit-suggester
layout:
  tags:
    visible: false
---

# Linux Privilege Escalation

Linux privilege escalation is the post-exploitation phase focused on moving from a low-privileged shell to root. The goal is to enumerate the local system, identify misconfigurations, abuse trusted execution paths, and turn weak permissions into a reliable root shell.

This section covers practical Linux privilege escalation techniques used during penetration tests, CTF machines, lab environments, and local post-exploitation reviews.

## Privilege Escalation Workflow

1. Stabilize the shell and identify the current user, groups, hostname, kernel, and distribution.
2. Enumerate sudo rights, SUID binaries, capabilities, writable files, cron jobs, and local services.
3. Check group memberships such as docker, lxd, adm, and proxy for direct abuse paths.
4. Review PATH usage, shared library loading, Python imports, and writable execution contexts.
5. Validate kernel and package versions against known local privilege escalation CVEs.
6. Exploit the safest confirmed path and preserve the command sequence for reporting.

## Linux Privilege Escalation Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>sudoers</h4></td><td>Abuse sudo -l output, allowed binaries, scripts, symlinks, and vulnerable sudo versions.</td><td><a href="sudoers/README.md">sudoers/</a></td></tr><tr><td><h3><i class="fa-id-card" style="color:$primary;">:id-card:</i></h3></td><td><h4>SUID Binaries</h4></td><td>Find SUID binaries and abuse GTFOBins, custom binaries, pkexec, screen, Nmap, PHP, and readable secrets.</td><td><a href="suid/README.md">suid/</a></td></tr><tr><td><h3><i class="fa-clock" style="color:$primary;">:clock:</i></h3></td><td><h4>Cron Jobs</h4></td><td>Identify recurring root tasks, writable scripts, pspy64 output, Logstash jobs, and ImageMagick abuse.</td><td><a href="cron-jobs/README.md">cron-jobs/</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Dirty Pipe</h4></td><td>Exploit CVE-2022-0847 to overwrite protected files and gain root on vulnerable Linux kernels.</td><td><a href="dirty-pipe-linux-privilege-escalation.md">dirty-pipe-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Permissions</h4></td><td>Review writable files, /etc/passwd abuse, ownership mistakes, and Smart Enumeration output.</td><td><a href="permissions/README.md">permissions/</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>Capabilities</h4></td><td>Abuse Linux capabilities such as cap_setuid and cap_dac_read_search through Python, Perl, Vim, tac, and tar.</td><td><a href="capabilities/README.md">capabilities/</a></td></tr><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>PATH Hijacking</h4></td><td>Exploit privileged scripts or binaries that call commands through relative paths.</td><td><a href="path-hijacking/README.md">path-hijacking/</a></td></tr><tr><td><h3><i class="fa-microchip" style="color:$primary;">:microchip:</i></h3></td><td><h4>Kernel Exploitation</h4></td><td>Validate Linux kernel CVEs with Linux Exploit Suggester, Dirty COW, OverlayFS, and Ubuntu kernel issues.</td><td><a href="kernel-exploitation/README.md">kernel-exploitation/</a></td></tr><tr><td><h3><i class="fa-python" style="color:$primary;">:python:</i></h3></td><td><h4>Python Library Hijacking</h4></td><td>Abuse Python import resolution order when privileged scripts run from writable directories.</td><td><a href="python-library-hijacking/README.md">python-library-hijacking/</a></td></tr><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>User Groups</h4></td><td>Exploit dangerous local groups such as docker, lxd, adm, and proxy.</td><td><a href="user-groups/README.md">user-groups/</a></td></tr><tr><td><h3><i class="fa-docker" style="color:$primary;">:docker:</i></h3></td><td><h4>Docker Escape</h4></td><td>Escape containers through Docker Toolbox credentials, SUID manipulation, password reuse, and SSH key pivoting.</td><td><a href="docker-escape/README.md">docker-escape/</a></td></tr><tr><td><h3><i class="fa-link" style="color:$primary;">:link:</i></h3></td><td><h4>Shared Library Hijacking</h4></td><td>Abuse missing or writable shared objects loaded by privileged Linux binaries.</td><td><a href="shared-library-hijacking/README.md">shared-library-hijacking/</a></td></tr></tbody></table>

## Recommended Tools

* [LinPEAS](https://github.com/carlospolop/PEASS-ng/tree/master/linPEAS) for automated Linux privilege escalation enumeration.
* [pspy64](cron-jobs/pspy64-cron-enumeration-linux-privilege-escalation.md) for detecting cron jobs and processes without root.
* [Linux Exploit Suggester](kernel-exploitation/linux-exploit-suggester-linux-privilege-escalation.md) for kernel exploit candidates.
* [GTFOBins](https://gtfobins.github.io/) for sudo, SUID, capabilities, and shell escape payloads.
* [Smart Enumeration](permissions/smart-enumeration-linux-privilege-escalation.md) for structured local misconfiguration checks.
