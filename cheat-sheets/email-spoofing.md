---
title: Email Spoofing
description: >-
  Sender authentication checks for SPF, DKIM and DMARC with SMTP marker delivery and header review.
icon: linux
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

# Email Spoofing

{% hint style="info" %}
**What is Email Spoofing?**

Email spoofing exploits differences between the visible sender, SMTP envelope sender and authenticated signing domains. SPF evaluates the sending host against the envelope domain, DKIM validates a signature and DMARC checks alignment with the visible From domain. Successful message delivery alone does not prove an authentication bypass.
{% endhint %}

Replace domains and mailboxes with your test configuration. DKIM selectors come from a message signature or known sending configuration.

<details open>

<summary>DNS Sender Policy</summary>

{% code title="Read the sender domain's SPF record" overflow="wrap" %}
```bash
dig +short TXT sender.example
```
{% endcode %}

{% code title="Read a domain's DMARC policy" overflow="wrap" %}
```bash
dig +short TXT _dmarc.sender.example
```
{% endcode %}

{% code title="Inspect a known DKIM selector" overflow="wrap" %}
```bash
dig +short TXT selector1._domainkey.sender.example
```
{% endcode %}

{% code title="Locate inbound mail exchangers" overflow="wrap" %}
```bash
dig +short MX receiver.example
```
{% endcode %}

</details>

<details open>

<summary>SMTP Interaction</summary>

{% code title="Inspect SMTP capabilities without sending a message" overflow="wrap" %}
```bash
swaks --server mail.receiver.example --port 25 --quit-after EHLO
```
{% endcode %}

{% code title="Inspect STARTTLS and its certificate" overflow="wrap" %}
```bash
openssl s_client -starttls smtp -connect mail.receiver.example:587 -servername mail.receiver.example
```
{% endcode %}

{% code title="Send a marker with different envelope and visible sender domains" overflow="wrap" %}
```bash
swaks --server mail.receiver.example --from bounce@sender.example --to audit@receiver.example --header 'From: Display Marker <visible@other.example>' --header 'Subject: alignment-marker-01' --body 'alignment-marker-01'
```
{% endcode %}

</details>

<details open>

<summary>Message Evidence</summary>

{% code title="Locate authentication and routing headers in a saved message" overflow="wrap" %}
```bash
rg -n '^(Authentication-Results|Received-SPF|DKIM-Signature|Return-Path|From|Received):' message.eml
```
{% endcode %}

{% code title="Print decoded headers including folded lines" overflow="wrap" %}
```bash
python3 -c "from email import policy; from email.parser import BytesParser; m=BytesParser(policy=policy.default).parse(open('message.eml','rb')); print('\n'.join(f'{k}: {v}' for k,v in m.items()))"
```
{% endcode %}

{% code title="Find the marker within the saved message" overflow="wrap" %}
```bash
rg -n 'alignment-marker-01' message.eml
```
{% endcode %}

</details>
