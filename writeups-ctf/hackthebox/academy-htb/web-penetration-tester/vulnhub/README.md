---
description: >-
  VulnHub machine writeups for local vulnerable virtual machines, covering web enumeration, service exploitation, credentials, privilege escalation, and root access.
icon: square
tags:
  - vulnhub-writeups
  - vulnerable-virtual-machines
  - local-lab
  - linux-vm-exploitation
  - windows-vm-exploitation
  - enumeration
  - web-exploitation
  - service-exploitation
  - privilege-escalation
  - root-shell
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: false
  actions:
    visible: true
---

# VulnHub Machines

VulnHub writeups for standalone vulnerable virtual machines and local lab practice.

## VulnHub Methodology

1. Import the VM, identify the target IP, and enumerate all exposed services.
2. Fingerprint web apps, services, credentials, shares, and local-only management surfaces.
3. Exploit the first reliable foothold and stabilize shell access.
4. Escalate to root or administrator through local misconfigurations, weak permissions, kernel issues, or credentials.

## Machine Categories

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>VulnHub Linux</h4></td><td>VulnHub Linux machine writeups covering local lab enumeration, web exploitation, file upload, phpMyAdmin abuse, credential cracking, and Linux privilege escalation.</td><td><a href="linux-vulnhub">linux-vulnhub/</a></td></tr><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>VulnHub Windows</h4></td><td>VulnHub Windows machine notes for local vulnerable VM practice, Windows service enumeration, exploitation, and privilege escalation.</td><td><a href="windows-vulnhub.md">windows-vulnhub.md</a></td></tr></tbody></table>
