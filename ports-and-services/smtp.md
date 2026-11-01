---
title: "25/465/587 - SMTP"
description: "SMTP capabilities, TLS, authentication, mailbox enumeration and relay checks."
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

# 25/465/587 - SMTP

<p><i class="fa-envelope" style="color:orange;">:envelope:</i> <strong>25 / 465 / 587 TCP</strong></p>

<details open>

<summary>Enumeration and TLS</summary>

{% code title="Inspect SMTP capabilities" overflow="wrap" %}
```bash
TARGET=192.0.2.10
HOST=mail.lab.example

nmap -sV -p 25,465,587 --script smtp-commands,smtp-ntlm-info "$TARGET"
```
{% endcode %}

{% code title="Inspect STARTTLS on submission" overflow="wrap" %}
```bash
openssl s_client -starttls smtp -connect "$TARGET:587" -servername "$HOST" </dev/null
```
{% endcode %}

{% code title="Inspect implicit TLS" overflow="wrap" %}
```bash
openssl s_client -connect "$TARGET:465" -servername "$HOST" </dev/null
```
{% endcode %}

</details>

<details open>

<summary>Authenticate without sending a message</summary>

{% code title="Stop immediately after authentication; password is prompted" overflow="wrap" %}
```bash
swaks --server "$HOST" --port 587 --tls --auth LOGIN --auth-user analyst --quit-after AUTH
```
{% endcode %}

Resolve `$HOST` to the target before using it.

</details>

<details open>

<summary>Mailbox and relay checks</summary>

{% code title="Test one known mailbox name" overflow="wrap" %}
```bash
printf 'EHLO audit.lab.example\r\nVRFY analyst\r\nQUIT\r\n' | nc -nv "$TARGET" 25
```
{% endcode %}

{% code title="Check external-recipient acceptance without sending DATA" overflow="wrap" %}
```bash
swaks --server "$TARGET" --port 25 --from audit@sender.example --to audit@recipient.example --quit-after RCPT
```
{% endcode %}

Use approved external test domains. A 252 VRFY response is inconclusive; RCPT acceptance alone does not establish successful mail delivery.

</details>
