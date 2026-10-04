---
title: Open Redirect
description: >-
  Redirect destination probes covering URL parsing, encoded inputs, hostname checks, and redirect chains.
icon: arrow-right-from-bracket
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

# Open Redirect

## Open Redirect — Cheat Sheet

{% hint style="info" %}
**What is Open Redirect?**

An open redirect lets user-controlled input choose a destination outside the intended trust boundary. The decisive result is the resolved browser destination, which may differ from a string check performed before decoding or URL parsing.
{% endhint %}

<details open>

<summary>Destination Parameters</summary>

{% code title="Inspect a redirect without following it" overflow="wrap" %}
```bash
curl -sS -D - -o /dev/null --get 'https://app.example/continue' --data-urlencode 'next=https://other.example/redirect-marker'
```
{% endcode %}

Record status and Location. JavaScript-based redirects require browser inspection.

{% code title="Compare common destination fields" overflow="wrap" %}
```text
next=https://other.example/marker
returnUrl=https://other.example/marker
redirect_uri=https://other.example/marker
continue=https://other.example/marker
```
{% endcode %}

Only parameters actually used by the endpoint matter; names are discovery candidates.

{% code title="Try a scheme-relative destination" overflow="wrap" %}
```text
//other.example/redirect-marker
```
{% endcode %}

The browser inherits the current scheme. Check whether the application requires a local relative path.

</details>

<details open>

<summary>Parser and Encoding Differences</summary>

{% code title="Probe userinfo confusion" overflow="wrap" %}
```text
https://app.example@other.example/redirect-marker
```
{% endcode %}

The hostname is other.example; app.example is userinfo.

{% code title="Probe hostname suffix validation" overflow="wrap" %}
```text
https://app.example.other.example/redirect-marker
https://other-app.example/redirect-marker
```
{% endcode %}

Both destinations are different hosts from app.example.

{% code title="Compare encoded separators" overflow="wrap" %}
```text
%2F%2Fother.example%2Fredirect-marker
%252F%252Fother.example%252Fredirect-marker
```
{% endcode %}

Single and double encoding only work when decoding stages produce an external URL.

{% code title="Inspect a backslash variant" overflow="wrap" %}
```text
https:\\other.example\redirect-marker
```
{% endcode %}

Special-scheme browser URL parsing can normalize backslashes. Server parsers may behave differently.

{% code title="Resolve a candidate in the browser" overflow="wrap" %}
```javascript
const u = new URL("//other.example/redirect-marker", "https://app.example/");
console.log({href: u.href, origin: u.origin, hostname: u.hostname});
```
{% endcode %}

This checks URL parsing, not whether the server accepts the input.

</details>

<details open>

<summary>Chains and Context</summary>

{% code title="Record a redirect chain" overflow="wrap" %}
```bash
curl -sS -L --max-redirs 5 -D - -o /dev/null 'https://app.example/continue?next=https%3A%2F%2Fother.example%2Fmarker'
```
{% endcode %}

Each hop may apply different validation. Keep cookies and tokens out of unrelated destinations.

{% code title="Compare local paths and external targets" overflow="wrap" %}
```text
/dashboard
/dashboard?next=https://other.example/marker
https://other.example/marker
```
{% endcode %}

A local intermediate page can redirect again; inspect the full chain rather than the first hop.

</details>

