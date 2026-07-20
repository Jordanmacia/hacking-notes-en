---
description: >-
  HackTheBox machine writeups organized by Linux and Windows difficulty, covering enumeration, initial foothold, privilege escalation, Active Directory, web exploitation, and service abuse.
icon: cube
tags:
  - hackthebox-writeups
  - htb-machines
  - linux-easy
  - linux-medium
  - windows-easy
  - windows-medium
  - web-exploitation
  - active-directory
  - smb
  - winrm
  - kerberos
  - privilege-escalation
  - user-flag
  - root-flag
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

# HackTheBox Machines

HackTheBox machine writeups organized by operating system and difficulty.

## HTB Methodology

1. Enumerate exposed services, web applications, subdomains, shares, and authentication surfaces.
2. Identify the initial foothold through credentials, CVEs, file upload, LFI, command injection, or service abuse.
3. Stabilize access and collect local context: users, configs, credentials, scheduled tasks, services, and internal ports.
4. Escalate privileges through Linux misconfigurations, Windows privilege abuse, Active Directory paths, or vulnerable services.

## Machine Categories

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Easy</h4></td><td>Beginner-friendly Linux machines: web enumeration, service abuse, credentials, and Linux privilege escalation.</td><td><a href="linux-easy">linux-easy/</a></td></tr><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>Windows Easy</h4></td><td>Beginner-friendly Windows machines: SMB, WinRM, Active Directory basics, credential attacks, and service abuse.</td><td><a href="windows-easy">windows-easy/</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Medium</h4></td><td>Intermediate Linux machines: chained exploitation, web vulnerabilities, pivoting, and privilege escalation.</td><td><a href="linux-medium">linux-medium/</a></td></tr><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>Windows Medium</h4></td><td>Intermediate Windows machines: web shells, AD paths, file inclusion, Jenkins, and Windows privilege escalation.</td><td><a href="windows-medium">windows-medium/</a></td></tr></tbody></table>


<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Easy</h4></td><td>Beginner-friendly Linux machines: web enumeration, service abuse, credentials, and Linux privilege escalation.</td><td><a href="linux-easy">linux-easy/</a></td></tr><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>Windows Easy</h4></td><td>Beginner-friendly Windows machines: SMB, WinRM, Active Directory basics, credential attacks, and service abuse.</td><td><a href="windows-easy">windows-easy/</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Medium</h4></td><td>Intermediate Linux machines: chained exploitation, web vulnerabilities, pivoting, and privilege escalation.</td><td><a href="linux-medium">linux-medium/</a></td></tr><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>Windows Medium</h4></td><td>Intermediate Windows machines: web shells, AD paths, file inclusion, Jenkins, and Windows privilege escalation.</td><td><a href="windows-medium">windows-medium/</a></td></tr></tbody></table>
