---
title: "Session Attacks Cheat Sheet: Fixation, Tokens and Logout Checks"
description: >-
  Session security tests for fixation, predictable identifiers, cookie scope, token rotation, logout invalidation and session lifecycle flaws.
icon: fingerprint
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

# Session Attacks

## Session Attacks — Cheat Sheet

{% hint style="info" %}
**What are Session Attacks?**

Session attacks exploit weaknesses in how an application creates, binds, rotates, or invalidates login state. A session identifier must remain secret and unpredictable, and its server-side privileges must reflect the user's current authentication state.
{% endhint %}

<details open>

<summary>Session Fixation</summary>

{% code title="core fixation test" overflow="wrap" %}
```text
Set a known session ID before login, then authenticate
```
{% endcode %}

{% code title="delivery of the fixed ID" overflow="wrap" %}
```http
Cookie: SESSIONID=attacker_known_value
```
{% endcode %}

{% code title="confirmation step" overflow="wrap" %}
```text
Compare SESSIONID before vs after login
```
{% endcode %}

</details>

<details open>

<summary>Weak &amp; Predictable Session IDs</summary>

{% code title="randomness analysis" overflow="wrap" %}
```text
Collect 100+ tokens and analyze entropy (Burp Sequencer)
```
{% endcode %}

{% code title="structure inspection" overflow="wrap" %}
```text
Decode the token (base64 / hex)
```
{% endcode %}

{% code title="predictability test" overflow="wrap" %}
```text
Increment/decrement a numeric session or 'remember-me' token
```
{% endcode %}

</details>

<details open>

<summary>Cookie Attributes &amp; Scope</summary>

{% code title="the secure default" overflow="wrap" %}
```http
Set-Cookie: id=...; HttpOnly; Secure; SameSite=Lax
```
{% endcode %}

{% code title="XSS impact amplifier" overflow="wrap" %}
```text
Check for missing HttpOnly on the session cookie
```
{% endcode %}

{% code title="scope abuse" overflow="wrap" %}
```text
Domain=.example.com (overly broad scope)
```
{% endcode %}

{% code title="pairs with CSRF testing" overflow="wrap" %}
```text
SameSite=None — test CSRF reachability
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

{% code title="the hardening fix" overflow="wrap" %}
```text
__Host-session=...; Secure; Path=/ (no Domain)
```
{% endcode %}

{% code title="edge-case DoS/logic" overflow="wrap" %}
```text
Send many junk cookies to evict the real one (cookie jar overflow)
```
{% endcode %}

</details>

<details open>

<summary>Logout &amp; Invalidation</summary>

{% code title="broken server-side invalidation" overflow="wrap" %}
```text
Replay the session token after clicking logout
```
{% endcode %}

{% code title="session-not-revoked" overflow="wrap" %}
```text
Use an old token after a password change
```
{% endcode %}

{% code title="JWT-specific pitfall" overflow="wrap" %}
```text
Reuse a JWT after 'logout'
```
{% endcode %}

</details>
