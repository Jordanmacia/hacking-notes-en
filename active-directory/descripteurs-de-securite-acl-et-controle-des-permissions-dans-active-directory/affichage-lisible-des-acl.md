---
description: >-
  Active Directory security notes for Readable ACL Display, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Readable ACL Display

To display ACLs with translated names:

{% code overflow="wrap" %}
```powershell
Get-DomainObjectAcl -Identity "Admins. del dominio" | select @{name="Name";expression={Convert-SidToName $_.SecurityIdentifier}},AceType,ActiveDirectoryRights | fl
```
{% endcode %}

This command displays:

* le nom du principal ;
* le type d’ACE ;
* the associated Active Directory rights.

<figure><img src="../../.gitbook/assets/image (3250).png" alt=""><figcaption></figcaption></figure>
