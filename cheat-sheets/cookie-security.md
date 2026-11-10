---
title: "Cookie Security Cheat Sheet: SameSite, HttpOnly and Scope"
description: >-
  Cookie security checks for Secure, HttpOnly, SameSite, prefixes, domain and path scope, session fixation, cookie tossing and storage limits.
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

<summary>Cookie Flags &amp; Attributes</summary>

{% code title="the secure default" overflow="wrap" %}
```http
Set-Cookie: sid=...; HttpOnly; Secure; SameSite=Lax; Path=/
```
{% endcode %}

{% code title="XSS impact amplifier" overflow="wrap" %}
```text
Missing HttpOnly on session cookie
```
{% endcode %}

{% code title="transport exposure" overflow="wrap" %}
```text
Missing Secure flag
```
{% endcode %}

{% code title="CSRF reachability" overflow="wrap" %}
```text
SameSite=None; Secure (cross-site send enabled)
```
{% endcode %}

{% code title="implicit-default trap" overflow="wrap" %}
```powershell
Set-Cookie with no SameSite (browser default = Lax)
```
{% endcode %}

{% code title="token-lifetime review" overflow="wrap" %}
```text
Expires/Max-Age far in the future on auth cookie
```
{% endcode %}

{% code title="Strict usability tradeoff" overflow="wrap" %}
```text
SameSite=Strict on the session, separate Lax read cookie
```
{% endcode %}

</details>

<details open>

<summary>Cookie Prefixes &amp; Hardening</summary>

{% code title="strongest cookie binding" overflow="wrap" %}
```http
Set-Cookie: __Host-sid=...; Secure; Path=/
```
{% endcode %}

{% code title="weaker prefix" overflow="wrap" %}
```http
Set-Cookie: __Secure-sid=...; Secure; Domain=example.com
```
{% endcode %}

{% code title="prefix enforcement check" overflow="wrap" %}
```text
Strip a __Host- cookie's Secure flag and replay
```
{% endcode %}

{% code title="path is not a boundary" overflow="wrap" %}
```http
Set-Cookie: sid=...; Path=/admin (path scoping)
```
{% endcode %}

{% code title="leakage audit" overflow="wrap" %}
```text
Compare cookie set on HTTPS vs accessible on HTTP
```
{% endcode %}

{% code title="third-party isolation" overflow="wrap" %}
```text
Partitioned (CHIPS): Set-Cookie: id=...; Secure; SameSite=None; Partitioned
```
{% endcode %}

</details>

<details open>

<summary>Cookie Scoping &amp; Domain Abuse</summary>

{% code title="overly broad scope" overflow="wrap" %}
```http
Set-Cookie: id=...; Domain=.example.com
```
{% endcode %}

{% code title="least-privilege scope" overflow="wrap" %}
```text
Host-only cookie (no Domain attribute)
```
{% endcode %}

{% code title="upward scoping rule" overflow="wrap" %}
```text
Set cookie on example.com from sub.example.com
```
{% endcode %}

{% code title="PSL / supercookie defense" overflow="wrap" %}
```text
Attempt Domain=com / Domain=co.uk (public suffix)
```
{% endcode %}

{% code title="trust-zone mapping" overflow="wrap" %}
```text
Shared cookie between app.example.com and login.example.com
```
{% endcode %}

{% code title="isolation verification" overflow="wrap" %}
```http
host:1.example.com vs 2.example.com cookie isolation
```
{% endcode %}

</details>

<details open>

<summary>Session Fixation</summary>

{% code title="core fixation test" overflow="wrap" %}
```text
Capture sid pre-login, authenticate, compare sid
```
{% endcode %}

{% code title="URL-based fixation delivery" overflow="wrap" %}
```text
https://app.example.com/?sessionid=KNOWN
```
{% endcode %}

{% code title="XSS-assisted fixation" overflow="wrap" %}
```javascript
document.cookie='sid=KNOWN' from XSS on a subdomain
```
{% endcode %}

{% code title="privilege-boundary rotation" overflow="wrap" %}
```text
Test fixation after step-up / re-auth, not just login
```
{% endcode %}

{% code title="fixation via tossing" overflow="wrap" %}
```text
Set a second cookie that shadows the real session
```
{% endcode %}

</details>

<details open>

<summary>Cookie Injection &amp; Tossing</summary>

{% code title="subdomain trust abuse" overflow="wrap" %}
```javascript
document.cookie='session=evil; domain=.example.com; path=/'
```
{% endcode %}

{% code title="scope precedence trick" overflow="wrap" %}
```text
Set duplicate-name cookie at more specific Path to win precedence
```
{% endcode %}

{% code title="CRLF cookie injection" overflow="wrap" %}
```text
Inject via header: param=val%0D%0ASet-Cookie:%20admin=1
```
{% endcode %}

{% code title="value delimiter injection" overflow="wrap" %}
```text
name=val; injected=value (semicolon/comma in cookie value)
```
{% endcode %}

{% code title="the hardening fix" overflow="wrap" %}
```text
__Host- prefix to block tossing
```
{% endcode %}

{% code title="parser ambiguity probe" overflow="wrap" %}
```text
Compare server parsing of multiple same-name cookies
```
{% endcode %}

</details>

<details open>

<summary>Cookie Jar Overflow &amp; Eviction</summary>

{% code title="per-domain cap abuse" overflow="wrap" %}
```text
Set 180+ junk cookies for a domain to evict the real one
```
{% endcode %}

{% code title="double-submit defeat" overflow="wrap" %}
```text
Evict a __Host-CSRF token, leaving a stale tossed one
```
{% endcode %}

{% code title="size-limit DoS" overflow="wrap" %}
```text
Exceed the ~4KB per-cookie size limit
```
{% endcode %}

{% code title="fallback-behavior test" overflow="wrap" %}
```text
Overflow then observe whether the session falls back insecurely
```
{% endcode %}

{% code title="persistent DoS" overflow="wrap" %}
```text
Cookie bomb across shared subdomain to break victim's site
```
{% endcode %}

</details>
