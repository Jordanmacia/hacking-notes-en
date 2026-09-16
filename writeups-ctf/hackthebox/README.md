---
description: >-
  HackTheBox machine writeups organized by Linux and Windows difficulty,
  covering enumeration, initial foothold, privilege escalation, Active
  Directory, web exploitation, and service abuse.
icon: cube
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
  anchors:
    visible: true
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
---

# HackTheBox

HackTheBox machine writeups organized by operating system and difficulty.

## HTB Methodology

1. Enumerate exposed services, web applications, subdomains, shares, and authentication surfaces.
2. Identify the initial foothold through credentials, CVEs, file upload, LFI, command injection, or service abuse.
3. Stabilize access and collect local context: users, configs, credentials, scheduled tasks, services, and internal ports.
4. Escalate privileges through Linux misconfigurations, Windows privilege abuse, Active Directory paths, or vulnerable services.

## Machine Categories

<table data-card-size="large" data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Easy</h4></td><td>HackTheBox Linux Easy machine writeups covering web enumeration, exposed services, credential discovery, file disclosure, CMS exploitation, and Linux privilege escalation.</td><td><a href="linux-easy/">linux-easy</a></td></tr><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>Windows Easy</h4></td><td>HackTheBox Windows Easy machine writeups covering SMB, Active Directory enumeration, WinRM, file disclosure, service abuse, credential attacks, and Windows privilege escalation.</td><td><a href="windows-easy/">windows-easy</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Medium</h4></td><td>HackTheBox Linux Medium machine writeups covering web exploitation, SQL injection, SSRF, CMS RCE, credentials, pivoting, and Linux privilege escalation.</td><td><a href="linux-medium/">linux-medium</a></td></tr><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>Windows Medium</h4></td><td>HackTheBox Windows Medium machine writeups covering file inclusion, web shells, Jenkins, Active Directory, Windows privilege escalation, and post-exploitation.</td><td><a href="windows-medium/">windows-medium</a></td></tr></tbody></table>
