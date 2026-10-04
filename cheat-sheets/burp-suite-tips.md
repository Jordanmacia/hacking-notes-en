---
title: Burp Suite
description: >-
  Burp workflows for request capture, controlled replay, insertion points, encoding checks, and clean evidence exports.
icon: bug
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

# Burp Suite

## Burp Suite — Cheat Sheet

{% hint style="info" %}
**What is Burp Suite?**

Burp Suite provides an intercepting proxy and tools for editing, replaying, and comparing HTTP traffic. Requests copied into Repeater or Intruder preserve application context while individual fields are varied.
{% endhint %}

<details open>

<summary>Capture and Replay</summary>

Export the Burp CA certificate as PEM for this client.

{% code title="Send a request through the local listener" overflow="wrap" %}
```bash
curl --proxy 'http://127.0.0.1:8080' --cacert burp-ca.pem 'https://app.example.test/profile'
```
{% endcode %}

{% code title="Replay a baseline request in Repeater" overflow="wrap" %}
```http
GET /api/items/17 HTTP/1.1
Host: app.example.test
Accept: application/json
Cookie: session=REPLACE_SESSION


```
{% endcode %}

Send baseline and variant with the same account; compare authorization and response contents.

{% code title="Compare another object identifier" overflow="wrap" %}
```http
GET /api/items/18 HTTP/1.1
Host: app.example.test
Accept: application/json
Cookie: session=REPLACE_SESSION


```
{% endcode %}

Let Burp update Content-Length when editing the body.

{% code title="Check a single JSON field" overflow="wrap" %}
```http
POST /api/search HTTP/1.1
Host: app.example.test
Content-Type: application/json

{"term":"probe","limit":5}
```
{% endcode %}

{% code title="Keep a manual replay controlled" overflow="wrap" %}
```text
Proxy > HTTP history > Send to Repeater
Duplicate the baseline tab
Change one field
Send and compare status, body, and timing
```
{% endcode %}

</details>

<details open>

<summary>Intruder Placement</summary>

The section signs are Burp insertion-point markers, not literal bytes sent on the wire.

{% code title="Mark one insertion point" overflow="wrap" %}
```http
GET /api/items/§17§ HTTP/1.1
Host: app.example.test
Cookie: session=REPLACE_SESSION


```
{% endcode %}

{% code title="Choose the appropriate attack type" overflow="wrap" %}
```text
Sniper: one payload list; vary one position at a time
Battering ram: reuse one value at all positions
Pitchfork: advance multiple lists together
Cluster bomb: try combinations across lists
```
{% endcode %}

{% code title="Set response comparison fields" overflow="wrap" %}
```text
Intruder > Settings > Grep - Match
Add a stable success or failure phrase
Inspect matches alongside status and response length
```
{% endcode %}

{% code title="Bound concurrent requests" overflow="wrap" %}
```text
Intruder > Resource pool
Set maximum concurrent requests
Set request delay
```
{% endcode %}

{% code title="Handle changing session state" overflow="wrap" %}
```text
Settings > Sessions > Session handling rules
Define tools and URL scope
Use a macro when a request must refresh session data
```
{% endcode %}

</details>

<details open>

<summary>Encoding and Evidence</summary>

Different decoding layers may interpret these values differently.

{% code title="Compare raw and encoded delimiters" overflow="wrap" %}
```text
Raw value: probe&mode=wide
Encoded value: probe%26mode%3Dwide
Double-encoded value: probe%2526mode%253Dwide
```
{% endcode %}

{% code title="Compare requests in Comparer" overflow="wrap" %}
```text
Send baseline response to Comparer
Send variant response to Comparer
Select Words or Bytes comparison
```
{% endcode %}

{% code title="Export a reproducible request" overflow="wrap" %}
```text
Repeater request pane > Copy to file
Store method, path, headers, and body together
Redact session tokens from the shared evidence copy
```
{% endcode %}

{% code title="Identify a useful finding record" overflow="wrap" %}
```text
Endpoint and HTTP method
Account used and relevant role
Single changed input
Baseline and variant responses
Expected and observed behavior
```
{% endcode %}

</details>
