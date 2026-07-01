---
description: >-
  Active Directory security notes for Local Machine Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Local Machine Enumeration

### Basic user and machine information

Show current user name:

```powershell
$env:Username
```

Show user domain:

```powershell
$env:UserDomain
```

Show machine name:

```powershell
$env:ComputerName
```

Ces commandes permettent de savoir rapidement :

* which user we work with;
* what machine we are on;
* in which domain or workgroup you are connected.

### Enumeration of local groups

With PowerView:

```powershell
Get-NetLocalGroup
```

With native PowerShell:

```powershell
Get-LocalGroup
```

These commands display the machine's local groups, for example:

* `Administrateurs`
* `Users`
* `Remote Desktop Users`
* `Guests`

### View members of the Administrators group

With PowerView:

```powershell
Get-NetLocalGroupMember -Groupname Administradores | Select-Object MemberName, IsGroup, IsDomain
```

With native PowerShell:

```powershell
Get-LocalGroupMember -Group Administradores
```

This step is important to identify:

* les administrateurs locaux ;
* domain groups added locally;
* users with elevated privileges on the machine.

### See the groups a user belongs to

With PowerView:

```powershell
Get-NetGroup -UserName "user1" | select name
```

This allows you to know which groups a specific user is in.

Example of interest:

* check if `user1` belongs to a privileged group;
* identify interesting groups like `Administrateurs`, `RDPUsers`, `Executives`, etc.
