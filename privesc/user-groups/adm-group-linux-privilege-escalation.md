---
description: >-
  User Group (adm) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: users
---

# User Group (adm) - Linux Privilege Escalation

## What It Is

Dangerous local group memberships can expose privileged resources without requiring a kernel exploit. Groups such as docker, lxd, adm, or proxy may grant host control, sensitive log access, or configuration paths useful for lateral movement and root escalation. This specific page focuses on **User Group (adm)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
id
groups
```

## Examples
> The adm group usually has permissions to access system logs in the /var/log directory and other resources related to system administration.

With **find** we search for all server logs:

```bash
find /var/log -group adm 2>/dev/null
```

<figure><img src="../../.gitbook/assets/Pasted image 20231127224142.png" alt=""><figcaption></figcaption></figure>

We find that we have access to newspapers, for example, from**apache2**:

<figure><img src="../../.gitbook/assets/Pasted image 20231127224031.png" alt=""><figcaption></figcaption></figure>

Souvent, ces documents peuvent contenir des **informations confidentielles** :

<figure><img src="../../.gitbook/assets/Pasted image 20231127224359.png" alt=""><figcaption></figcaption></figure>
