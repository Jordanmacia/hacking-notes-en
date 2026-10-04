---
title: Account Takeover
description: >-
  Account recovery and identity-binding checks for reset tokens, email changes, federated linking, and session recovery.
icon: user-shield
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

# Account Takeover

## Account Takeover — Cheat Sheet

{% hint style="info" %}
**What is Account Takeover?**

Account takeover occurs when a user can gain control of another account through authentication, recovery, or identity-binding flaws. Tests need two isolated accounts and a verified change in account access, rather than user enumeration or a suspicious response alone.
{% endhint %}

<details open>

<summary>Recovery Flow</summary>

{% code title="Request a reset for a test account" overflow="wrap" %}
```bash
curl -i 'https://app.example/password/reset' --data-urlencode 'email=account-a@example.com'
```
{% endcode %}

Record token delivery and associated account without guessing tokens.

{% code title="Check token-to-account binding" overflow="wrap" %}
```text
Request token for account A -> submit token with account B's identifier
```
{% endcode %}

A valid reset token should not authorize a different account.

{% code title="Replay a consumed token" overflow="wrap" %}
```text
Complete reset with token -> submit the same token again
```
{% endcode %}

Single-use enforcement should occur server-side and atomically.

{% code title="Check reset link host construction" overflow="wrap" %}
```bash
curl -i 'https://app.example/password/reset' -H 'X-Forwarded-Host: reset-probe.example' --data-urlencode 'email=account-a@example.com'
```
{% endcode %}

Inspect the delivered message. A forwarded header matters only if it influences the link's actual destination.

</details>

<details open>

<summary>Identity Changes and Linking</summary>

{% code title="Check email-change confirmation" overflow="wrap" %}
```json
{"new_email":"account-b@example.com"}
```
{% endcode %}

Changing a login identity may require current-password verification and confirmation of the new address.

{% code title="Compare unverified federated email linking" overflow="wrap" %}
```text
Local account A -> federated identity claiming A's email -> inspect link policy
```
{% endcode %}

Linking must consider verified identity and issuer, not a supplied email string alone.

{% code title="Check recovery after MFA enrollment" overflow="wrap" %}
```text
Enable MFA -> password reset -> login again -> inspect MFA requirement
```
{% endcode %}

Recovery should follow an explicit policy; silently losing MFA can undermine the account's assurance.

{% code title="Verify account control without broad changes" overflow="wrap" %}
```text
Read whoami -> inspect account ID -> change a harmless profile marker -> restore marker
```
{% endcode %}

Use a minimal proof and record the exact account-bound operation.

</details>
