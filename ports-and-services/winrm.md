---
title: "5985/5986 - WinRM"
description: "WinRM access using passwords, NT hashes and mapped client certificates."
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
  tags:
    visible: false
---

# 5985/5986 - WinRM

<p><i class="fa-windows" style="color:blue;">:windows:</i> <strong>5985 / 5986 TCP</strong></p>

<details open>

<summary>Listeners and passwords</summary>

{% code title="Identify HTTP and HTTPS listeners" overflow="wrap" %}
```bash
TARGET=192.0.2.10
USER=analyst

nmap -sV -p 5985,5986 "$TARGET"
```
{% endcode %}

{% code title="Connect over HTTP; password is prompted" overflow="wrap" %}
```bash
evil-winrm -i "$TARGET" -u "$USER"
```
{% endcode %}

{% code title="Connect over HTTPS" overflow="wrap" %}
```bash
evil-winrm -i "$TARGET" -u "$USER" -S -P 5986
```
{% endcode %}

</details>

<details open>

<summary>NT hashes and certificates</summary>

{% code title="Authenticate with an NT hash" overflow="wrap" %}
```bash
evil-winrm -i "$TARGET" -u "$USER" -H 'NT_HASH'
```
{% endcode %}

{% code title="Extract a PFX certificate and key with OpenSSL 3" overflow="wrap" %}
```bash
openssl pkcs12 -in account.pfx -clcerts -nokeys -out certificate.pem
openssl pkcs12 -in account.pfx -nocerts -out private-key.pem -noenc
chmod 600 private-key.pem
```
{% endcode %}

{% code title="Connect with a mapped client certificate" overflow="wrap" %}
```bash
evil-winrm -i "$TARGET" -S -P 5986 -c certificate.pem -k private-key.pem
```
{% endcode %}

The HTTPS listener must enable certificate authentication and map the certificate to an account. Older OpenSSL versions use -nodes instead of -noenc. Remove the extracted unencrypted key when finished.

</details>
