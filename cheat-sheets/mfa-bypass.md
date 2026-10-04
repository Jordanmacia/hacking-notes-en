---
title: MFA Bypass
description: >-
  Second-factor workflow checks for challenge binding, alternate routes, recovery codes, remembered devices, and step-up enforcement.
icon: mobile-screen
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

# MFA Bypass

## MFA Bypass — Cheat Sheet

{% hint style="info" %}
**What is MFA Bypass?**

MFA bypass occurs when an application grants privileges that require a second factor without a valid second-factor decision. The relevant boundary is server-side authentication state, not whether the browser displays or hides the challenge screen.
{% endhint %}

<details open>

<summary>Challenge and Session Binding</summary>

{% code title="Try a protected read before factor completion" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/whoami' -H 'Cookie: session=PRE_MFA_SESSION'
```
{% endcode %}

Compare accessible privileges before and after MFA.

{% code title="Swap challenge identifiers across sessions" overflow="wrap" %}
```json
{"challenge_id":"CHALLENGE_A","code":"CODE_FROM_SESSION_B"}
```
{% endcode %}

Use two test accounts and their valid codes to check binding.

{% code title="Replay a completed challenge" overflow="wrap" %}
```json
{"challenge_id":"CONSUMED_CHALLENGE","code":"PREVIOUS_VALID_CODE"}
```
{% endcode %}

Replay acceptance is meaningful only if it creates a new privileged session or action.

{% code title="Inspect client-supplied success flags" overflow="wrap" %}
```json
{"challenge_id":"CHALLENGE_A","verified":true}
```
{% endcode %}

The backend should derive verification from the factor check, not a request field.

</details>

<details open>

<summary>Alternate Authentication and Recovery</summary>

{% code title="Compare authentication channels" overflow="wrap" %}
```text
Web login, mobile login, API token issue, federated login
```
{% endcode %}

Each channel should satisfy the account's required assurance policy.

{% code title="Check recovery-code single use" overflow="wrap" %}
```text
Redeem one test recovery code -> attempt the same code again
```
{% endcode %}

Recovery codes are alternate factors and should be invalidated as specified.

{% code title="Check remembered-device scope" overflow="wrap" %}
```text
Remember device on account A -> reuse marker on account B
```
{% endcode %}

Device trust should bind to the intended account and expire according to policy.

{% code title="Check sensitive step-up actions" overflow="wrap" %}
```text
Low-assurance session -> change MFA settings or export recovery codes
```
{% endcode %}

Disabling factors and issuing recovery material usually require a fresh high-assurance check.

</details>
