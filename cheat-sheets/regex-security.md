---
title: Security Regex
description: >-
  Regex patterns for extracting indicators, locating suspicious text, and testing engine behavior without confusing matching with validation.
icon: mobile-screen-button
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

# Security Regex

## Security Regex — Cheat Sheet

{% hint style="info" %}
**What is Security Regex?**

Regular expressions describe text patterns, but syntax and performance vary between engines. Extraction patterns are useful for triage; they do not establish that an address, URL, or security-sensitive input is valid.
{% endhint %}

<details open>

<summary>Basic Extraction with Extended Regex</summary>

This also matches out-of-range octets; validate parsed addresses separately.

{% code title="Locate IPv4-shaped strings" overflow="wrap" %}
```bash
grep -En '([0-9]{1,3}\.){3}[0-9]{1,3}' events.log
```
{% endcode %}

Trailing punctuation may be included; use a URL parser before consuming results.

{% code title="Extract HTTP URL candidates" overflow="wrap" %}
```bash
grep -Eo 'https?://[^[:space:]<>"()]+' events.log
```
{% endcode %}

{% code title="Find email-shaped indicators" overflow="wrap" %}
```bash
grep -Eo '[[:alnum:]_.%+-]+@[[:alnum:].-]+\.[[:alpha:]]{2,}' events.log
```
{% endcode %}

The boundary characters are included; a hash-shaped string does not identify its algorithm.

{% code title="Find SHA-256-shaped values" overflow="wrap" %}
```bash
grep -Eo '(^|[^[:xdigit:]])[[:xdigit:]]{64}([^[:xdigit:]]|$)' events.log
```
{% endcode %}

{% code title="Locate private-key headers" overflow="wrap" %}
```bash
rg -n -- '-----BEGIN ([A-Z0-9]+ )*PRIVATE KEY-----' ./source
```
{% endcode %}

</details>

<details open>

<summary>PCRE and Captured Values</summary>

GNU grep -P uses PCRE support; it is not a portable POSIX option.

{% code title="Extract bounded IPv4 candidates with lookarounds" overflow="wrap" %}
```bash
grep -Po '(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])' events.log
```
{% endcode %}

This only handles simple unescaped strings. Use jq for general JSON.

{% code title="Extract a quoted JSON string field" overflow="wrap" %}
```bash
grep -Po '"role"\s*:\s*"\K[^"\\]*' response.json
```
{% endcode %}

Treat matches as review candidates, including test fixtures and placeholders.

{% code title="Locate assignment-shaped secret names" overflow="wrap" %}
```bash
rg -ni '(api[_-]?key|access[_-]?token|password)\s*[:=]' ./source
```
{% endcode %}

PCRE absolute anchors avoid accepting additional trailing lines.

{% code title="Match a complete fixed-format identifier" overflow="wrap" %}
```regex
\A[A-Z]{3}-[0-9]{6}\z
```
{% endcode %}

{% code title="Prefer literal searches for fixed markers" overflow="wrap" %}
```bash
grep -Fn 'probe[17]' events.log
```
{% endcode %}

</details>

<details open>

<summary>Behavior and Validation</summary>

{% code title="Test full-string matching in Python" overflow="wrap" %}
```python
import re
pattern = re.compile(r"[A-Z]{3}-[0-9]{6}")
for value in ("LAB-123456", "LAB-123456\n", "prefix LAB-123456"):
    print(repr(value), bool(pattern.fullmatch(value)))
```
{% endcode %}

{% code title="Validate an extracted IP with a parser" overflow="wrap" %}
```python
import ipaddress
for value in ("192.0.2.20", "999.1.2.3"):
    try:
        print(ipaddress.ip_address(value))
    except ValueError:
        print("invalid:", value)
```
{% endcode %}

A long near-match can trigger excessive backtracking in some engines.

{% code title="Avoid nested ambiguous repetition" overflow="wrap" %}
```regex
Risky form: ^(a+)+$
Equivalent simple form: ^a+$
```
{% endcode %}

{% code title="Keep input length bounded before matching" overflow="wrap" %}
```python
import re
value = "LAB-123456"
valid = len(value) <= 32 and re.fullmatch(r"[A-Z]{3}-[0-9]{6}", value) is not None
```
{% endcode %}

</details>
