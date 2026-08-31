---
description: >-
  Windows offensive security tooling notes for local enumeration, privilege
  checks, Active Directory attack path mapping, BloodHound, SharpHound, WinPEAS,
  PrivescCheck, LOLBAS, PowerUp, Invoke-Obfuscati
icon: windows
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
  - windows-tools
  - windows-enumeration
  - active-directory
  - privilege-escalation
  - bloodhound
  - sharphound
  - winpeas
  - privesccheck
  - lolbas
  - powerup
  - invoke-obfuscation
  - windows-privileges
  - whoami
  - local-admin-discovery
  - attack-path-analysis
  - post-exploitation
---

# Windows Tools

Windows tooling supports local privilege review, Active Directory relationship mapping, endpoint enumeration, and controlled post-exploitation. Use this section to choose the right tool for the evidence you need: local privileges, weak services, domain relationships, attack paths, or executable bypass references.

## Windows Tooling Workflow

1. Enumerate local identity, privileges, groups, processes, services, sessions, network state, and installed software.
2. Use WinPEAS, PrivescCheck, PowerUp, or manual commands to identify local misconfigurations.
3. Collect Active Directory relationships with SharpHound or BloodHound.py when domain context matters.
4. Analyze BloodHound paths for shortest controlled routes to local admin, high-value groups, or domain compromise.
5. Cross-check LOLBAS and WADCom when a technique depends on built-in Windows binaries or AD command syntax.

## Windows Tool Categories

<table data-card-size="large" data-column-title-hidden data-view="cards" data-full-width="false" data-search="false"><thead><tr><th>Name</th><th>Description</th><th>Official Link</th><th data-hidden data-card-cover data-type="image">Cover image</th></tr></thead><tbody><tr><td><strong>Windows Enumeration</strong></td><td>Local commands and checks to identify privileges, groups, and services.</td><td><a href="windows-enumeration.md">windows-enumeration</a></td><td></td></tr><tr><td><strong>BloodHound</strong></td><td>Active Directory mapping and attack path discovery.</td><td><a href="bloodhound-tool/">bloodhound-tool</a></td><td></td></tr><tr><td><strong>WinPEAS</strong></td><td>Automated enumeration for Windows privilege escalation.</td><td><a href="https://github.com/peass-ng/PEASS-ng/releases/tag/20241101-6f46e855">https://github.com/peass-ng/PEASS-ng/releases/tag/20241101-6f46e855</a></td><td><a href="../../.gitbook/assets/image (7) (1).png">image (7) (1).png</a></td></tr><tr><td><strong>PrivescCheck</strong></td><td>PowerShell auditing of Windows misconfigurations.</td><td><a href="https://github.com/itm4n/PrivescCheck">https://github.com/itm4n/PrivescCheck</a></td><td><a href="../../.gitbook/assets/image (8) (1).png">image (8) (1).png</a></td></tr><tr><td><strong>LOLBAS</strong></td><td>Reference for Windows binaries usable for bypasses or execution.</td><td><a href="https://lolbas-project.github.io/">https://lolbas-project.github.io/</a></td><td><a href="../../.gitbook/assets/image (9) (1).png">image (9) (1).png</a></td></tr><tr><td><strong>Sherlock</strong></td><td>Known local Windows vulnerability discovery.</td><td><a href="https://github.com/rasta-mouse/Sherlock">https://github.com/rasta-mouse/Sherlock</a></td><td><a href="../../.gitbook/assets/image (10) (1).png">image (10) (1).png</a></td></tr></tbody></table>
