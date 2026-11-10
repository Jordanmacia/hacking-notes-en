---
title: "pspy64 Process and Cron Enumeration | Linux Privilege Escalation"
description: >-
  pspy64 Tool notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: clock
layout:
  title:
    visible: true
---

# pspy64

## What It Is

Cron jobs create privilege escalation paths when recurring root tasks execute writable scripts, unsafe relative paths, or vulnerable processors. The key is to prove that a low-privileged user controls something that a privileged scheduled task will run. This specific page focuses on **pspy64 Tool** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
cat /etc/crontab
ls -la /etc/cron.*
systemctl list-timers --all
```

## Examples

## pspy64 Tool

The tool [pspy64](https://github.com/DominicBreuker/pspy/releases) automatically detects cron jobs. **Pspy** is a command line tool that monitors tasks running in the background on a Unix/Linux system and displays new tasks that are being launched.

<figure><img src="../../.gitbook/assets/Pasted image 20231121235910.png" alt=""><figcaption></figcaption></figure>
