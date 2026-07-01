---
description: >-
  Active Directory security notes for Network Share Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Network Share Enumeration

### Find domain shares

{% code overflow="wrap" %}
```powershell
Find-DomainShare
```
{% endcode %}

This command searches for shared resources accessible on the domain.

Examples of interesting shares:

* `SYSVOL`
* `NETLOGON`
* user shares;
* partages administratifs ;
* folders containing scripts or configuration files.

<figure><img src="../../.gitbook/assets/{B156C546-AB8D-4ACE-8925-43B6698CB6C5}.png" alt=""><figcaption></figcaption></figure>
