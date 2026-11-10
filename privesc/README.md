---
title: "Linux Privilege Escalation: Enumeration, Sudo, SUID and Capabilities"
description: >-
  Linux privilege escalation techniques for enumeration, sudo abuse, SUID
  binaries, cron jobs, capabilities, PATH hijacking, kernel exploits, Docker
  escape, NFS shares, and systemd services.
icon: linux
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: false
  actions:
    visible: true
  anchors:
    visible: true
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
  - nfs-shares
  - systemd-services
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
---

# Linux Privilege Escalation

{% hint style="info" %}
Linux privilege escalation is the post-exploitation phase of moving from a low-privileged shell to root. Enumerate the local system, identify privilege escalation misconfigurations, and validate trusted execution paths, weak permissions, and vulnerable services.
{% endhint %}

## Linux Privilege Escalation Techniques and Enumeration

Use this Linux privilege escalation guide to identify common local privilege escalation vectors. It covers sudo and SUID abuse, cron jobs, Linux capabilities, writable files, PATH hijacking, kernel exploits, container escape, NFS shares, and systemd services.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>Sudoers</h4></td><td>Linux sudoers privilege escalation techniques, sudo -l abuse, allowed binaries, symlink abuse, and sudo version vulnerabilities.</td><td><a href="sudoers/">sudoers</a></td></tr><tr><td><h3><i class="fa-id-card" style="color:$primary;">:id-card:</i></h3></td><td><h4>SUID</h4></td><td>Linux SUID privilege escalation notes for vulnerable binaries, GTFOBins workflows, PwnKit, Nmap, PHP, screen, and custom SUID binaries.</td><td><a href="suid/">suid</a></td></tr><tr><td><h3><i class="fa-clock" style="color:$primary;">:clock:</i></h3></td><td><h4>Cron Jobs</h4></td><td>Cron job privilege escalation notes for writable scripts, recurring root tasks, pspy64, Logstash jobs, and ImageMagick abuse.</td><td><a href="cron-jobs/">cron-jobs</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Dirty Pipe</h4></td><td>Linux privilege escalation technique notes with practical enumeration, exploitation examples, and validation.</td><td><a href="dirty-pipe-linux-privilege-escalation.md">dirty-pipe-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Permissions</h4></td><td>Linux permission misconfiguration notes for writable files, /etc/passwd abuse, Smart Enumeration, and least privilege checks.</td><td><a href="permissions/">permissions</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>Capabilities</h4></td><td>Linux capabilities privilege escalation notes for cap_setuid, cap_dac_read_search, GTFOBins, Python, Perl, Vim, tac, and tar abuse.</td><td><a href="capabilities/">capabilities</a></td></tr><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>PATH Hijacking</h4></td><td>PATH hijacking privilege escalation notes for relative binary calls, writable PATH precedence, and malicious command replacement.</td><td><a href="path-hijacking/">path-hijacking</a></td></tr><tr><td><h3><i class="fa-microchip" style="color:$primary;">:microchip:</i></h3></td><td><h4>Kernel Exploitation</h4></td><td>Linux kernel exploit notes for local privilege escalation, Linux Exploit Suggester, Dirty COW, OverlayFS, and Ubuntu kernel CVEs.</td><td><a href="kernel-exploitation/">kernel-exploitation</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>NFS Shares</h4></td><td>NFS share privilege escalation notes for no_root_squash, writable exports, attacker-mounted shares, and SUID payload validation.</td><td><a href="nfs-shares/">nfs-shares</a></td></tr><tr><td><h3><i class="fa-server" style="color:$primary;">:server:</i></h3></td><td><h4>Services and Systemd</h4></td><td>Linux service privilege escalation notes for writable service files, service binaries, systemd units, and unsafe daemon configuration.</td><td><a href="services/">services</a></td></tr><tr><td><h3><i class="fa-python" style="color:$primary;">:python:</i></h3></td><td><h4>Python Library Hijacking</h4></td><td>Python library hijacking notes for abusing import resolution order and writable working directories during sudo-executed Python scripts.</td><td><a href="python-library-hijacking/">python-library-hijacking</a></td></tr><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>User Groups</h4></td><td>Linux local group privilege escalation notes for docker, lxd, adm, proxy, logs, host rules, and container abuse.</td><td><a href="user-groups/">user-groups</a></td></tr><tr><td><h3><i class="fa-docker" style="color:$primary;">:docker:</i></h3></td><td><h4>Docker Escape</h4></td><td>Docker escape privilege escalation notes for default Docker Toolbox credentials, SUID manipulation, password reuse, and SSH key pivoting.</td><td><a href="docker-escape/">docker-escape</a></td></tr><tr><td><h3><i class="fa-link" style="color:$primary;">:link:</i></h3></td><td><h4>Shared Library Hijacking</h4></td><td>Shared library hijacking notes for abusing missing or writable shared objects loaded by privileged Linux binaries.</td><td><a href="shared-library-hijacking/">shared-library-hijacking</a></td></tr></tbody></table>

## Recommended Tools

* [LinPEAS](https://github.com/carlospolop/PEASS-ng/tree/master/linPEAS) for automated Linux privilege escalation enumeration.
* [pspy64](cron-jobs/pspy64-cron-enumeration-linux-privilege-escalation.md) for detecting cron jobs and processes without root.
* [Linux Exploit Suggester](kernel-exploitation/linux-exploit-suggester-linux-privilege-escalation.md) for kernel exploit candidates.
* [GTFOBins](https://gtfobins.github.io/) for sudo, SUID, capabilities, and shell escape payloads.
* [Smart Enumeration](permissions/smart-enumeration-linux-privilege-escalation.md) for structured local misconfiguration checks.
