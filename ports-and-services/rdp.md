---
title: "3389 - RDP"
description: "RDP security metadata, known-account login and Restricted Admin authentication."
icon: desktop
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
  tags:
    visible: false
---

# 3389 - RDP

<p><i class="fa-desktop" style="color:blue;">:desktop:</i> <strong>3389/TCP &amp; UDP</strong></p>

<details open>

<summary>Enumeration</summary>

{% code title="Inspect RDP metadata and security layers" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=3389
DOMAIN=LAB
USER=analyst

nmap -sV -p "$PORT" --script rdp-ntlm-info,rdp-enum-encryption "$TARGET"
```
{% endcode %}

</details>

<details open>

<summary>Authenticate and connect</summary>

{% code title="Validate a known account without a desktop" overflow="wrap" %}
```bash
read -rsp 'Password: ' PASS; printf '\n'
xfreerdp /v:"$TARGET:$PORT" /u:"$USER" /d:"$DOMAIN" /p:"$PASS" +auth-only
```
{% endcode %}

{% code title="Open a desktop with a password prompt" overflow="wrap" %}
```bash
xfreerdp /v:"$TARGET:$PORT" /u:"$USER" /d:"$DOMAIN" /dynamic-resolution
```
{% endcode %}

Some packages use xfreerdp3. For local accounts use the target computer name as domain. Authentication alone does not establish remote-interactive logon rights.

</details>

<details open>

<summary>Pass-the-Hash</summary>

{% code title="Use an NT hash with Restricted Admin" overflow="wrap" %}
```bash
xfreerdp /v:"$TARGET:$PORT" /u:"$USER" /d:"$DOMAIN" /pth:NT_HASH
```
{% endcode %}

Needs compatible Restricted Admin behavior and a permitted administrative account.

</details>
