---
description: >-
  Active Directory security notes for Extraction of LSASS and SAM on Windows, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Extraction of LSASS and SAM on Windows

### Execution in the lab

In the lab, we open several PowerShell sessions:

* two sessions with a local administrator;
* a session with a domain administrator.

<figure><img src="../../.gitbook/assets/{F97C5D39-C7C3-4FB7-9D35-91D6C6B0DF0B}.png" alt=""><figcaption></figcaption></figure>

Then, we launch the tool from a local administrator PowerShell:

```bash
.\mimikats.exe
```

<figure><img src="../../.gitbook/assets/{5FA0A2F7-2F2D-4D33-88A3-3A77A6B505B3}.png" alt=""><figcaption></figcaption></figure>

### Show session information

In the tool:

```powershell
sekurlsa::logonpasswords
```

This command displays information related to authentication sessions present in memory.

Depending on the context, we can see information like:

* connected users;
* domain;
* authentication type;
* hashes ;
* Kerberos-related tickets or items;
* interactive or network sessions.

<figure><img src="../../.gitbook/assets/image (3298).png" alt=""><figcaption></figcaption></figure>

### Crack an NTLM hash

If an NTLM hash is retrieved from the lab, it can be tested with John:

```bash
john --format=NT admin.hash
```

This helps illustrate the risk of weak or reused passwords.

<figure><img src="../../.gitbook/assets/{5281B1A9-6539-479E-B32F-E7940E736221}.png" alt=""><figcaption></figcaption></figure>
