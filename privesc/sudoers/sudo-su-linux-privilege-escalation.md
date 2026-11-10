---
title: "Sudo su Permissions | Linux Privilege Escalation"
description: >-
  Sudo (su) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: terminal
layout:
  title:
    visible: true
---

# Sudo su

## What It Is

Sudoers privilege escalation starts with the commands a user can run through `sudo`. Misconfigured binaries, unsafe script arguments, symlink handling, and vulnerable sudo versions can turn limited sudo rights into a root shell. This specific page focuses on **Sudo (su)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
sudo -l
sudo --version
```

## Examples
**Sudo Group:** By checking the user groups, we find that the user "pi" belongs to the sudo group. Since we already know his password, we can get root privileges.

```bash
id
```

<figure><img src="../../.gitbook/assets/image (991).png" alt=""><figcaption></figcaption></figure>

Then we run `sudo su` and enter the user password "pi":

```bash
sudo su
```
