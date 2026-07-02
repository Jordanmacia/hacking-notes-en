---
description: >-
  Active Directory security notes for Observing sessions with LogonSessions, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Observing sessions with LogonSessions

From a PowerShell launched on the machine, you can execute:

```bash
./logonsession64.exe
```

In the lab, we can observe that certain information linked to users in the domain is present in memory, for example in the form of a session:

```bash
Cached Interactive
```

This indicates that a user has already authenticated on the machine and that Windows retains some information necessary for the session to function.

<figure><img src="../../.gitbook/assets/{1E889706-DAAC-468A-997A-15DAC5F80399}.png" alt=""><figcaption></figcaption></figure>
