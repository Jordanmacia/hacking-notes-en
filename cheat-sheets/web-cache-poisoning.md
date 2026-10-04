---
title: Web Cache Poisoning
description: >-
  Cache-key probes for unkeyed headers, reflected URLs, query variation, and clean-request verification.
icon: flask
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

# Web Cache Poisoning

## Web Cache Poisoning — Cheat Sheet

{% hint style="info" %}
**What is Web Cache Poisoning?**

Web cache poisoning stores a response influenced by input that the cache does not include in its key. Other requests can then receive that altered response. Proving the issue requires a clean follow-up request to receive the marker from cache.
{% endhint %}

<details open>

<summary>Cache Baselines</summary>

{% code title="Inspect cache signals" overflow="wrap" %}
```bash
curl -sS -D - 'https://app.example/page?cb=cache-marker-001'
```
{% endcode %}

Use a unique cache-busting value and inspect Age, Cache-Control, Vary, and vendor cache-status headers.

{% code title="Repeat the identical URL" overflow="wrap" %}
```bash
curl -sS -D - 'https://app.example/page?cb=cache-marker-001'
```
{% endcode %}

Compare cache-hit signals and response content; not every deployment exposes an Age header.

{% code title="Compare query-key handling" overflow="wrap" %}
```text
/page?cb=cache-marker-001
/page?cb=cache-marker-002
/page?cb=cache-marker-001&unused=marker
```
{% endcode %}

Determine which query fields affect the key before testing unkeyed inputs.

</details>

<details open>

<summary>Unkeyed Input Candidates</summary>

{% code title="Probe a forwarded host marker" overflow="wrap" %}
```bash
curl -sS -D - 'https://app.example/page?cb=cache-marker-003' -H 'X-Forwarded-Host: cache-probe.example'
```
{% endcode %}

Look for altered links or redirects. A trusted proxy may overwrite this header.

{% code title="Probe a forwarded scheme" overflow="wrap" %}
```bash
curl -sS -D - 'https://app.example/page?cb=cache-marker-004' -H 'X-Forwarded-Proto: http'
```
{% endcode %}

Check absolute URL generation and whether the input is included in the cache key.

{% code title="Compare an alternate routing header" overflow="wrap" %}
```bash
curl -sS -D - 'https://app.example/page?cb=cache-marker-005' -H 'X-Original-URL: /cache-marker'
```
{% endcode %}

Header support is framework-specific; unchanged output gives no poisoning evidence.

</details>

<details open>

<summary>Persistence and Scope</summary>

{% code title="Verify with the candidate header removed" overflow="wrap" %}
```bash
curl -sS -D - 'https://app.example/page?cb=cache-marker-003'
```
{% endcode %}

The clean request must receive the altered marker for the same effective cache key.

{% code title="Record cache partitioning" overflow="wrap" %}
```text
URL and query, method, host, cookies, Vary fields,
cache status, response marker, time-to-live, clean follow-up result
```
{% endcode %}

Check whether the response is private, session-specific, or genuinely shared.

</details>
