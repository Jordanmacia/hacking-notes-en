---
description: >-
  Active Directory security notes for Active Directory ACL Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Active Directory ACL Enumeration

### Principle

ACLs, or **Access Control Lists**, define the permissions applied to an Active Directory object.

Elles permettent de savoir qui peut :

* lire un objet ;
* modifier un objet ;
* change password ;
* add a member to a group;
* take control of an object;
* delegate permissions.

### List ACLs

```powershell
Get-ObjectAcl
```

### ACL of a specific object

```powershell
Get-ObjectAcl -SamAccountName user1
```

This command allows you to analyze the permissions applied to the user `user1`.

<figure><img src="../../.gitbook/assets/image (3210).png" alt=""><figcaption></figcaption></figure>
