---
title: "SMTP Cheat Sheet: TLS, Authentication and Relay Checks"
description: "SMTP capabilities, TLS, mailbox enumeration, authenticated access and relay checks."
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

<p><i class="fa-envelope" style="color:orange;">:envelope:</i> <strong>25 / 465 / 587 TCP</strong></p>

**Port details:** 25/TCP server delivery; 587/TCP submission/STARTTLS; 465/TCP implicit TLS

## Quick start

{% code title="Identify SMTP capabilities and NTLM metadata where supported" overflow="wrap" %}
```bash
TARGET=192.0.2.10
HOST=mail.lab.example
USER=analyst

nmap -sV -p 25,465,587 --script smtp-commands,smtp-ntlm-info "$TARGET"
```
{% endcode %}


<details open>

<summary>TLS and authentication</summary>

Resolve `$HOST` first. Swaks prompts for an omitted password. Advertised AUTH mechanisms do not establish account permission to submit mail.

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

</details>

<details open>

<summary>Mailbox enumeration and relay checks</summary>

Compare known and impossible mailbox names; 252 is inconclusive. Replace relay-test addresses with approved external domains. RCPT acceptance is a lead; final DATA acceptance and controlled delivery determine delivery behavior. POP3/IMAP access is separate.

{% code title="Check one known mailbox name with VRFY" overflow="wrap" %}
```bash
printf 'EHLO audit.lab.example\r\nVRFY analyst\r\nQUIT\r\n' | nc -nv "$TARGET" 25
```
{% endcode %}

{% code title="Check acceptance of an external recipient without sending DATA" overflow="wrap" %}
```bash
swaks --server "$TARGET" --port 25 --from audit@sender.example --to audit@recipient.example --quit-after RCPT
```
{% endcode %}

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
