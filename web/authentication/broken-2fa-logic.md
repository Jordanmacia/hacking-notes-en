---
title: "Broken 2FA Logic | PortSwigger"
description: >-
  Broken 2FA Logic notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: key
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---
# Broken 2FA Logic

### 2FA Broken Logic

{% embed URL="https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-broken-logic" %}

The application introduces two-factor authentication: /
After login/password, a **code 2FA** is sent by **email**. /
We have:

* Our credentials: `wiener:peter`
* The victim's username: `carlos`

<figure><img src="../../.gitbook/assets/{EADD372C-6B83-488A-A6BF-33E63F7E8275}.png" alt=""><figcaption></figcaption></figure>

Access to **mail server** to receive 2FA codes

<figure><img src="../../.gitbook/assets/image (247).png" alt=""><figcaption></figcaption></figure>

#### Observed Operation

1. After the first login step, the application sends a 2FA code by email.
2. The second step (`/login2`) checks this code.
3. The user for which the 2FA is valid is determined via the **`verify`** cookie.

Example of a request to the second step:

```http
GET /login2 HTTP/2
Host: 0a7500ab0376700f81a18e2c00f200a8.web-security-academy.net
Cookie: session=cNFHPofUz1wxXQpsZZN7yIiKQklG1Ygd; verify=carlos
```

Here, we force the `verify` cookie to `carlos` so that the 2FA check is done on the victim's account.

#### Brute-Forcing the 2FA Code

1. The 2FA validation request is sent to **Intruder** (or equivalent) by targeting the request containing:

```bash
mfa-code=XXXXX
```

<figure><img src="../../.gitbook/assets/{9AC3C534-94B3-419B-9333-3E1B1CDBE72D}.png" alt=""><figcaption></figcaption></figure>

* The **payload** is configured to test all possible combinations of code, from `0000` to `9999` (i.e. 10,000 values).

We use the cookie:

```bash
verify=carlos
```

* for all code tests to be performed on the account of **carlos**.

<figure><img src="../../.gitbook/assets/{74BA9A5C-1D63-4A53-933F-98E8280A06FF}.png" alt=""><figcaption></figcaption></figure>

* In the settings, a ** filter condition** is added to the response to ignore those that contain the message:
* `Incorrect security code`

<figure><img src="../../.gitbook/assets/{8FB4058E-CA1B-4381-919C-D636554A5B71}.png" alt=""><figcaption></figcaption></figure>

1. We're launching the brutal force attack.
2. Among the responses, we find the one that no longer contains the error message and returns a ** HTTP code 302** (direction). /
→ This answer corresponds to **code 2FA correct** on behalf of **carlos**.

<figure><img src="../../.gitbook/assets/{E0F88A65-57C7-47C7-B14C-78FEB9C9801C}.png" alt=""><figcaption></figcaption></figure>
