---
title: "Sudo awk Abuse | Linux Privilege Escalation"
description: >-
  Sudo (awk) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: terminal
layout:
  title:
    visible: true
---

# Sudo awk

## What It Is

Sudoers privilege escalation starts with the commands a user can run through `sudo`. Misconfigured binaries, unsafe script arguments, symlink handling, and vulnerable sudo versions can turn limited sudo rights into a root shell. This specific page focuses on **Sudo (awk)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
sudo -l
sudo --version
```

## Examples

Run **sudo -l** to inspect the sudo policy:

```bash
sudo -l
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231119223515.png" alt=""><figcaption></figcaption></figure></div>

If we run with **sudo awk** and accept it, it means that it will not request a password and executes the command as root:

<figure><img src="../../.gitbook/assets/Pasted image 20231119223759.png" alt=""><figcaption></figcaption></figure>

Search [GTFOBins](https://gtfobins.github.io/) and filter by **awk**:

<figure><img src="../../.gitbook/assets/Pasted image 20231119224104.png" alt=""><figcaption></figcaption></figure>

Finally, if we execute the following command, we will get a **sh as root**:

<figure><img src="../../.gitbook/assets/Pasted image 20231119224238.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/Pasted image 20231119224002.png" alt=""><figcaption></figcaption></figure>
