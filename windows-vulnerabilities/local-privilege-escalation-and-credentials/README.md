---
description: >-
  Windows local privilege escalation and credential access notes for UAC
  bypass, AlwaysInstallElevated, Mimikatz, SAM extraction, LSASS secrets, and
  credentials stored in deployment files.
icon: windows
tags:
  - windows-privilege-escalation
  - windows-credentials
  - uac-bypass
  - alwaysinstallelevated
  - mimikatz
  - sam-dump
  - lsass
  - lsa-secrets
layout:
  tags:
    visible: false
---

# Windows Local Privilege Escalation and Credentials

These notes cover Windows checks that are useful after gaining local access: UAC configuration, elevated MSI installation, credential material in memory, registry hives, and deployment files containing reusable secrets.

## Local Checks

1. Confirm the current token, group membership, integrity level, and UAC state.
2. Check whether both AlwaysInstallElevated registry keys are enabled.
3. Look for local credential sources: LSASS, SAM, LSA secrets, registry values, deployment files, and application configs.
4. Validate every finding in a lab or authorized assessment before attempting privilege escalation.

## Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-box-open" style="color:$primary;">:box-open:</i></h3></td><td><h4>AlwaysInstallElevated</h4></td><td>Detect and exploit AlwaysInstallElevated MSI misconfiguration for Windows local privilege escalation.</td><td><a href="alwaysinstallelevated-windows-privilege-escalation.md">alwaysinstallelevated-windows-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-user-shield" style="color:$primary;">:user-shield:</i></h3></td><td><h4>UAC Bypass</h4></td><td>Check the Windows UAC level and validate UAC bypass behavior in an authorized lab.</td><td><a href="bypass-uac-user-account-control.md">bypass-uac-user-account-control.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Hash Dumping with Mimikatz</h4></td><td>Extract Windows hashes and secrets with Mimikatz or Meterpreter Kiwi in an authorized lab.</td><td><a href="windows-hash-dumping-with-mimikatz.md">windows-hash-dumping-with-mimikatz.md</a></td></tr><tr><td><h3><i class="fa-file-lines" style="color:$primary;">:file-lines:</i></h3></td><td><h4>Credentials in Windows Files</h4></td><td>Search for Windows credentials stored in deployment, answer, and configuration files.</td><td><a href="windows-credentials-in-files.md">windows-credentials-in-files.md</a></td></tr></tbody></table>
