---
title: Cookie Security
description: >-
  Session cookie checks for transport, script access, SameSite behavior, domain scope, and name collisions.
icon: cookie-bite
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

# Cookie Security

## Cookie Security — Cheat Sheet

{% hint style="info" %}
**What is Cookie Security?**

Cookies carry browser state according to their domain, path, and security attributes. Cookie security combines those attributes with server-side session handling; hiding a cookie from JavaScript does not prevent requests from using it.
{% endhint %}

<details open>

<summary>Attribute Inspection</summary>

{% code title="Capture Set-Cookie headers" overflow="wrap" %}
```bash
curl -sS -D - -o /dev/null 'https://app.example/login'
```
{% endcode %}

Inspect every cookie set across the login redirect chain.

{% code title="Compare a host-bound session cookie" overflow="wrap" %}
```http
Set-Cookie: __Host-session=OPAQUE_VALUE; Secure; HttpOnly; Path=/; SameSite=Lax
```
{% endcode %}

The __Host- prefix requires Secure, Path=/, and no Domain attribute in supporting browsers.

{% code title="Compare cross-site cookie requirements" overflow="wrap" %}
```http
Set-Cookie: session=OPAQUE_VALUE; Secure; HttpOnly; SameSite=None
```
{% endcode %}

SameSite=None requires Secure in modern browsers. Browser privacy rules can still block third-party cookies.

{% code title="Inspect JavaScript-visible cookies" overflow="wrap" %}
```javascript
console.log(document.cookie);
```
{% endcode %}

HttpOnly cookies are absent from this view but still accompany eligible requests.

</details>

<details open>

<summary>Scope and Ambiguity</summary>

{% code title="Compare host-only and domain scope" overflow="wrap" %}
```http
Set-Cookie: marker=1; Path=/
Set-Cookie: marker=1; Domain=example.com; Path=/
```
{% endcode %}

Domain scope can expose a cookie across subdomains; path is not a strong security boundary.

{% code title="Probe duplicate cookie parsing" overflow="wrap" %}
```http
Cookie: session=VALUE_A; session=VALUE_B
```
{% endcode %}

Inspect whether the server selects the first or last value. Browser storage may create duplicates with different paths.

{% code title="Check transport downgrade behavior" overflow="wrap" %}
```text
HTTPS session established -> HTTP URL -> inspect cookie transmission and redirects
```
{% endcode %}

Secure cookies should not be sent over ordinary HTTP. HSTS can prevent the downgrade navigation.

{% code title="Compare deletion attributes" overflow="wrap" %}
```http
Set-Cookie: session=; Max-Age=0; Path=/; Secure; HttpOnly
```
{% endcode %}

Deletion must match the stored name, domain, and path; server-side invalidation is still required.

</details>
