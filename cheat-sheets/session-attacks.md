---
title: Session Attacks
description: >-
  Session lifecycle checks for fixation, login rotation, logout revocation, expiry, and parallel devices.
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

<summary>Creation and Rotation</summary>

{% code title="Capture pre-login session state" overflow="wrap" %}
```bash
curl -i -c before-login.txt 'https://app.example/login'
```
{% endcode %}

Record the identifier and attributes before authentication.

{% code title="Compare the post-login identifier" overflow="wrap" %}
```text
Pre-login session ID -> authenticate test account -> post-login session ID
```
{% endcode %}

Rotation prevents a known anonymous session ID from becoming a usable authenticated identifier.

{% code title="Try the original identifier after login" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/whoami' -b before-login.txt
```
{% endcode %}

A rotation is meaningful only if the original identifier no longer grants authenticated access.

{% code title="Compare independent login sessions" overflow="wrap" %}
```text
Login on browser A -> login on browser B -> compare identifiers and access
```
{% endcode %}

Separate logins should not unexpectedly share a predictable identifier.

</details>

<details open>

<summary>Invalidation and Binding</summary>

{% code title="Replay after logout" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/whoami' -H 'Cookie: session=PRE_LOGOUT_SESSION'
```
{% endcode %}

Browser cookie removal alone is not server-side revocation.

{% code title="Check password-change invalidation" overflow="wrap" %}
```text
Create sessions A and B -> change password in A -> read whoami in B
```
{% endcode %}

Compare behavior against the application's promised session-revocation policy.

{% code title="Check idle and absolute expiry" overflow="wrap" %}
```text
Fresh session -> idle until configured timeout -> protected read
Active session -> pass absolute lifetime -> protected read
```
{% endcode %}

A refreshed cookie expiry and a server-side expiry are distinct controls.

{% code title="Compare privilege transitions" overflow="wrap" %}
```text
Ordinary login -> elevate with password/MFA -> reuse earlier session state
```
{% endcode %}

Check that elevated privileges are not accidentally attached to an old or low-assurance session.

</details>
