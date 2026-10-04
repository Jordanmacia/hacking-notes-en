---
title: CSP Bypass
description: >-
  CSP inspection and context-specific script probes for policy enforcement, nonces, allowed hosts, and base URLs.
icon: ban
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

# CSP Bypass

## CSP Bypass — Cheat Sheet

{% hint style="info" %}
**What is CSP Bypass?**

Content Security Policy restricts browser resource loading and certain script behaviors. A bypass requires an existing injection or script-loading capability plus a path that the effective policy permits; a permissive directive alone does not create injection.
{% endhint %}

<details open>

<summary>Effective Policy</summary>

{% code title="Inspect enforced and report-only policies" overflow="wrap" %}
```bash
curl -sS -D - -o /dev/null 'https://app.example/page'
```
{% endcode %}

Content-Security-Policy-Report-Only reports violations but does not block them. Multiple enforced policies all apply.

{% code title="Check directive fallback" overflow="wrap" %}
```http
Content-Security-Policy: default-src 'self'; script-src 'none'
```
{% endcode %}

script-src overrides the script fallback. Other omitted fetch directives use default-src.

{% code title="Observe browser violation events" overflow="wrap" %}
```javascript
addEventListener("securitypolicyviolation", e => {
  console.log(e.effectiveDirective, e.blockedURI, e.disposition);
});
```
{% endcode %}

A console error or event identifies the blocking directive, not necessarily the application's full attack surface.

</details>

<details open>

<summary>Injection Context Probes</summary>

{% code title="Test inline event-handler execution" overflow="wrap" %}
```html
<img src="missing-csp-marker" onerror="alert('csp-marker')">
```
{% endcode %}

Event handlers are controlled by script-src-attr, falling back through script-src and default-src.

{% code title="Test inline script execution" overflow="wrap" %}
```html
<script>alert('csp-marker')</script>
```
{% endcode %}

Nonces or hashes can constrain inline scripts. unsafe-inline may be ignored when supported nonce/hash protections are present.

{% code title="Check an allowed script source" overflow="wrap" %}
```html
<script src="https://cdn.example/probe.js"></script>
```
{% endcode %}

Only use a script location you control or a benign fixture. A host allowlist is exploitable only if useful content can be served there.

</details>

<details open>

<summary>Trust and URL Resolution</summary>

{% code title="Compare nonce values across responses" overflow="wrap" %}
```text
Response A: script nonce value
Response B: script nonce value
Check: unpredictability, reuse, and whether injected markup can obtain it
```
{% endcode %}

A nonce must be present on the relevant element; guessing a placeholder does not bypass CSP.

{% code title="Probe an injected base URL" overflow="wrap" %}
```html
<base href="https://other.example/">
```
{% endcode %}

A missing base-uri restriction can change relative URL resolution, but script fetches still face the effective script policy.

</details>
