---
title: "IDOR Cheat Sheet: Object References and Access Control Testing"
description: >-
  IDOR testing examples for sequential identifiers, UUIDs, encoded object references, nested resources and duplicate request parameters.
icon: user-lock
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

# IDOR

## IDOR — Cheat Sheet

{% hint style="info" %}
**What is IDOR?**

Insecure Direct Object Reference occurs when an application accepts an object identifier without enforcing access to that object. Predictable identifiers are not required: UUIDs, filenames, and opaque references still need server-side authorization.
{% endhint %}

<details open>

<summary>Sequential ID Enumeration</summary>

{% code title="Increment integer IDs" overflow="wrap" %}
```text
/api/users/1, /api/users/2, /api/users/3...
```
{% endcode %}

{% code title="Decrement to find other records" overflow="wrap" %}
```text
/api/orders/1000 → /api/orders/999
```
{% endcode %}

{% code title="Parameter array for batch access" overflow="wrap" %}
```text
/api/invoice?id=100&id=101&id=102
```
{% endcode %}

{% code title="Body parameter tampering" overflow="wrap" %}
```text
Change user_id in request body from own ID to target ID
```
{% endcode %}

</details>

<details open>

<summary>UUID / Non-Sequential</summary>

{% code title="UUIDv1 timestamp prediction" overflow="wrap" %}
```text
Try UUID v1 — timestamp-based, predictable
```
{% endcode %}

{% code title="UUID leakage in responses" overflow="wrap" %}
```text
Search for UUIDs in other API responses, JS files, error messages
```
{% endcode %}

{% code title="Null UUID test" overflow="wrap" %}
```text
00000000-0000-0000-0000-000000000000
```
{% endcode %}

{% code title="Adjacent UUID guessing" overflow="wrap" %}
```text
Change one character of known UUID
```
{% endcode %}

</details>

<details open>

<summary>Encoded ID Tampering</summary>

{% code title="Base64 encoded ID manipulation" overflow="wrap" %}
```text
Base64 decode ID → modify → re-encode
```
{% endcode %}

{% code title="Hex encoded ID manipulation" overflow="wrap" %}
```text
Hex decode ID → modify → re-encode
```
{% endcode %}

{% code title="Hashed ID prediction" overflow="wrap" %}
```text
MD5/SHA hash of sequential integers
```
{% endcode %}

{% code title="JWT-based IDOR" overflow="wrap" %}
```text
JWT payload sub claim modification
```
{% endcode %}

</details>

<details open>

<summary>HTTP Parameter Pollution</summary>

{% code title="Duplicate parameter — server may use last" overflow="wrap" %}
```text
?user_id=123&user_id=456
```
{% endcode %}

{% code title="Array parameter injection" overflow="wrap" %}
```text
?user_id[]=123&user_id[]=456
```
{% endcode %}

{% code title="Method-specific parameter priority" overflow="wrap" %}
```text
Change GET param and POST body to different IDs
```
{% endcode %}

{% code title="URL override header IDOR" overflow="wrap" %}
```http
X-Original-URL: /api/admin/users/1
```
{% endcode %}

</details>
