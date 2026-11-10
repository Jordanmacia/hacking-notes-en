---
title: "OSINT Cheat Sheet: Domains, Emails and Public Data Sources"
description: >-
  OSINT commands and queries for domains, DNS, ASNs, certificate logs, people, email, breach information, public code and document metadata.
icon: binoculars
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

<summary>Domain, DNS &amp; ASN</summary>

{% code title="start of domain recon" overflow="wrap" %}
```text
whois example.com
```
{% endcode %}

{% code title="some resolvers limit ANY" overflow="wrap" %}
```bash
dig +nocmd example.com any +noall +answer
```
{% endcode %}

{% code title="email + infra recon" overflow="wrap" %}
```bash
dig +short txt example.com
```
{% endcode %}

{% code title="ASN pivoting" overflow="wrap" %}
```text
whois -h whois.cymru.com " -v 8.8.8.8"
```
{% endcode %}

{% code title="broad sweep" overflow="wrap" %}
```bash
dnsrecon -d example.com -t std
```
{% endcode %}

</details>

<details open>

<summary>Subdomains &amp; Certificate Transparency</summary>

{% code title="no traffic to target" overflow="wrap" %}
```bash
curl -s 'https://crt.sh/?q=%25.example.com&output=json' | jq -r '.[].name_value' | sort -u
```
{% endcode %}

{% code title="ProjectDiscovery" overflow="wrap" %}
```bash
subfinder -d example.com -all -silent
```
{% endcode %}

{% code title="thorough recon" overflow="wrap" %}
```bash
amass enum -passive -d example.com
```
{% endcode %}

{% code title="quick coverage" overflow="wrap" %}
```text
assetfinder --subs-only example.com
```
{% endcode %}

</details>

<details open>

<summary>People, Email &amp; Breach Data</summary>

{% code title="footprinting" overflow="wrap" %}
```text
theHarvester -d example.com -b all
```
{% endcode %}

{% code title="requires the email" overflow="wrap" %}
```text
holehe user@example.com
```
{% endcode %}

{% code title="phishing/user-enum recon" overflow="wrap" %}
```bash
curl -s 'https://api.hunter.io/v2/domain-search?domain=example.com&api_key=KEY'
```
{% endcode %}

{% code title="authorized engagements only" overflow="wrap" %}
```text
# HaveIBeenPwned: check breach exposure for known accounts (with API key)
```
{% endcode %}

</details>

<details open>

<summary>Code &amp; Cloud Recon</summary>

{% code title="GitHub code search" overflow="wrap" %}
```text
# GitHub dork: org:exampleorg "password" OR filename:.env
```
{% endcode %}

{% code title="verified-secret detection" overflow="wrap" %}
```bash
trufflehog github --org=exampleorg
```
{% endcode %}

{% code title="cloud-bucket recon" overflow="wrap" %}
```bash
aws s3 ls s3://example-bucket --no-sign-request
```
{% endcode %}

{% code title="GCS equivalent" overflow="wrap" %}
```bash
curl -s 'https://storage.googleapis.com/example-bucket/'
```
{% endcode %}

</details>

<details open>

<summary>Metadata &amp; EXIF</summary>

{% code title="internal-name + software disclosure" overflow="wrap" %}
```bash
exiftool document.pdf
```
{% endcode %}

{% code title="location intel" overflow="wrap" %}
```bash
exiftool -gps:all -n image.jpg
```
{% endcode %}

{% code title="content discovery" overflow="wrap" %}
```bash
curl -s https://example.com/sitemap.xml | grep -oE 'https?://[^<]+'
```
{% endcode %}

</details>
