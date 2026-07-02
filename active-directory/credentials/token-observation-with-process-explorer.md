---
description: >-
  Active Directory security notes for Observing tokens with Process Explorer, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Observing tokens with Process Explorer

#### Launch Process Explorer

We launch Process Explorer in an administrator PowerShell session:

```powershell
./procexp64.exe
```

Then, we also open a `cmd` without administrator rights.

This allows us to compare:

* high process;
* a non-high process;
* the associated tokens;
* the privileges available.

<figure><img src="../../.gitbook/assets/image (3295).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (3296).png" alt=""><figcaption></figcaption></figure>

#### Check the token of a process

In Process Explorer:

```bash
Process -> Properties -> Security
```

In this tab, you can see:

* the user associated with the process;
* groups;
* privileges;
* the level of integrity;
* the logon session.

#### Example in the lab

Examples of observed logon sessions:

```bash
Administrator : Logon session 9d72b1
user1          : Logon session 955ec3
```

This shows that each session has its own security context.

<figure><img src="../../.gitbook/assets/image (3297).png" alt=""><figcaption></figcaption></figure>
