---
title: "Docker Toolbox Default Credentials and Container Escape"
description: >-
  Docker Escape (Docker Toolbox Default Credentials) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: docker
layout:
  title:
    visible: true
---

# Docker Toolbox Credentials

## What It Is

Docker escape paths abuse container misconfiguration, mounted host resources, default credentials, reused passwords, or excessive container privileges. The objective is to move from the container context to host-level access. This specific page focuses on **Docker Escape (Docker Toolbox Default Credentials)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
id
cat /proc/1/cgroup
mount
ls -la /var/run/docker.sock 2>/dev/null
```

## Examples

{% hint style="info" %}
During reconnaissance, we identified that our Windows machine was not directly accessible. However, we were able to connect to a Windows machine contained in a Docker container, with the IP address `172.17.0.2` and the `172.17.0.1` gateway. We will now try to pivot through this container and escalate privileges our privileges.
{% endhint %}

<figure><img src="../../.gitbook/assets/{3258557B-B4F2-4243-A48E-27558C95013C}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (1039).png" alt=""><figcaption></figcaption></figure>

### **SSH port verification**

First, we need to check whether the SSH (22) port is open on the Docker gateway (172.17.0.1). Use a simple command for this:

```bash
echo ' ' > /dev/tcp/172.17.0.1/22 && echo "[+] SSH Open" || echo "[-] SSH Closed"
```

Port 22 is open, which means we can try an SSH connection to the machine in the container.

<figure><img src="../../.gitbook/assets/{EAD9A15E-3058-4E82-9767-81350E98F8C8}.png" alt=""><figcaption></figcaption></figure>

#### **Log in with the default Docker Toolbox logins**

The default IDs for Docker Toolbox are:

* **User**: `docker`
* **Password** : `tcuser`

We now try to connect to the container via SSH using this information. Once connected to the machine, we notice that we have access to the container root with user `docker`.

<figure><img src="../../.gitbook/assets/image (1040).png" alt=""><figcaption></figcaption></figure>
