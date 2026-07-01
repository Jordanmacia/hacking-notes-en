---
description: >-
  Active Directory security notes for Scan ACLs with Invoke-ACLScanner, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Scan ACLs with Invoke-ACLScanner

`Invoke-ACLScanner` allows you to identify interesting or non-standard ACLs in Active Directory.

We start the scan with:

{% code overflow="wrap" %}
```powershell
Invoke-ACLScanner -ResolveGUIDs | select IdentiyReferenceName, ObjectDN, ActiveDirectoryRights | fl
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3251).png" alt=""><figcaption></figcaption></figure>
