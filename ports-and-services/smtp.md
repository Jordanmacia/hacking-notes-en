---
title: "SMTP Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Identify mail capabilities, distinguish mailbox enumeration from relay behavior, and validate authentication without sending unnecessary messages."
icon: envelope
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
# SMTP

**Default ports:** 25/TCP server delivery; 587/TCP submission/STARTTLS; 465/TCP implicit TLS

Identify mail capabilities, distinguish mailbox enumeration from relay behavior, and validate authentication without sending unnecessary messages.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
HOST=mail.lab.example
USER=analyst
```
{% endcode %}


{% code title="Identify SMTP capabilities and NTLM metadata where supported" overflow="wrap" %}
```bash
nmap -sV -p 25,465,587 --script smtp-commands,smtp-ntlm-info "$TARGET"
```
{% endcode %}


<details open>

<summary>TLS and authentication</summary>

{% code title="Inspect STARTTLS on submission" overflow="wrap" %}
```bash
openssl s_client -starttls smtp -connect "$TARGET:587" -servername "$HOST" </dev/null
```
{% endcode %}


{% code title="Inspect implicit TLS on port 465" overflow="wrap" %}
```bash
openssl s_client -connect "$TARGET:465" -servername "$HOST" </dev/null
```
{% endcode %}


{% code title="Authenticate over STARTTLS and quit before submitting mail" overflow="wrap" %}
```bash
swaks --server "$HOST" --port 587 --tls --auth LOGIN --auth-user "$USER" --quit-after AUTH
```
{% endcode %}


Resolve `$HOST` to the target first. Swaks prompts for an unspecified password. Advertised AUTH mechanisms do not prove that a specific account is allowed to submit mail.

</details>

<details open>

<summary>Mailbox enumeration and relay checks</summary>

{% code title="Check one known mailbox name with VRFY" overflow="wrap" %}
```bash
printf 'EHLO audit.lab.example\r\nVRFY analyst\r\nQUIT\r\n' | nc -nv "$TARGET" 25
```
{% endcode %}


A 252 response is inconclusive; a server may deliberately hide mailbox validity. Compare a known name with one impossible name rather than treating every response as a user.

{% code title="Check acceptance of an external recipient without sending DATA" overflow="wrap" %}
```bash
swaks --server "$TARGET" --port 25 --from audit@sender.example --to audit@recipient.example --quit-after RCPT
```
{% endcode %}


Replace both addresses with approved external test domains. RCPT acceptance is a relay lead, not proof of final delivery. Complete a controlled delivery only when that is part of the test; a rejection after DATA can change the conclusion. POP3 and IMAP mailbox access are separate protocols.

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| 530 authentication required | Check submission versus server-delivery port and the advertised AUTH flow. |
| STARTTLS unavailable | Check port 465 implicit TLS and whether STARTTLS is actually advertised. |
| Every VRFY reply looks valid | The server may use generic responses; stop treating the response as enumeration evidence. |

## References and next steps

- [Swaks reference](https://www.jetmore.org/john/code/swaks/latest/doc/ref.txt)
- [Nmap SMTP relay test semantics](https://nmap.org/nsedoc/scripts/smtp-open-relay.html)
- [Nmap SMTP capabilities](https://nmap.org/nsedoc/scripts/smtp-commands.html)
- [Mail-service case study: Solidstate](../hackthebox/linux-medium/solidstate-hackthebox-writeup.md)
