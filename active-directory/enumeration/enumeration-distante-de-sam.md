---
description: >-
  Active Directory security notes for Remote SAM Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: magnifying-glass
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
    visible: true
  actions:
    visible: true
---

# Remote SAM Enumeration

### Principle

SAM signifie **Security Account Manager**.

It contains information about:

* les comptes locaux ;
* local groups;
* memberships in local groups.

On older versions of Windows, before Windows 10 and Windows Server 2016, it was often possible to enumerate certain SAM information remotely without elevated privileges.

### Enumerate local groups of a remote machine

With PowerView:

```powershell
Get-NetLocalGroup -ComputerName WS02
```

This command attempts to retrieve the local groups present on `WS02`.

### Alternative without PowerView

With PowerShell Remoting:

```powershell
Invoke-Command -ScriptBlock { Get-LocalGroupMember -Group Administradores } -ComputerName WS02
```

This command executes `Get-LocalGroupMember` directly on `WS02`.

It generally requires that:

* PowerShell Remoting is enabled;
* the user has the necessary rights;
* network and firewall rules allow it.

### View users connected to a remote machine

With PowerView:

```powershell
Get-NetLoggedon
```

This command identifies the users currently authenticated on a machine.

It is useful to know:

* where a user is logged in;
* if an administrator is active on a machine;
* which machines may be of interest for further analysis.

### See the sessions opened to your machine

With PowerView:

```powershell
Get-NetSession
```

This command displays the SMB sessions established to the machine.

For example, if a user tries to access:

```bash
\\WS01\c$
```

<figure><img src="../../.gitbook/assets/image (3196).png" alt=""><figcaption></figcaption></figure>

Then the connection can appear in visible sessions.
