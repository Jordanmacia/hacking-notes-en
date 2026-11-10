---
title: "SUID Base64 File Reads | Linux Privilege Escalation"
description: >-
  SUID (Base64) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: id-card
layout:
  title:
    visible: true
---

# SUID Base64

## What It Is

SUID binaries execute with the privileges of their owner, often root. A vulnerable, outdated, or overly flexible SUID binary can read protected files, spawn a privileged shell, or execute attacker-controlled code. This specific page focuses on **SUID (Base64)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
find / -perm -4000 -type f 2>/dev/null
```

## Examples
### Base64 Example

Search [GTFOBins](https://gtfobins.github.io/) and filter by **Base64**:

<figure><img src="../../.gitbook/assets/Pasted image 20231120233713.png" alt=""><figcaption></figcaption></figure>

If we try to view the file with **cat**, we do not have permissions, but if we **convert to Base64** the file then reconvert it, we can see the content:

<figure><img src="../../.gitbook/assets/Pasted image 20231120232307.png" alt=""><figcaption></figcaption></figure>
