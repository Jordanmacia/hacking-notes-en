---
description: >-
  Active Directory security notes for JXplorer, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# JXplorer

### Objective

**JXplorer** is a graphical interface for browsing LDAP.

It is useful for viewing the Active Directory tree in a more intuitive way.

### Launch JXplorer

```bash
jxplorer
```

<figure><img src="../../.gitbook/assets/image (3221).png" alt=""><figcaption></figcaption></figure>

Then:

1. click **Connect**;
2. enter the LDAP server address;
3. enter the credentials;
4. enter the connection DN;
5. explorer l’arborescence LDAP.

<figure><img src="../../.gitbook/assets/image (3222).png" alt=""><figcaption></figcaption></figure>
