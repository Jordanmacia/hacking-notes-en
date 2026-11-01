---
title: "RDP Cheat Sheet: Enumeration, Login and Pass-the-Hash"
description: "RDP security checks, domain or local login, desktop access and Restricted Admin authentication."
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
# RDP

<p><i class="fa-desktop" style="color:blue;">:desktop:</i> <strong>3389/TCP &amp; UDP</strong></p>

**Port details:** 3389/TCP and UDP; initial connection typically uses TCP

## Quick start

{% code title="Inspect NTLM metadata and supported security layers" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=3389
DOMAIN=LAB
USER=analyst
read -rsp 'Password: ' PASS; printf '\n'

nmap -sV -p "$PORT" --script rdp-ntlm-info,rdp-enum-encryption "$TARGET"
```
{% endcode %}


<details open>

<summary>Known credentials and desktop access</summary>

Some packages use `xfreerdp3`. For local accounts, use the computer name as domain. Verify the certificate. Authentication success does not establish remote-interactive logon rights.

{% code title="Validate one account without starting a desktop" overflow="wrap" %}
```bash
xfreerdp /v:"$TARGET:$PORT" /u:"$USER" /d:"$DOMAIN" /p:"$PASS" +auth-only
```
{% endcode %}

{% code title="Open an RDP desktop; enter the password when prompted" overflow="wrap" %}
```bash
xfreerdp /v:"$TARGET:$PORT" /u:"$USER" /d:"$DOMAIN" /dynamic-resolution
```
{% endcode %}

</details>

<details open>

<summary>Pass-the-Hash and legacy findings</summary>

Pass-the-Hash needs compatible Restricted Admin behavior and permitted administrative access. Research BlueKeep only for matching builds and patch levels; preauthentication metadata alone proves neither path.

{% code title="Use an NT hash when Restricted Admin and server policy allow it" overflow="wrap" %}
```bash
xfreerdp /v:"$TARGET:$PORT" /u:"$USER" /d:"$DOMAIN" /pth:NT_HASH
```
{% endcode %}

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| Credentials accepted but logon denied | Check Remote Desktop Users/administrator membership, logon rights and explicit deny policy. |
| NLA/CredSSP failure | Check domain resolution, account restrictions and the negotiated authentication method. |
| FreeRDP option not recognized | Use `xfreerdp /help` or `xfreerdp3 /help` for the installed major version. |

## References and next steps

- [FreeRDP command-line implementation](https://github.com/FreeRDP/FreeRDP/blob/master/client/common/cmdline.c)
- [Nmap RDP NTLM metadata](https://nmap.org/nsedoc/scripts/rdp-ntlm-info.html)
- [Nmap RDP encryption enumeration](https://nmap.org/nsedoc/scripts/rdp-enum-encryption.html)
- [Windows local access and privileges](../windows-vulnerabilities/README.md)
