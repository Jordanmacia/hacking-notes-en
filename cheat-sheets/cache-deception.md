---
title: Cache Deception
description: >-
  Path-mapping and cache-rule comparisons for accidental storage of personalized responses.
icon: eye-slash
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

# Cache Deception

## Cache Deception — Cheat Sheet

{% hint style="info" %}
**What is Cache Deception?**

Web cache deception occurs when a cache treats a URL as public static content while the application returns a personalized response. A second session receiving the first session's private data from that cache demonstrates the boundary failure.
{% endhint %}

<details open>

<summary>Routing and Cache Rules</summary>

{% code title="Capture the private-page baseline" overflow="wrap" %}
```bash
curl -i 'https://app.example/account' -b account-a.txt
```
{% endcode %}

Record a harmless account-specific marker and cache headers.

{% code title="Append a static-looking suffix" overflow="wrap" %}
```bash
curl --path-as-is -i 'https://app.example/account/cache-marker.css' -b account-a.txt
```
{% endcode %}

This matters only if the application still returns account content while the cache applies a static rule.

{% code title="Compare path delimiters" overflow="wrap" %}
```text
/account;cache-marker.css
/account%3Fcache-marker.css
/account/cache-marker.js
```
{% endcode %}

Framework routing and proxy decoding determine whether these resolve to the same handler.

{% code title="Compare trailing path normalization" overflow="wrap" %}
```text
/account/./cache-marker.css
/account//cache-marker.css
```
{% endcode %}

Observe the exact final route and avoid assuming all layers normalize identically.

</details>

<details open>

<summary>Cross-Session Verification</summary>

{% code title="Fetch the same probe URL without cookies" overflow="wrap" %}
```bash
curl --path-as-is -i 'https://app.example/account/cache-marker.css'
```
{% endcode %}

An unauthenticated cache hit containing account A's marker is stronger evidence than a cached authenticated response.

{% code title="Fetch under a second test session" overflow="wrap" %}
```bash
curl --path-as-is -i 'https://app.example/account/cache-marker.css' -b account-b.txt
```
{% endcode %}

Check that the returned account-specific fields belong to A rather than B.

{% code title="Inspect caching directives" overflow="wrap" %}
```http
Cache-Control: private, no-store
Vary: Cookie
```
{% endcode %}

These are control examples. Confirm the cache honors them; their presence alone is not proof.

{% code title="Separate route reflection from cached disclosure" overflow="wrap" %}
```text
Baseline route -> authenticated suffixed route -> clean identical URL -> compare marker and cache status
```
{% endcode %}

A reflected path or generic page is not private-data cache deception.

</details>
