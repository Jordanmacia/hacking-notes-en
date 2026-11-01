---
title: "WinRM Cheat Sheet: Passwords, Hashes and Certificates"
description: "WinRM access over HTTP or HTTPS using passwords, NT hashes and mapped client certificates."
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
# WinRM

<p><i class="fa-windows" style="color:blue;">:windows:</i> <strong>5985 / 5986 TCP</strong></p>

**Port details:** 5985/TCP HTTP; 5986/TCP HTTPS

## Quick start

{% code title="Identify WinRM listeners and the WSMan endpoint" overflow="wrap" %}
```bash
TARGET=192.0.2.10
USER=analyst

nmap -sV -p 5985,5986 "$TARGET"
curl -i "http://$TARGET:5985/wsman"
```
{% endcode %}

A 401 or method-related response can identify an endpoint; it does not grant a shell. HTTPS is a separate listener, not just a different destination port.

<details open>

<summary>Passwords and NT hashes</summary>

Use the correct local/domain identity. Valid SMB credentials do not grant WinRM automatically; endpoint ACLs, groups and local-account filtering matter.

{% code title="Connect over HTTP; password is prompted when omitted" overflow="wrap" %}
```bash
evil-winrm -i "$TARGET" -u "$USER"
```
{% endcode %}

{% code title="Connect over HTTPS with its listener selected explicitly" overflow="wrap" %}
```bash
evil-winrm -i "$TARGET" -u "$USER" -S -P 5986
```
{% endcode %}

{% code title="Authenticate with an NT hash" overflow="wrap" %}
```bash
evil-winrm -i "$TARGET" -u "$USER" -H 'NT_HASH'
```
{% endcode %}

</details>

<details open>

<summary>Client certificate authentication</summary>

OpenSSL 3 uses -noenc; older versions use -nodes. Protect and remove the extracted unencrypted key. The HTTPS listener must enable certificate authentication and map the certificate to an account; possessing a certificate alone is insufficient.

{% code title="Extract the certificate and private key from a PFX" overflow="wrap" %}
```bash
openssl pkcs12 -in account.pfx -clcerts -nokeys -out certificate.pem
openssl pkcs12 -in account.pfx -nocerts -out private-key.pem -noenc
chmod 600 private-key.pem
```
{% endcode %}

{% code title="Connect with the mapped certificate over HTTPS" overflow="wrap" %}
```bash
evil-winrm -i "$TARGET" -S -P 5986 -c certificate.pem -k private-key.pem
```
{% endcode %}

</details>

<details open>

<summary>Remote identity and session use</summary>

Confirm the remote identity and token. Evil-WinRM upload/download are client commands, not PowerShell cmdlets.

{% code title="PowerShell: confirm the remote context" overflow="wrap" %}
```powershell
whoami
whoami /groups
whoami /priv
$ExecutionContext.SessionState.LanguageMode
```
{% endcode %}

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| WinRMAuthorizationError | Check credential scope, endpoint permission, account groups and local-account filtering. |
| Connection fails on 5986 | Use `-S` and inspect the HTTPS listener and TLS configuration. |
| PFX extraction reports unsupported legacy cipher | Inspect the PFX; OpenSSL 3 may need `-legacy` for that old bundle, not for every extraction. |

## References and next steps

- [Evil-WinRM usage and authentication options](https://github.com/Hackplayers/evil-winrm)
- [Microsoft WinRM listeners](https://learn.microsoft.com/en-us/windows/win32/winrm/installation-and-configuration-for-windows-remote-management)
- [OpenSSL PKCS12 options](https://docs.openssl.org/3.0/man1/openssl-pkcs12/)
- [Certificate authentication: Timelapse](../hackthebox/windows-easy/timelapse-hackthebox-writeup.md)
- [Credential reuse and WinRM: Cicada](../hackthebox/windows-easy/cicada-hackthebox-writeup.md)
- [Windows privilege escalation](../windows-vulnerabilities/README.md)
