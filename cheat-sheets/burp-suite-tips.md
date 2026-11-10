---
title: "Burp Suite Cheat Sheet: Proxy, Repeater, Intruder and Extensions"
description: >-
  Burp Suite references for Proxy, Repeater, Intruder, Scanner, match-and-replace rules, keyboard shortcuts and useful testing extensions.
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

<summary>Proxy &amp; Shortcuts</summary>

{% code title="Send request to Repeater from any tab" overflow="wrap" %}
```text
Ctrl+R
```
{% endcode %}

{% code title="Send request to Intruder" overflow="wrap" %}
```text
Ctrl+I
```
{% endcode %}

{% code title="Toggle intercept on/off" overflow="wrap" %}
```text
Ctrl+Shift+R
```
{% endcode %}

{% code title="Forward intercepted request" overflow="wrap" %}
```text
Ctrl+F
```
{% endcode %}

{% code title="Forward and intercept next" overflow="wrap" %}
```text
Ctrl+Shift+F
```
{% endcode %}

{% code title="Drop intercepted request" overflow="wrap" %}
```text
Ctrl+Z
```
{% endcode %}

{% code title="Intercept the response for a specific request" overflow="wrap" %}
```text
Right-click → Do intercept → Response to this request
```
{% endcode %}

</details>

<details open>

<summary>Repeater Techniques</summary>

{% code title="Send request (faster than clicking Send)" overflow="wrap" %}
```text
Ctrl+Enter
```
{% endcode %}

{% code title="Navigate request history" overflow="wrap" %}
```text
Ctrl+← / Ctrl+→
```
{% endcode %}

{% code title="Switch GET↔POST (Burp rewrites body/params)" overflow="wrap" %}
```text
Right-click → Change request method
```
{% endcode %}

{% code title="Paste a URL directly into Repeater" overflow="wrap" %}
```text
Right-click → Paste URL as request
```
{% endcode %}

{% code title="Parse and edit parameters visually" overflow="wrap" %}
```text
Inspector panel → Request attributes
```
{% endcode %}

</details>

<details open>

<summary>Intruder Attack Types</summary>

{% code title="One payload position, one wordlist — cycles through each position sequentially" overflow="wrap" %}
```text
Sniper
```
{% endcode %}

{% code title="One wordlist, all positions use same value — brute force single password across all fields" overflow="wrap" %}
```text
Battering Ram
```
{% endcode %}

{% code title="Multiple wordlists, parallel — pair username[i] with password[i] (credential stuffing)" overflow="wrap" %}
```text
Pitchfork
```
{% endcode %}

{% code title="Multiple wordlists, cartesian product — try all combinations (username × password brute force)" overflow="wrap" %}
```text
Cluster Bomb
```
{% endcode %}

</details>

<details open>

<summary>Scanner &amp; Active Scan</summary>

{% code title="Active scan a single request for vulnerabilities" overflow="wrap" %}
```text
Right-click request → Scan
```
{% endcode %}

{% code title="Scan entire site map" overflow="wrap" %}
```text
Target → Site map → Right-click domain → Scan
```
{% endcode %}

{% code title="Automated crawl + vulnerability scan" overflow="wrap" %}
```text
Dashboard → New scan → Crawl and audit
```
{% endcode %}

{% code title="Configure scan to focus on specific vuln types" overflow="wrap" %}
```text
Scan configuration → Audit checks → SQLi/XSS/Path traversal
```
{% endcode %}

</details>

<details open>

<summary>Match &amp; Replace</summary>

{% code title="Spoof User-Agent to Googlebot for all requests" overflow="wrap" %}
```text
Proxy → Match and replace → Add rule: Request header / User-Agent / Mozilla/5.0 → Googlebot/2.1
```
{% endcode %}

{% code title="Remove Authorization header to test missing auth" overflow="wrap" %}
```text
Request header match: ^Authorization.*$ — replace with empty — bypass token validation
```
{% endcode %}

{% code title="Remove clickjacking protection to test embedding" overflow="wrap" %}
```text
Response header match: X-Frame-Options → replace with empty
```
{% endcode %}

{% code title="Mass-replace privilege flags in all requests" overflow="wrap" %}
```text
Request body match: admin=false → replace: admin=true
```
{% endcode %}

</details>

<details open>

<summary>Essential BApp Extensions</summary>

{% code title="High-speed Intruder replacement — race conditions, single-packet attacks, 10k+ req/sec" overflow="wrap" %}
```text
Turbo Intruder
```
{% endcode %}

{% code title="Test authorization across multiple user roles simultaneously" overflow="wrap" %}
```text
AuthMatrix
```
{% endcode %}

{% code title="Automatic IDOR/BOLA detection — replay every request as low-priv user" overflow="wrap" %}
```text
Autorize
```
{% endcode %}

{% code title="Discover hidden/undocumented parameters via header/body/URL fuzzing" overflow="wrap" %}
```text
Param Miner
```
{% endcode %}

{% code title="Decode/edit/resign JWTs, alg:none attacks, key confusion" overflow="wrap" %}
```text
JWT Editor
```
{% endcode %}

{% code title="Tag-based encoding directly in requests — great for WAF bypass" overflow="wrap" %}
```text
Hackvertor
```
{% endcode %}

{% code title="Advanced request/response logging with filtering and grep" overflow="wrap" %}
```text
Logger++
```
{% endcode %}

{% code title="Detect and exploit HTTP request smuggling (CL.TE, TE.CL, TE.TE)" overflow="wrap" %}
```text
HTTP Request Smuggler
```
{% endcode %}

</details>
