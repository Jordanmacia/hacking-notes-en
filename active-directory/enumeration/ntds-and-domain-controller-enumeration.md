---
description: >-
  Active Directory security notes for NTDS and Domain Controller Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# NTDS and Domain Controller Enumeration

### With the Active Directory module

To obtain domain controller information:

{% code overflow="wrap" %}
```powershell
Get-ADDomainController
```
{% endcode %}

This command can return:

* the DC name;
* its hostname;
* its AD site;
* its IPv4 address;
* its roles;
* its domain;
* its forest.

<figure><img src="../../.gitbook/assets/image (3202).png" alt=""><figcaption></figcaption></figure>

### With PowerView

{% code overflow="wrap" %}
```powershell
Get-NetDomainController
```
{% endcode %}

Equivalent command with PowerView.

It allows you to quickly identify the domain controller(s).
