---
title: SMB Enumeration
description: >-
  SMB share, identity, signing and access checks with smbclient, rpcclient and Nmap.
icon: radio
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

# SMB Enumeration

{% hint style="info" %}
**What is SMB Enumeration?**

SMB enumeration maps Windows or Samba file services, available shares and access boundaries. Anonymous sessions, authenticated sessions and server-side permissions can expose different results; a share name alone does not prove that its files are readable.
{% endhint %}

Replace the example IP and domain with the server under review. Authenticated commands prompt for a password instead of embedding it in shell history.

<details open>

<summary>Protocol & Shares</summary>

{% code title="Identify SMB service and signing policy" overflow="wrap" %}
```bash
nmap -p139,445 --script smb-protocols,smb2-security-mode 192.0.2.10
```
{% endcode %}

{% code title="List shares through an anonymous session" overflow="wrap" %}
```bash
smbclient -L //192.0.2.10 -N
```
{% endcode %}

{% code title="List shares using a domain identity" overflow="wrap" %}
```bash
smbclient -L //192.0.2.10 -U 'DEMO/user'
```
{% endcode %}

{% code title="Query SMB share metadata with NSE" overflow="wrap" %}
```bash
nmap -p445 --script smb-enum-shares 192.0.2.10
```
{% endcode %}

</details>

<details open>

<summary>Share Access</summary>

{% code title="Connect to a share without a password" overflow="wrap" %}
```bash
smbclient //192.0.2.10/public -N
```
{% endcode %}

{% code title="List share content through an authenticated session" overflow="wrap" %}
```bash
smbclient //192.0.2.10/docs -U 'DEMO/user' -c 'ls'
```
{% endcode %}

{% code title="Inspect a file's ACL without downloading it" overflow="wrap" %}
```bash
smbcacls //192.0.2.10/docs report.txt -U 'DEMO/user'
```
{% endcode %}

</details>

<details open>

<summary>RPC Identity & Policy</summary>

{% code title="Test anonymous RPC server information" overflow="wrap" %}
```bash
rpcclient -U '' -N 192.0.2.10 -c 'srvinfo'
```
{% endcode %}

{% code title="Enumerate domain users when RPC policy permits it" overflow="wrap" %}
```bash
rpcclient -U 'DEMO/user' 192.0.2.10 -c 'enumdomusers'
```
{% endcode %}

{% code title="Inspect password and lockout policy via RPC" overflow="wrap" %}
```bash
rpcclient -U 'DEMO/user' 192.0.2.10 -c 'getdompwinfo'
```
{% endcode %}

{% code title="Enumerate available domains" overflow="wrap" %}
```bash
rpcclient -U 'DEMO/user' 192.0.2.10 -c 'enumdomains'
```
{% endcode %}

</details>
