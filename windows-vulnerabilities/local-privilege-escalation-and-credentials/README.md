---
description: >-
  Windows local privilege escalation and credential access notes for UAC bypass,
  AlwaysInstallElevated, Mimikatz, SAM extraction, LSASS secrets, and
  credentials stored in deployment files.
icon: windows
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
  - windows-privilege-escalation
  - windows-credentials
  - uac-bypass
  - alwaysinstallelevated
  - mimikatz
  - sam-dump
  - lsass
  - lsa-secrets
---

# Local Privilege Escalation and Credentials

These notes cover Windows checks that are useful after gaining local access: UAC configuration, elevated MSI installation, credential material in memory, registry hives, and deployment files containing reusable secrets.

## Local Checks

1. Confirm the current token, group membership, integrity level, and UAC state.
2. Check whether both AlwaysInstallElevated registry keys are enabled.
3. Look for local credential sources: LSASS, SAM, LSA secrets, registry values, deployment files, and application configs.
4. Validate every finding in a lab or authorized assessment before attempting privilege escalation.

## Fast Credential Triage

Use quick, low-impact checks first. A reused local admin password or a deployment secret is often faster and safer than a kernel exploit.

```cmd
whoami /all
cmdkey /list
net use
dir C:\Users\ /a
```

```powershell
Get-ChildItem -Path C:\Users -Force -ErrorAction SilentlyContinue
Get-Content "$env:APPDATA\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt" -ErrorAction SilentlyContinue
```

Good places to inspect:

* Windows deployment files: `unattend.xml`, `Autounattend.xml`, and Sysprep leftovers.
* Shell history: PowerShell PSReadLine, console transcripts, and admin helper scripts.
* Application configs: IIS `web.config`, database clients, backup tools, VPN clients, and internal agents.
* Registry values: autologon, PuTTY sessions, WinSCP sessions, RDP history, and old third-party software keys.
* Local hives: `SAM`, `SYSTEM`, and `SECURITY` when the current privileges allow safe export.

## Registry Quick Checks

Registry findings usually fall into three buckets: install policy abuse, stored credentials, or autorun paths that a normal user can modify.

```cmd
reg query HKCU\Software\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated
reg query HKLM\Software\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon"
reg query HKCU\Software\Microsoft\Windows\CurrentVersion\Run
reg query HKLM\Software\Microsoft\Windows\CurrentVersion\Run
```

For autoruns, do not stop at the registry value. Check the file path and parent directory permissions too:

```cmd
icacls "C:\Path\To\Autorun.exe"
icacls "C:\Path\To"
```

## Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-box-open" style="color:$primary;">:box-open:</i></h3></td><td><h4>AlwaysInstallElevated</h4></td><td>Detect and exploit AlwaysInstallElevated MSI misconfiguration for Windows local privilege escalation.</td><td><a href="alwaysinstallelevated-windows-privilege-escalation.md">alwaysinstallelevated-windows-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-user-shield" style="color:$primary;">:user-shield:</i></h3></td><td><h4>UAC Bypass</h4></td><td>Check the Windows UAC level and validate UAC bypass behavior in an authorized lab.</td><td><a href="bypass-uac-user-account-control.md">bypass-uac-user-account-control.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Hash Dumping with Mimikatz</h4></td><td>Extract Windows hashes and secrets with Mimikatz or Meterpreter Kiwi in an authorized lab.</td><td><a href="windows-hash-dumping-with-mimikatz.md">windows-hash-dumping-with-mimikatz.md</a></td></tr><tr><td><h3><i class="fa-file-lines" style="color:$primary;">:file-lines:</i></h3></td><td><h4>Credentials in Windows Files</h4></td><td>Search for Windows credentials stored in deployment, answer, and configuration files.</td><td><a href="windows-credentials-in-files.md">windows-credentials-in-files.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Stored Credentials with cmdkey</h4></td><td>Identify credentials saved in Windows Credential Manager and assess whether runas /savecred enables privileged execution.</td><td><a href="stored-credentials-with-cmdkey.md">stored-credentials-with-cmdkey.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Cleartext Passwords with Mimikatz</h4></td><td>Extract and validate cleartext credentials from LSASS logon sessions with Mimikatz in an authorized lab.</td><td><a href="cleartext-passwords-with-mimikatz.md">cleartext-passwords-with-mimikatz.md</a></td></tr></tbody></table>
