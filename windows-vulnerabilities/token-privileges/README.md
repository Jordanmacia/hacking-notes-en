---
description: >-
  Windows token privilege abuse notes for interpreting whoami /priv output and
  escalating through SeImpersonatePrivilege or SeBackupPrivilege.
icon: user-lock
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

## High-Value Privileges

| Privilege | Why it matters | First check |
|---|---|---|
| `SeImpersonatePrivilege` | Can allow token impersonation through compatible local services. | Windows version, exposed named pipe/RPC path, available Potato-style technique. |
| `SeAssignPrimaryTokenPrivilege` | Similar impact to impersonation when a process can create a privileged process token. | Service context and compatible tooling. |
| `SeBackupPrivilege` | Allows backup-style reads of protected files such as registry hives. | Ability to export `SAM`, `SYSTEM`, and sometimes `SECURITY`. |
| `SeRestorePrivilege` | Can allow writes into protected locations during restore operations. | Writable target and a clean rollback plan. |
| `SeTakeOwnershipPrivilege` | Lets the user take ownership of files or registry keys. | Target object, ACL changes needed, and restore path. |
| `SeDebugPrivilege` | Can inspect or dump privileged processes. | LSASS protection, EDR, and local admin-like context. |
| `SeLoadDriverPrivilege` | Can load kernel drivers. | Driver signing, OS protections, and high crash risk. |

## Triage Flow

1. Run `whoami /all` and save the output.
2. Prioritize enabled privileges first, but also note disabled privileges that tooling may enable in the current token.
3. Prefer file/registry reads such as `SeBackupPrivilege` before unstable kernel or driver paths.
4. Match the technique to the Windows version. Potato-style abuse that works on older hosts may fail on modern patched builds.
5. Document the exact privilege, command output, and why the chosen path is safe for the lab or engagement.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-user-secret" style="color:$primary;">:user-secret:</i></h3></td><td><h4>SeImpersonatePrivilege</h4></td><td>Identify and exploit SeImpersonatePrivilege for Windows local privilege escalation in compatible lab targets.</td><td><a href="seimpersonateprivilege-windows-privilege-escalation.md">seimpersonateprivilege-windows-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-floppy-disk" style="color:$primary;">:floppy-disk:</i></h3></td><td><h4>SeBackupPrivilege</h4></td><td>Abuse SeBackupPrivilege to export SAM and SYSTEM registry hives and extract local Windows hashes.</td><td><a href="sebackupprivilege-windows-privilege-escalation.md">sebackupprivilege-windows-privilege-escalation.md</a></td></tr></tbody></table>
