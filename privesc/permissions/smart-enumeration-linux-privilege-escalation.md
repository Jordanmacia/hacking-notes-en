---
title: "Smart Enumeration: Linux Privilege Escalation Discovery"
description: >-
  Smart Enumeration Tool notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: magnifying-glass
layout:
  title:
    visible: true
---

# Smart Enumeration

## What It Is

Permission-based privilege escalation abuses writable files, weak ownership, exposed secrets, or sensitive paths that should only be controlled by root. Small permission mistakes can become direct root access when they affect authentication files or privileged execution paths. This specific page focuses on **Smart Enumeration Tool** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
find / -writable 2>/dev/null
ls -la /etc/passwd /etc/shadow 2>/dev/null
```

## Examples
{% embed url="https://github.com/diego-treitos/linux-smart-enumeration" %}

> LSE is designed to be easy to use and provides a clear and readable output to facilitate identification of security issues. The tool uses standard Linux commands and runs on the command line, meaning no additional software is required. In addition, it lists a wide range of system information, including users, groups, services, open ports, planned tasks, file authorizations, environment variables and firewall configurations, among others.

<figure><img src="../../.gitbook/assets/Pasted image 20231125004352.png" alt=""><figcaption></figcaption></figure>

It detects that there is a possible vulnerability via /etc/passwd:

<figure><img src="../../.gitbook/assets/Pasted image 20231125004420.png" alt=""><figcaption></figcaption></figure>
