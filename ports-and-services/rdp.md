---
title: "RDP Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Inspect the RDP endpoint, validate a known account and open a desktop with the correct domain and certificate expectations."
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

**Default ports:** 3389/TCP and UDP; initial connection typically uses TCP

Inspect the RDP endpoint, validate a known account and open a desktop with the correct domain and certificate expectations.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=3389
DOMAIN=LAB
USER=analyst
read -rsp 'Password: ' PASS; printf '\n'
```
{% endcode %}


{% code title="Inspect NTLM metadata and supported security layers" overflow="wrap" %}
```bash
nmap -sV -p "$PORT" --script rdp-ntlm-info,rdp-enum-encryption "$TARGET"
```
{% endcode %}


<details open>

<summary>Known credentials and desktop access</summary>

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


FreeRDP 3 packages may name the binary `xfreerdp3`. For a local account use the target computer name as the domain. Inspect the certificate prompt and verify its identity. Successful authentication does not guarantee the account has remote-interactive logon rights.

</details>

<details open>

<summary>Pass-the-Hash and legacy findings</summary>

{% code title="Use an NT hash when Restricted Admin and server policy allow it" overflow="wrap" %}
```bash
xfreerdp /v:"$TARGET:$PORT" /u:"$USER" /d:"$DOMAIN" /pth:NT_HASH
```
{% endcode %}


FreeRDP Pass-the-Hash uses Restricted Admin behavior and needs a compatible, permitted administrative context. Do not interpret a normal RDP listener as evidence that this works.

BlueKeep research belongs only to matching legacy builds and patch levels. OS metadata from a preauthentication probe is a lead, not proof of a vulnerability. Keep exploit-specific procedures in their case studies.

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
