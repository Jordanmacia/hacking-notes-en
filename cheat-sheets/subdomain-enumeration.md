---
title: Subdomain Enumeration
description: >-
  Subdomain inventory from passive sources, certificate names, DNS validation, wildcard checks, and HTTP verification.
icon: server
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

# Subdomain Enumeration

## Subdomain Enumeration — Cheat Sheet

{% hint style="info" %}
**What is Subdomain Enumeration?**

Subdomain enumeration collects hostnames beneath a domain and verifies their current DNS behavior. Passive results can be stale, certificates may contain wildcards, and one hostname can resolve differently across internal and public DNS.
{% endhint %}

<details open>

<summary>Passive Name Collection</summary>

{% code title="Collect passive provider results" overflow="wrap" %}
```bash
subfinder -d example.test -silent -o passive.txt
```
{% endcode %}

Some providers require API keys; missing credentials reduce coverage.

{% code title="Include additional passive sources" overflow="wrap" %}
```bash
subfinder -d example.test -all -silent -o passive-all.txt
```
{% endcode %}

{% code title="Process several roots" overflow="wrap" %}
```bash
subfinder -dL domains.txt -silent -o passive-multiple.txt
```
{% endcode %}

{% code title="Extract subject alternative names" overflow="wrap" %}
```bash
openssl s_client -connect example.test:443 -servername example.test </dev/null 2>/dev/null | openssl x509 -noout -ext subjectAltName
```
{% endcode %}

{% code title="Normalize an existing hostname list" overflow="wrap" %}
```bash
tr '[:upper:]' '[:lower:]' < names.txt | sed 's/\.$//' | sort -u > names-normalized.txt
```
{% endcode %}

</details>

<details open>

<summary>DNS Validation</summary>

{% code title="Resolve a candidate with an explicit server" overflow="wrap" %}
```bash
dig @192.0.2.53 portal.example.test A +noall +answer
```
{% endcode %}

{% code title="Check IPv6 records separately" overflow="wrap" %}
```bash
dig portal.example.test AAAA +noall +answer
```
{% endcode %}

{% code title="Inspect alias chains" overflow="wrap" %}
```bash
dig portal.example.test CNAME +noall +answer
```
{% endcode %}

Repeat with more than one random label before filtering wildcard-derived hits.

{% code title="Check random-name wildcard behavior" overflow="wrap" %}
```bash
dig probe-7f53-not-real.example.test A +noall +answer
```
{% endcode %}

{% code title="Validate a list without hiding negative answers" overflow="wrap" %}
```bash
while IFS= read -r host; do printf '\n%s\n' "$host"; dig "$host" A +noall +answer; done < names-normalized.txt
```
{% endcode %}

</details>

<details open>

<summary>Application Confirmation</summary>

{% code title="Probe the hostname with correct TLS SNI" overflow="wrap" %}
```bash
curl --head --resolve 'portal.example.test:443:192.0.2.20' 'https://portal.example.test/'
```
{% endcode %}

{% code title="Compare against the default host" overflow="wrap" %}
```bash
curl --include 'http://192.0.2.20/'
curl --include -H 'Host: portal.example.test' 'http://192.0.2.20/'
```
{% endcode %}

A dangling alias alone does not demonstrate that a service can be claimed.

{% code title="Keep observations separate from ownership claims" overflow="wrap" %}
```text
Hostname
Source and observation date
Resolver used
A / AAAA / CNAME answers
HTTP status and service hints
Organization ownership evidence
```
{% endcode %}

</details>
