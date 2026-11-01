---
title: "22 - SSH"
description: "SSH authentication, private keys, file access and credential checks."
icon: terminal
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

# 22 - SSH

<p><i class="fa-terminal" style="color:green;">:terminal:</i> <strong>22/TCP</strong></p>

<details open>

<summary>Enumeration</summary>

{% code title="Identify SSH and host keys" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=22
USER=analyst

nmap -sV -p "$PORT" --script ssh-hostkey "$TARGET"
```
{% endcode %}

{% code title="Check methods offered for a known username" overflow="wrap" %}
```bash
nmap -p "$PORT" --script ssh-auth-methods --script-args "ssh.user=$USER" "$TARGET"
```
{% endcode %}

</details>

<details open>

<summary>Passwords and private keys</summary>

{% code title="Log in with a password prompt" overflow="wrap" %}
```bash
ssh -p "$PORT" "$USER@$TARGET"
```
{% endcode %}

{% code title="Use a recovered private key" overflow="wrap" %}
```bash
chmod 600 id_rsa
ssh -p "$PORT" -i ./id_rsa -o IdentitiesOnly=yes "$USER@$TARGET"
```
{% endcode %}

Verify the host-key fingerprint. Offered authentication methods do not prove that the username exists.

</details>

<details open>

<summary>Files and credential checks</summary>

{% code title="Download a selected file" overflow="wrap" %}
```bash
scp -P "$PORT" -i ./id_rsa "$USER@$TARGET:/tmp/report.txt" ./report.txt
```
{% endcode %}

{% code title="Test one account against a short password list" overflow="wrap" %}
```bash
hydra -l "$USER" -P passwords.txt -s "$PORT" -t 2 -f "$TARGET" ssh
```
{% endcode %}

Set an attempt budget from the account lockout policy.

</details>
