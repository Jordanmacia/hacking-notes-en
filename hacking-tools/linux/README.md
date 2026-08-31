---
description: >-
  Linux offensive tooling catalog for local enumeration, privilege escalation
  checks, GTFOBins validation, LinPEAS, LinEnum, Smart Enumeration, kernel CVE
  research, SUID and sudo review, capabilities, c
icon: linux
layout:
  width: wide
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
tags:
  - linux-tools
  - linux-privilege-escalation
  - linpeas
  - gtfobins
  - linux-exploit-suggester
  - linenum
  - smart-enumeration
  - kernel-exploits
  - sudo-enumeration
  - suid-binaries
  - linux-capabilities
  - cron-jobs
  - writable-files
  - local-enumeration
  - post-exploitation
---

# Linux Tools

Linux Tools is the main catalog for Linux local enumeration and privilege escalation support. The goal is to keep tool references separated from exploitation notes: tools live here, while detailed exploitation procedures stay in the Linux privilege escalation pages.

Use this section to choose the right helper, then validate every finding manually before treating it as an escalation path.

## Linux Workflow

1. Confirm the current user, groups, hostname, kernel, distribution, shell quality, and available binaries.
2. Run broad enumeration with LinPEAS, LinEnum, or Smart Enumeration to collect high-signal leads.
3. Validate sudo rules, SUID binaries, capabilities, writable paths, cron jobs, services, and environment variables manually.
4. Use GTFOBins for confirmed binary abuse patterns and Linux Exploit Suggester only as a starting point for kernel CVE research.
5. Save exact commands, tool versions, output snippets, and proof of impact for reporting and retesting.

## Tool Categories

* **Automated enumeration:** LinPEAS, LinEnum, and Smart Enumeration for broad local discovery.
* **Privilege primitive validation:** GTFOBins for sudo, SUID, capabilities, file reads, file writes, and shell escapes.
* **Kernel research:** Linux Exploit Suggester for mapping kernel and distribution versions to possible CVEs.
* **Manual confirmation:** sudo review, SUID checks, writable files, cron monitoring, capabilities, service review, and environment inspection.

## Recommended Linux Tools

<table data-card-size="large" data-column-title-hidden data-view="cards" data-full-width="false" data-search="false"><thead><tr><th>Name</th><th>Description</th><th>Official Link</th><th data-hidden data-card-cover data-type="image">Cover image</th></tr></thead><tbody><tr><td><strong>LinPEAS</strong></td><td>Automated Linux enumeration for common misconfigurations, exposed secrets, services, permissions, and privilege escalation leads.</td><td><a href="https://github.com/peass-ng/PEASS-ng/releases">https://github.com/peass-ng/PEASS-ng/releases</a></td><td><a href="../../.gitbook/assets/image (11) (1).png">image (11) (1).png</a></td></tr><tr><td><strong>LinEnum</strong></td><td>Local enumeration script for collecting Linux privilege escalation indicators.</td><td><a href="https://github.com/rebootuser/LinEnum">https://github.com/rebootuser/LinEnum</a></td><td><a href="../../.gitbook/assets/image (12) (1).png">image (12) (1).png</a></td></tr><tr><td><strong>Smart Enumeration</strong></td><td>Structured Linux enumeration tool that prioritizes findings and reduces noisy output.</td><td><a href="https://github.com/diego-treitos/linux-smart-enumeration">https://github.com/diego-treitos/linux-smart-enumeration</a></td><td><a href="../../.gitbook/assets/image (14) (1).png">image (14) (1).png</a></td></tr><tr><td><strong>GTFOBins</strong></td><td>Reference for abusing Unix binaries in privileged contexts such as sudo, SUID, capabilities, and restricted shells.</td><td><a href="https://gtfobins.github.io/">https://gtfobins.github.io/</a></td><td><a href="../../.gitbook/assets/image (15) (1).png">image (15) (1).png</a></td></tr><tr><td><strong>Linux Exploit Suggester</strong></td><td>Local exploit discovery helper based on kernel, distribution, and known CVE conditions.</td><td><a href="linux-exploit-suggester.md">linux-exploit-suggester</a></td><td></td></tr></tbody></table>

### Related Notes

* [Linux Exploit Suggester](linux-exploit-suggester.md) keeps the dedicated command workflow for kernel exploit suggestion.
* [Linux Privilege Escalation](../../privesc/) contains the exploitation methodology, sudo paths, SUID paths, capabilities, cron jobs, writable files, Docker escapes, and kernel exploitation notes.
* [Hacking Tools](../) keeps the broader cross-platform catalog for web, network, credential, OSINT, Windows, and research tooling.
