---
title: SSRF Filter Bypass
description: >-
  URL-parser, hostname, redirect, and DNS validation probes for server-side fetch restrictions.
icon: filter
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

# SSRF Filter Bypass

## SSRF Filter Bypass — Cheat Sheet

{% hint style="info" %}
**What is SSRF Filter Bypass?**

SSRF filters can fail when a URL passes one interpretation but the server later fetches a different destination. Validation needs to cover normalized schemes, resolved addresses, redirects, and the address actually used for the connection.
{% endhint %}

<details open>

<summary>URL Interpretation</summary>

{% code title="Compare localhost notations" overflow="wrap" %}
```text
http://127.0.0.1:8000/marker
http://localhost:8000/marker
http://[::1]:8000/marker
```
{% endcode %}

Use a local test service. A library may support some representations and reject others.

{% code title="Probe alternate IPv4 formats" overflow="wrap" %}
```text
http://2130706433:8000/marker
http://0x7f000001:8000/marker
http://127.1:8000/marker
```
{% endcode %}

These can resolve to loopback in some parsers; they are not universally accepted URL forms.

{% code title="Check userinfo confusion" overflow="wrap" %}
```text
https://allowed.example@probe.example/marker
```
{% endcode %}

The host is probe.example, while allowed.example is userinfo.

{% code title="Compare suffix and port checks" overflow="wrap" %}
```text
https://allowed.example.probe.example/marker
https://allowed.example:8443/marker
```
{% endcode %}

Hostname ownership and port policy need independent validation.

</details>

<details open>

<summary>Resolution and Redirects</summary>

{% code title="Check an allowed URL redirecting elsewhere" overflow="wrap" %}
```text
https://allowed-test.example/redirect -> http://127.0.0.1:8000/marker
```
{% endcode %}

Validate each redirect destination. The initial URL alone does not determine the final address.

{% code title="Compare all DNS answers" overflow="wrap" %}
```bash
dig A probe.example
dig AAAA probe.example
```
{% endcode %}

A permitted public A record does not cancel a forbidden AAAA record. Check the address family used by the fetcher.

{% code title="Review DNS time-of-check/time-of-use" overflow="wrap" %}
```text
Resolve for validation -> resolve for connection -> compare chosen address
```
{% endcode %}

Pin or validate the connected address; changing DNS answers can invalidate an earlier decision.

{% code title="Compare non-HTTP schemes" overflow="wrap" %}
```text
file:///tmp/ssrf-marker.txt
ftp://probe.example/marker
```
{% endcode %}

Only relevant when the backend library supports these schemes. Restrict the scheme before resolving destinations.

</details>
