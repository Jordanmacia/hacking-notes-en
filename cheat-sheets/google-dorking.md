---
title: Google Dorks
description: >-
  Search-engine query patterns for scoped documents, public endpoints, indexed metadata, and source confirmation.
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

# Google Dorks

## Google Dorks — Cheat Sheet

{% hint style="info" %}
**What are Google Dorks?**

Google dorking combines search operators to locate indexed material. Search results are incomplete and can be stale; a snippet or indexed URL should be verified against its current source before drawing conclusions.
{% endhint %}

<details open>

<summary>Scope and Document Types</summary>

{% code title="Limit results to one domain" overflow="wrap" %}
```text
site:example.com
```
{% endcode %}

{% code title="Search an exact phrase inside that domain" overflow="wrap" %}
```text
site:example.com "integration guide"
```
{% endcode %}

{% code title="Locate PDF documentation" overflow="wrap" %}
```text
site:example.com filetype:pdf "architecture"
```
{% endcode %}

{% code title="Locate public spreadsheet files" overflow="wrap" %}
```text
site:example.com filetype:xlsx "inventory"
```
{% endcode %}

{% code title="Exclude a noisy hostname" overflow="wrap" %}
```text
site:example.com -site:blog.example.com
```
{% endcode %}

</details>

<details open>

<summary>Application and Repository Clues</summary>

{% code title="Locate indexed directory-listing titles" overflow="wrap" %}
```text
site:example.com intitle:"index of"
```
{% endcode %}

{% code title="Find API-path references" overflow="wrap" %}
```text
site:example.com inurl:api
```
{% endcode %}

{% code title="Find public Swagger references" overflow="wrap" %}
```text
site:example.com "swagger" "openapi"
```
{% endcode %}

{% code title="Locate public code mentioning a domain" overflow="wrap" %}
```text
site:github.com "example.com" "config"
```
{% endcode %}

{% code title="Search a distinctive application error" overflow="wrap" %}
```text
site:example.com "Traceback"
```
{% endcode %}

</details>

<details open>

<summary>Results and Verification</summary>

{% code title="Combine an exact product phrase with scope" overflow="wrap" %}
```text
site:example.com "Example Portal" -"release notes"
```
{% endcode %}

Dates describe search-engine filtering, not a reliable document creation time.

{% code title="Constrain an observation date range" overflow="wrap" %}
```text
site:example.com "migration" after:2024-01-01 before:2026-01-01
```
{% endcode %}

{% code title="Confirm the current URL response" overflow="wrap" %}
```bash
curl --location --head --max-redirs 5 'https://www.example.com/docs/integration.pdf'
```
{% endcode %}

{% code title="Record source evidence" overflow="wrap" %}
```text
Exact query
Search date
Result URL
Current source response
Relevant source text
Reason it belongs to the target organization
```
{% endcode %}

</details>
