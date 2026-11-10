---
title: "Sudo ALL:ALL Misconfiguration | Linux Privilege Escalation"
description: >-
  Sudo (ALL:ALL) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: terminal
layout:
  title:
    visible: true
---

# Sudo ALL:ALL

## What It Is

Sudoers privilege escalation starts with the commands a user can run through `sudo`. Misconfigured binaries, unsafe script arguments, symlink handling, and vulnerable sudo versions can turn limited sudo rights into a root shell. This specific page focuses on **Sudo (ALL:ALL)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
sudo -l
sudo --version
```

## Examples
With the following command, we check the `sudo` permissions:

```bash
sudo -l 
```

<figure><img src="../../.gitbook/assets/image (2755).png" alt=""><figcaption></figcaption></figure>

If we see that `www-data` can execute any command as any user (`(ALL : ALL) ALL`), then we can run a root shell with:

```bash
sudo /bin/bash -p
```

<figure><img src="../../.gitbook/assets/image (2756).png" alt=""><figcaption></figcaption></figure>
