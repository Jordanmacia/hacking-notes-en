---
description: >-
  Active Directory security notes for Identifying Vulnerable ACLs, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: shield-halved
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

# Identifying Vulnerable ACLs

To begin the analysis, you can filter the ACLs of a sensitive group, for example the domain administrators group.

<details>

<summary><strong>List of vulnerable ACEs</strong></summary>

**ForceChangePassword**: Provides the ability to change the target user's password without knowing their current password. Can be abused with `Set-DomainUserPassword`.

**AddMembers**: Provides the ability to add arbitrary users, groups or computers to the target group. Can be abused with `Add-DomainGroupMember`.

**GenericAll**: gives full control over the object. This includes, for example, the ability to add other users to a group, change a user's password without knowing their current password, or save an SPN on a user object. Can be abused with `Set-DomainUserPassword` or `Add-DomainGroupMember`.

**GenericWrite**: gives the ability to modify any unprotected attribute of the target object. For example, modify the `scriptPath` attribute of a target user so that that user runs the specified commands or executables the next time they log in. Can be abused with `Set-DomainObject`.

**WriteOwner**: gives the ability to modify the owner of the target object. Once the owner of the object has been changed to a user controlled by the attacker, the attacker can manipulate the object according to the permissions he then gives himself. Can be abused with `Set-DomainObjectOwner`.

**WriteDACL**: gives the ability to write a new ACE in the DACL of the target object. For example, an attacker can add a new ACE in the DACL of the target object in order to grant themselves full control over this object. Can be abused with `Add-NewADObjectAccessControlEntry`.

**AllExtendedRights**: Provides the ability to perform all actions associated with Active Directory extended rights on the target object. For example, adding users to a group or forcing a target user's password to change. Can be abused with `Set-DomainUserPassword` or `Add-DomainGroupMember`.

</details>

{% code overflow="wrap" %}
```powershell
Get-DomainObjectAcl -Identity "Admins. del dominio"
```
{% endcode %}

Depending on the system language, the group may also appear under the name:

```bash
Admins. del dominio
```

or:

```bash
Domain Admins
```

This command returns the permissions applied to the object, but identities often appear as **SID**.

<figure><img src="../../.gitbook/assets/image (3249).png" alt=""><figcaption></figcaption></figure>
