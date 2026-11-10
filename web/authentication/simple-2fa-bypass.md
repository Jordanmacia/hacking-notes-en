---
title: "Simple 2FA Bypass | PortSwigger"
description: >-
  Simple 2FA Bypass notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Simple 2FA Bypass

### 2FA Simple Bypass

{% embed URL="https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-simple-bypass" %}

This lab uses two-factor authentication that can be bypassed. We already have a valid user name and password, but we do not have access to the 2FA code sent to the victim. The goal is to access Carlos' account page.

```bash
Your credentials: wiener:peter
Victim's credentials carlos:montoya
```

<figure><img src="../../.gitbook/assets/{0BE8A5AC-9311-40A2-A0D5-1AC4BF391230}.png" alt=""><figcaption></figcaption></figure>

After connecting with Carlos IDs, the server sends a 2FA code by e-mail. By entering this 4-digit code, the query is sent in **POST** to the endpoint **/login2**.

<figure><img src="../../.gitbook/assets/{6DA8DC74-3130-4AB7-98CE-BA6C0AA0A5C4}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{E0B7211B-BDC9-45EF-BFFC-D15F6E9BFF90}.png" alt="" width="499"><figcaption></figcaption></figure>

However, it is possible to completely bypass this step. Instead of submitting code 2FA, simply request access directly to **/my-account**. The server does not check the 2FA validation state correctly and allows access despite the lack of code.

<figure><img src="../../.gitbook/assets/{BBE6644C-6869-4046-9B20-37F42B4188C1}.png" alt="" width="563"><figcaption></figcaption></figure>
