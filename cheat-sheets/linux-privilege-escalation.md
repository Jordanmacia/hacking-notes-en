---
title: Linux Privilege Escalation
description: >-
  Linux privilege paths through sudo rules, file permissions, capabilities, services and scheduled tasks.
icon: windows
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Linux Privilege Escalation

{% hint style="info" %}
**What is Linux Privilege Escalation?**

Linux privilege escalation crosses a user or service boundary through misconfiguration or a vulnerable component. Useful leads include privileged executables, writable files consumed by privileged jobs and delegated command rights. Verify ownership, execution context and actual write access before treating a discovery as an escalation path.
{% endhint %}

Enumeration output must be interpreted with the effective UID, groups and namespace context. Kernel version strings alone do not establish exploitability.

<details open>

<summary>Identity & Delegated Rights</summary>

{% code title="Inspect effective identity and group memberships" overflow="wrap" %}
```bash
id
groups
```
{% endcode %}

{% code title="Inspect sudo rules and their argument restrictions" overflow="wrap" %}
```bash
sudo -l
```
{% endcode %}

{% code title="Inspect OS and kernel versions" overflow="wrap" %}
```bash
uname -a
cat /etc/os-release
```
{% endcode %}

{% code title="Review environment and executable search path" overflow="wrap" %}
```bash
printf '%s\n' "$PATH"
printenv
```
{% endcode %}

</details>

<details open>

<summary>File & Capability Boundaries</summary>

{% code title="Locate SUID files on the current filesystem" overflow="wrap" %}
```bash
find / -xdev -type f -perm -4000 -ls 2>/dev/null
```
{% endcode %}

{% code title="Locate SGID files on the current filesystem" overflow="wrap" %}
```bash
find / -xdev -type f -perm -2000 -ls 2>/dev/null
```
{% endcode %}

{% code title="Inspect file capabilities" overflow="wrap" %}
```bash
getcap -r /usr /bin /sbin /opt 2>/dev/null
```
{% endcode %}

{% code title="Inspect permissions across every component of a service path" overflow="wrap" %}
```bash
namei -l /opt/demo/service.sh
```
{% endcode %}

{% code title="Find writable files within a relevant application directory" overflow="wrap" %}
```bash
find /opt/demo -type f -writable -ls 2>/dev/null
```
{% endcode %}

</details>

<details open>

<summary>Services & Scheduled Execution</summary>

{% code title="Inspect active system services" overflow="wrap" %}
```bash
systemctl list-units --type=service --state=running
```
{% endcode %}

{% code title="Read a service's command and privilege configuration" overflow="wrap" %}
```bash
systemctl cat demo.service
systemctl show demo.service -p User -p Group -p ExecStart
```
{% endcode %}

{% code title="Inspect scheduled jobs and timer activation" overflow="wrap" %}
```bash
cat /etc/crontab
systemctl list-timers --all
```
{% endcode %}

{% code title="Inspect processes and their effective users" overflow="wrap" %}
```bash
ps -eo user,pid,ppid,args --sort=user
```
{% endcode %}

</details>
