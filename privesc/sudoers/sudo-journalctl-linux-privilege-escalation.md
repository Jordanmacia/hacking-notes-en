---
title: "Sudo journalctl Abuse | Linux Privilege Escalation"
description: >-
  Sudo (journalctl) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: terminal
layout:
  title:
    visible: true
---

# Sudo journalctl

## What It Is

Sudoers privilege escalation starts with the commands a user can run through `sudo`. Misconfigured binaries, unsafe script arguments, symlink handling, and vulnerable sudo versions can turn limited sudo rights into a root shell. This specific page focuses on **Sudo (journalctl)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
sudo -l
sudo --version
```

## Examples

## journalctl Exploitation

{% hint style="info" %}
We found a script, `server-stats.sh`, in the `/bin` directory. This script is configured to execute the `/usr/bin/journalctl` command with sudo privileges. This means that we can use this command to get root privileges
{% endhint %}

<figure><img src="../../.gitbook/assets/image (1141).png" alt=""><figcaption></figcaption></figure>

**Search for the GTFOBins technique:**

* By consulting GTFOBins, we discover that `journalctl` can be used to raise privileges by launching a shell command.

{% embed url="https://gtfobins.github.io/gtfobins/journalctl/" %}

<figure><img src="../../.gitbook/assets/{8538B02D-B4A2-4564-8B19-6F13D68A4D62}.png" alt=""><figcaption></figcaption></figure>

**Conditions for implementation:**

To trigger this operation, the terminal window size must be limited to enable the `less` pagination mode in `journalctl`. This mode allows shell commands to be executed via `!`.

```bash
/usr/bin/sudo /usr/bin/journalctl -n5 -unostromo.service
```

<figure><img src="../../.gitbook/assets/image (1142).png" alt=""><figcaption></figcaption></figure>

Once in `less` mode, between the following command to get a root shell:

```bash
!/bin/sh
```

<figure><img src="../../.gitbook/assets/image (1143).png" alt=""><figcaption></figcaption></figure>
