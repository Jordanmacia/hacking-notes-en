---
description: >-
  Windows vulnerable process and service notes covering service enumeration,
  exposed credentials, PrintNightmare lab exploitation, and insecure third-party
  application configuration.
icon: gears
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
  - windows-services
  - vulnerable-processes
  - windows-service-abuse
  - printnightmare
  - teamviewer-password
  - windows-privilege-escalation
---

# Windows Vulnerable Services and Processes

Windows processes and services can expose secrets, weak configurations, or known vulnerabilities. Identify the service, version, execution context, permissions, and patch level before choosing an exploitation path.

```powershell
tasklist /svc
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-screwdriver-wrench" style="color:$primary;">:screwdriver-wrench:</i></h3></td><td><h4>Windows Service Misconfigurations</h4></td><td>Check weak service permissions, writable service binaries, unquoted paths, and elevated service restart conditions.</td><td><a href="windows-service-misconfigurations.md">windows-service-misconfigurations.md</a></td></tr><tr><td><h3><i class="fa-desktop" style="color:$primary;">:desktop:</i></h3></td><td><h4>TeamViewer Registry Password</h4></td><td>Extract and decrypt a TeamViewer password stored in the Windows registry on older installations.</td><td><a href="teamviewer-registry-password.md">teamviewer-registry-password.md</a></td></tr><tr><td><h3><i class="fa-print" style="color:$primary;">:print:</i></h3></td><td><h4>Print Spooler - PrintNightmare</h4></td><td>Validate Windows Print Spooler exploitation conditions and test PrintNightmare in an authorized lab.</td><td><a href="print-spooler-printnightmare.md">print-spooler-printnightmare.md</a></td></tr><tr><td><h3><i class="fa-server" style="color:$primary;">:server:</i></h3></td><td><h4>NSClient++ Misconfiguration</h4></td><td>Windows privilege escalation through vulnerable services, exposed application configurations, weak service permissions, and insecure third-party software.</td><td></td></tr></tbody></table>

## Service Baseline

```cmd
sc query state= all
sc qc <service_name>
tasklist /svc
net start
```

```powershell
Get-WmiObject Win32_Service | Select-Object Name,StartName,State,PathName
Get-Process | Select-Object Id,ProcessName,Path
```
