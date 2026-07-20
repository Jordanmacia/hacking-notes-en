---
description: >-
  Windows privilege escalation notes covering local enumeration, UAC bypass,
  AlwaysInstallElevated, credential access, token privileges, vulnerable
  services, SMB relay, kernel exploits, and binary analysis.
icon: windows
tags:
  - windows-privilege-escalation
  - windows-post-exploitation
  - windows-credentials
  - uac-bypass
  - alwaysinstallelevated
  - mimikatz
  - lsass
  - smb-relay
  - seimpersonateprivilege
  - sebackupprivilege
  - printnightmare
  - windows-kernel-exploits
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

# Windows Privilege Escalation

Windows privilege escalation is the local post-exploitation phase focused on moving from a limited Windows shell to a stronger local context, often `NT AUTHORITY\SYSTEM` or a reusable administrator credential.

This section keeps the Windows-specific material together: local enumeration, risky privileges, credential access, vulnerable services, kernel exploits, SMB relay lab notes, and reverse engineering checks. Domain-wide Active Directory attack paths live in the dedicated Active Directory section.

## Windows Privilege Escalation Workflow

1. Identify the current user, groups, integrity level, privileges, hostname, OS build, architecture, and patch level.
2. Enumerate UAC, AlwaysInstallElevated, writable services, service permissions, scheduled tasks, installed software, and exposed secrets.
3. Review `whoami /priv` and `whoami /groups` for token privileges, integrity level, and group-based abuse paths.
4. Check local credential sources such as LSASS, SAM, LSA secrets, registry keys, deployment files, and application configuration.
5. Validate vulnerable services, third-party software, SMB relay conditions, and kernel CVE candidates against the exact Windows version.
6. Exploit the safest confirmed path and keep the command sequence, evidence, and remediation notes for reporting.

## Windows Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>Local Privilege Escalation and Credentials</h4></td><td>Windows local privilege escalation and credential access notes for UAC bypass, AlwaysInstallElevated, Mimikatz, SAM extraction, LSASS secrets, and credentials stored in deployment files.</td><td><a href="local-privilege-escalation-and-credentials/README.md">local-privilege-escalation-and-credentials/</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>Token Privileges</h4></td><td>Windows token privilege abuse notes for interpreting whoami /priv output and escalating through SeImpersonatePrivilege or SeBackupPrivilege.</td><td><a href="token-privileges/README.md">token-privileges/</a></td></tr><tr><td><h3><i class="fa-users-gear" style="color:$primary;">:users-gear:</i></h3></td><td><h4>Groups and Integrity Levels</h4></td><td>Interpret whoami /groups output, Windows integrity levels, and service interaction paths during local privilege escalation.</td><td><a href="groups-and-integrity-levels/README.md">groups-and-integrity-levels/</a></td></tr><tr><td><h3><i class="fa-gears" style="color:$primary;">:gears:</i></h3></td><td><h4>Vulnerable Services and Processes</h4></td><td>Windows vulnerable process and service notes covering service enumeration, exposed credentials, PrintNightmare lab exploitation, and insecure third-party application configuration.</td><td><a href="vulnerable-services-and-processes/README.md">vulnerable-services-and-processes/</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>SMB Relay</h4></td><td>Capture and relay NTLM authentication over SMB in an authorized Windows lab environment.</td><td><a href="smb-relay-in-windows-environments.md">smb-relay-in-windows-environments.md</a></td></tr><tr><td><h3><i class="fa-microchip" style="color:$primary;">:microchip:</i></h3></td><td><h4>Kernel Exploitation</h4></td><td>Windows kernel exploitation notes for validating OS build, architecture, patch level, and local privilege escalation exploit candidates.</td><td><a href="kernel-exploitation/README.md">kernel-exploitation/</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$primary;">:file-code:</i></h3></td><td><h4>Binary Analysis</h4></td><td>Windows binary analysis notes for finding hardcoded credentials, endpoints, authentication logic, and other useful behavior in executables.</td><td><a href="binary-analysis/README.md">binary-analysis/</a></td></tr></tbody></table>
## Recommended Tools

* [WinPEAS](https://github.com/peass-ng/PEASS-ng/tree/master/winPEAS) for automated Windows privilege escalation enumeration.
* [PowerUp](https://github.com/PowerShellMafia/PowerSploit/tree/master/Privesc) for common Windows misconfiguration checks.
* [Mimikatz](https://github.com/gentilkiwi/mimikatz) for credential access testing in authorized labs.
* [Impacket](https://github.com/fortra/impacket) for SMB, NTLM relay, registry extraction, and Windows protocol tooling.
* [Sysinternals](https://learn.microsoft.com/en-us/sysinternals/) for process, token, logon session, and service inspection.
