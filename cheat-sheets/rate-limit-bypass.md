---
title: Rate Limit Bypass
description: >-
  Small-volume rate-limit comparisons across identifiers, proxy headers, routes, sessions, and batch operations.
icon: gauge-high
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

# Rate Limit Bypass

## Rate Limit Bypass — Cheat Sheet

{% hint style="info" %}
**What is Rate Limit Bypass?**

Rate-limit bypass occurs when equivalent sensitive operations evade the intended quota by changing how requests are identified or routed. The outcome should show the protected operation was performed beyond its intended limit, rather than merely changing an HTTP status.
{% endhint %}

<details open>

<summary>Baseline and Limit Scope</summary>

{% code title="Inspect quota response headers" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/test-operation' -b session.txt
```
{% endcode %}

Record Retry-After and any rate-limit fields, together with the successful operation count.

{% code title="Use a bounded sequential comparison" overflow="wrap" %}
```python
import requests, time
for i in range(5):
    r = requests.get("https://app.example/api/test-operation", timeout=10)
    print(i, r.status_code, r.headers.get("Retry-After"))
    time.sleep(1)
```
{% endcode %}

Keep the request count small and align it with a known test quota.

{% code title="Compare account and session scopes" overflow="wrap" %}
```text
Same account/different sessions
Different test accounts/same client
Same session/different harmless operation
```
{% endcode %}

Determine whether the promised limit applies per account, session, IP, or operation.

</details>

<details open>

<summary>Identity and Routing Differences</summary>

{% code title="Probe an untrusted forwarding header" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/test-operation' -H 'X-Forwarded-For: 192.0.2.10'
```
{% endcode %}

An external header should not override the trusted client identity unless a proxy validates it.

{% code title="Compare proxy identity headers" overflow="wrap" %}
```http
X-Forwarded-For: 192.0.2.11
X-Real-IP: 192.0.2.12
Forwarded: for=192.0.2.13
```
{% endcode %}

Change one field at a time and verify actual quota behavior.

{% code title="Compare equivalent identifier spelling" overflow="wrap" %}
```text
account-a@example.com
ACCOUNT-A@example.com
" account-a@example.com "
```
{% endcode %}

The surrounding quotes in the last example show leading and trailing spaces; omit the quotes from the input. This matters only when the application normalizes these to the same identity while the limiter does not.

</details>

<details open>

<summary>Operations and Evidence</summary>

{% code title="Check batch accounting" overflow="wrap" %}
```json
{"operations":[{"type":"test"},{"type":"test"}]}
```
{% endcode %}

For APIs supporting batching, count protected operations rather than only HTTP requests.

{% code title="Compare route aliases" overflow="wrap" %}
```text
/api/v1/test-operation
/api/v2/test-operation
/mobile/test-operation
```
{% endcode %}

Equivalent operations should share any intended account-wide restriction.

</details>
