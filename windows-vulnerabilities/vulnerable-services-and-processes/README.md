---
description: >-
  Windows vulnerable process and service notes covering service enumeration,
  exposed credentials, PrintNightmare lab exploitation, and insecure third-party
  application configuration.
icon: gears
hidden: true
noIndex: true
noRobotsIndex: true
tags:
  - windows-services
  - vulnerable-processes
  - windows-service-abuse
  - printnightmare
  - teamviewer-password
  - windows-privilege-escalation
layout:
  tags:
    visible: false
---

# Windows Vulnerable Services and Processes

Windows processes and services can expose secrets, weak configurations, or known vulnerabilities. Identify the service, version, execution context, permissions, and patch level before choosing an exploitation path.

```powershell
tasklist /svc
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-desktop" style="color:$primary;">:desktop:</i></h3></td><td><h4>TeamViewer Registry Password</h4></td><td>Extract and decrypt a TeamViewer password stored in the Windows registry on older versions.</td><td><a href="teamviewer-registry-password.md">teamviewer-registry-password.md</a></td></tr><tr><td><h3><i class="fa-print" style="color:$primary;">:print:</i></h3></td><td><h4>Print Spooler - PrintNightmare</h4></td><td>Validate PrintNightmare exploitation conditions in an authorized Windows lab.</td><td><a href="print-spooler-printnightmare.md">print-spooler-printnightmare.md</a></td></tr></tbody></table>
