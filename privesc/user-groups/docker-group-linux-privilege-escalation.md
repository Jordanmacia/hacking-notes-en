---
title: "docker Group Abuse | Linux Privilege Escalation"
description: >-
  User Group (Docker) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: users
layout:
  title:
    visible: true
---

# docker Group

## What It Is

Dangerous local group memberships can expose privileged resources without requiring a kernel exploit. Groups such as docker, lxd, adm, or proxy may grant host control, sensitive log access, or configuration paths useful for lateral movement and root escalation. This specific page focuses on **User Group (Docker)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
id
groups
```

## Examples
> In Docker, access to system resources is managed differently from a traditional operating system such as Linux. Docker uses concepts such as images, containers and volumes to encapsulate and execute applications in isolation.

With the low-privileged user **jordan**, we can **run Docker commands**:

<figure><img src="../../.gitbook/assets/Pasted image 20231127222341.png" alt=""><figcaption></figcaption></figure>

With the following command, we launch a Docker that ** stores root** user root:

```bash
docker run --rm -dit -v /:/mnt/root --name privesc ubuntu
```

We could also grant **suid permits** to Bash:

<figure><img src="../../.gitbook/assets/Pasted image 20231127223425.png" alt=""><figcaption></figcaption></figure>

When we go to the **/mnt/etc/shadow** file, we find the minced passwords:

<figure><img src="../../.gitbook/assets/Pasted image 20231127223154.png" alt=""><figcaption></figcaption></figure>
