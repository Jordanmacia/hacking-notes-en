---
title: "Writable /etc/passwd Abuse | Linux Privilege Escalation"
description: >-
  Permission Management (/etc/passwd) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: shield-halved
layout:
  title:
    visible: true
---

# Writable /etc/passwd

## What It Is

Permission-based privilege escalation abuses writable files, weak ownership, exposed secrets, or sensitive paths that should only be controlled by root. Small permission mistakes can become direct root access when they affect authentication files or privileged execution paths. This specific page focuses on **Permission Management (/etc/passwd)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
find / -writable 2>/dev/null
ls -la /etc/passwd /etc/shadow 2>/dev/null
```

## Examples
If we filter the files with the ** writeability** of the system, then the  /etc/passwd 

```bash
find / -writable 2>/dev/null
```

<figure><img src="../../.gitbook/assets/Pasted image 20231125003224.png" alt=""><figcaption></figcaption></figure>

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231125002628.png" alt=""><figcaption></figcaption></figure></div>

With **openssl**, if we create a password, it returns it to SSL format

```bash
openssl passwd
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231125002939.png" alt=""><figcaption></figcaption></figure></div>

We paste this string on the root user and the system will read it from /etc/passwd before /etc/shadow:

<figure><img src="../../.gitbook/assets/Pasted image 20231125003422.png" alt=""><figcaption></figcaption></figure>
