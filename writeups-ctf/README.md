---
description: >-
  CTF writeups for HackTheBox and VulnHub machines, organized by platform,
  operating system, difficulty, enumeration path, exploitation technique, and
  privilege escalation workflow.
icon: user-secret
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
  - ctf-writeups
  - hackthebox-writeups
  - vulnhub-writeups
  - linux-machines
  - windows-machines
  - enumeration
  - initial-foothold
  - privilege-escalation
  - active-directory
  - web-exploitation
  - service-abuse
  - reverse-shell
  - root-flag
  - user-flag
---

# CTF Writeups

CTF machine writeups focused on practical penetration testing workflows: reconnaissance, enumeration, exploitation, privilege escalation, lateral movement, and post-exploitation notes.

## Writeup Workflow

1. Start with reconnaissance: Nmap, service banners, web fuzzing, subdomains, and exposed files.
2. Build an exploitation path from the most reliable finding: credentials, CVE, upload, LFI, command injection, or service abuse.
3. Stabilize the foothold and document useful files, users, credentials, hashes, and internal services.
4. Escalate privileges through sudo, SUID, kernel, Windows services, tokens, Active Directory, or misconfigurations.
5. Keep commands, payloads, screenshots, and proof steps reproducible for later review.

## Platforms

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-cube" style="color:$primary;">:cube:</i></h3></td><td><h4>HackTheBox Machines</h4></td><td>HackTheBox machine writeups organized by Linux and Windows difficulty, covering enumeration, initial foothold, privilege escalation, Active Directory, web exploitation, and service abuse.</td><td><a href="hackthebox/">hackthebox</a></td></tr><tr><td><h3><i class="fa-square" style="color:$primary;">:square:</i></h3></td><td><h4>VulnHub Machines</h4></td><td>VulnHub machine writeups for local vulnerable virtual machines, covering web enumeration, service exploitation, credentials, privilege escalation, and root access.</td><td><a href="hackthebox/academy-htb/web-penetration-tester/vulnhub/">vulnhub</a></td></tr></tbody></table>
