---
description: Search for Windows credentials stored in deployment, answer, and configuration files.
icon: file-lines
hidden: true
noIndex: true
noRobotsIndex: true
tags:
  - windows-credentials
  - unattend-xml
  - autounattend-xml
  - credential-discovery
layout:
  tags:
    visible: false
---

# Credentials in Windows Files

Windows systems may retain credentials in deployment, answer, or configuration files. These files are especially valuable after gaining a limited local foothold.

## Files to Check

```text
C:/Windows/Panther/unattend.xml
C:/Windows/Panther/Autounattend.xml
```

If a password is stored in plaintext, it may be reusable. If the `plaintext` attribute is `false`, treat the value as encoded or encrypted and analyze it separately.

<figure><img src="../../.gitbook/assets/image (2922).png" alt="Windows deployment file containing credential material"><figcaption></figcaption></figure>

## Key Points

* Check Windows deployment files early during local enumeration.
* Validate whether a discovered password is plaintext, encoded, encrypted, or stale.
* Remediate by removing answer files after installation and avoiding persistent secrets in deployment artifacts.
