---
description: >-
  Windows token privilege abuse notes for interpreting whoami /priv output and
  escalating through SeImpersonatePrivilege or SeBackupPrivilege.
icon: user-lock
hidden: true
noIndex: true
noRobotsIndex: true
tags:
  - windows-token-privileges
  - whoami-priv
  - seimpersonateprivilege
  - sebackupprivilege
  - windows-privilege-escalation
layout:
  tags:
    visible: false
---

# Windows Token Privileges

`whoami /priv` identifies privileges assigned to the current token. Some local privileges can lead to `NT AUTHORITY\SYSTEM` or allow access to sensitive local data when the surrounding Windows version and service context are compatible.

```powershell
whoami /priv
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-user-secret" style="color:$primary;">:user-secret:</i></h3></td><td><h4>SeImpersonatePrivilege</h4></td><td>Abuse token impersonation with tools such as JuicyPotato or Incognito in compatible lab targets.</td><td><a href="seimpersonateprivilege-windows-privilege-escalation.md">seimpersonateprivilege-windows-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-floppy-disk" style="color:$primary;">:floppy-disk:</i></h3></td><td><h4>SeBackupPrivilege</h4></td><td>Read protected files and export registry hives such as SAM and SYSTEM for offline hash extraction.</td><td><a href="sebackupprivilege-windows-privilege-escalation.md">sebackupprivilege-windows-privilege-escalation.md</a></td></tr></tbody></table>
