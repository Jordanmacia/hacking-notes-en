---
title: Clickjacking
description: >-
  Framing proofs, anti-framing header checks, overlay alignment, and sensitive-action validation.
icon: hand-pointer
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

# Clickjacking

## Clickjacking — Cheat Sheet

{% hint style="info" %}
**What is Clickjacking?**

Clickjacking embeds an application interface inside another page and disguises or overlays it so a user interacts with unintended controls. The issue requires successful framing and a meaningful action that remains available in that embedded browser context.
{% endhint %}

<details open>

<summary>Framing Controls</summary>

{% code title="Inspect anti-framing response headers" overflow="wrap" %}
```bash
curl -sS -D - -o /dev/null 'https://app.example/settings'
```
{% endcode %}

Check enforced CSP frame-ancestors and X-Frame-Options. Report-only CSP does not prevent embedding.

{% code title="Build a visible framing baseline" overflow="wrap" %}
```html
<iframe src="https://app.example/settings" width="1000" height="700"></iframe>
```
{% endcode %}

Test in a browser from a different origin and inspect console framing errors.

{% code title="Compare policy examples" overflow="wrap" %}
```http
Content-Security-Policy: frame-ancestors 'self'
X-Frame-Options: SAMEORIGIN
```
{% endcode %}

frame-ancestors controls embedding ancestors; frame-src controls frames loaded by the page.

</details>

<details open>

<summary>Overlay Proof</summary>

{% code title="Align a visible action marker" overflow="wrap" %}
```html
<style>
iframe {position:absolute;top:0;left:0;width:1000px;height:700px;opacity:.35;z-index:2;}
#marker {position:absolute;top:220px;left:360px;z-index:1;}
</style>
<button id="marker">Alignment marker</button>
<iframe src="https://app.example/settings"></iframe>
```
{% endcode %}

Start semi-transparent and align against a harmless setting before reducing visibility.

{% code title="Check whether login survives framing" overflow="wrap" %}
```text
Top-level login -> cross-origin iframe -> inspect authenticated UI
```
{% endcode %}

Third-party cookie restrictions can prevent the sensitive interface from being available.

{% code title="Compare confirmation steps" overflow="wrap" %}
```text
Initial button -> confirmation dialog -> password or MFA prompt
```
{% endcode %}

A frameable page is not sufficient if the sensitive action requires an effective independent confirmation.

</details>

<details open>

<summary>Coverage</summary>

{% code title="Test route-specific headers" overflow="wrap" %}
```text
Login, account settings, payment settings, administrative route
```
{% endcode %}

Policies can differ across pages and error responses.

{% code title="Inspect nested ancestry" overflow="wrap" %}
```html
<iframe src="https://embedding.example/intermediate"></iframe>
```
{% endcode %}

All ancestors must satisfy frame-ancestors. Test actual nesting rather than assuming one allowed parent permits arbitrary outer frames.

</details>
