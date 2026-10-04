---
title: OSINT
description: >-
  Public-source reconnaissance for domains, certificates, repositories, identities, and traceable evidence.
icon: bucket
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

# OSINT

## OSINT — Cheat Sheet

{% hint style="info" %}
**What is OSINT?**

OSINT reconnaissance correlates publicly available information to understand an organization or asset. Names, usernames, and infrastructure links are clues rather than proof; record sources and separate direct observations from inferred relationships.
{% endhint %}

<details open>

<summary>Domain and Infrastructure Clues</summary>

{% code title="Inspect registration data with RDAP" overflow="wrap" %}
```bash
curl --silent --show-error 'https://rdap.org/domain/example.com'
```
{% endcode %}

{% code title="Read published contact guidance" overflow="wrap" %}
```bash
curl --silent --show-error 'https://www.example.com/.well-known/security.txt'
```
{% endcode %}

{% code title="Inspect mail-routing records" overflow="wrap" %}
```bash
dig example.com MX +noall +answer
```
{% endcode %}

{% code title="Inspect sender-policy records" overflow="wrap" %}
```bash
dig example.com TXT +noall +answer
```
{% endcode %}

{% code title="Inspect certificate identity fields" overflow="wrap" %}
```bash
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```
{% endcode %}

</details>

<details open>

<summary>Public Code and Identity Leads</summary>

{% code title="Search public code for domain references" overflow="wrap" %}
```text
site:github.com "example.com"
```
{% endcode %}

{% code title="Search public documents for a named product" overflow="wrap" %}
```text
site:example.com filetype:pdf "Example Portal"
```
{% endcode %}

A positive username match does not establish the account's owner.

{% code title="Investigate username reuse" overflow="wrap" %}
```bash
sherlock example_handle
```
{% endcode %}

Metadata may describe a template author rather than the document's current author.

{% code title="Extract document metadata" overflow="wrap" %}
```bash
exiftool -a -G1 -s public-report.pdf
```
{% endcode %}

Commit names and email addresses can be spoofed or copied.

{% code title="Inspect Git attribution in a public clone" overflow="wrap" %}
```bash
git log --format='%an <%ae>' | sort -u
```
{% endcode %}

</details>

<details open>

<summary>Correlation and Evidence Quality</summary>

{% code title="Record one asset observation" overflow="wrap" %}
```text
Asset: portal.example.com
Source: certificate SAN
Observed at: YYYY-MM-DDTHH:MM:SSZ
Direct evidence: hostname in certificate
Inference: possible organization service
Confidence: unconfirmed until current DNS and application checks
```
{% endcode %}

{% code title="Compare current DNS with an older lead" overflow="wrap" %}
```bash
dig portal.example.com A +noall +answer
dig portal.example.com CNAME +noall +answer
```
{% endcode %}

{% code title="Hash downloaded source evidence" overflow="wrap" %}
```bash
sha256sum public-report.pdf
```
{% endcode %}

{% code title="Keep conflicting observations visible" overflow="wrap" %}
```text
Source A claim
Source B claim
Publication and collection dates
Potential stale or copied information
Additional evidence needed to resolve the conflict
```
{% endcode %}

</details>
