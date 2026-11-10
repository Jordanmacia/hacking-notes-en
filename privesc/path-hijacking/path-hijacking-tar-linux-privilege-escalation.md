---
title: "tar PATH Hijacking | Linux Privilege Escalation"
description: >-
  PATH Hijacking (tar) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: route
layout:
  title:
    visible: true
---

# tar PATH Hijacking

## What It Is

PATH hijacking abuses privileged programs or scripts that call commands without absolute paths. If the attacker controls a directory earlier in `PATH`, the privileged process can execute the attacker's binary. This specific page focuses on **PATH Hijacking (tar)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
echo $PATH
strings <binary> | head
ltrace <binary> 2>/dev/null
```

## Examples
**Binar Search with SUID Permissions**

```bash
find / -perm -4000 2>/dev/null
```

Outcome: An interesting binary file was found:/
/&#xNAN;**`/usr/bin/pandora_backup`**.

<figure><img src="../../.gitbook/assets/image (974).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (975).png" alt=""><figcaption></figcaption></figure>

**Binary analysis with `ltrace`**

To understand how binary works, we used **`ltrace`** (a system call tracking tool) to observe system calls made by this binary:

```bash
ltrace /usr/bin/pandora_backup
```

This allowed us to find that the binary executed the **`tar`** command without using an absolute path for the executable, which creates a potential vulnerability. In other words, if we modify our **`PATH`** to include a directory containing a malicious executable called `tar`, it would be executed instead of the original.

<figure><img src="../../.gitbook/assets/image (977).png" alt=""><figcaption></figcaption></figure>

**Operation via diversion of PATH**

**Created a malicious `tar` file:** We created a file named `tar` in the `/tmp/` directory with execution permissions **SUID**. This file contains a command to open a bash shell with elevated privileges:

```bash
chmod 4777 /bin/bash
```

**Change of variable `PATH`:** To force the system to use our malicious version of `tar`, we modified the variable `PATH` to prioritise the directory `/tmp/`

```bash
export PATH=/tmp/:$PATH
```

<figure><img src="../../.gitbook/assets/image (978).png" alt=""><figcaption></figcaption></figure>

**Execution of Vulnerable binary:** After modifying the `PATH`, we executed the binary **`pandora_backup`**:

<figure><img src="../../.gitbook/assets/image (979).png" alt=""><figcaption></figcaption></figure>

Thanks to executing our modified version of `tar`, a Bash shell with elevated privileges has been opened, giving us `root` access.
