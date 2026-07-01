---
description: >-
  Active Directory security notes for What is an ACL?, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# What is an ACL?

An **ACL**, or **Access Control List**, is a list that defines the permissions applied to an object.

In the Windows graphical interface, it can be consulted in:

```bash
Object Properties -> Security -> Advanced
```

An ACL allows you to see:

* which users have permissions on the object;
* which groups have permissions on the object;
* what rights are granted;
* what rights are inherited;
* what rights are explicitly defined.

{% embed url="https://learn.microsoft.com/en-us/windows/win32/secauthz/security-descriptors" %}

{% embed url="https://learn.microsoft.com/en-us/windows/win32/secauthz/dacls-and-aces" %}

{% embed url="https://learn.microsoft.com/en-us/windows/win32/secauthz/securable-objects" %}
