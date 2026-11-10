---
title: "Bypassing Authentication via Encryption Oracle | PortSwigger"
description: >-
  Bypassing Authentication via Encryption Oracle notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: lightbulb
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
# Bypassing Authentication via Encryption Oracle

### Authentication Bypass via Encryption Oracle

{% embed URL="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-authentication-bypass-via-encryption-oracle" %}

**Description of lab**

This lab has a logical flaw exposing a **server-side encryption **oracle. By exploiting this weakness, it is possible to forge a valid encrypted value in order to bypass authentication, access the admin panel and delete user **carlos**.

Identifier provided:

* User: `wiener`
* Password: `peter`

**Initial observation**

On the login page, the **Stay logged in** option is available.

<figure><img src="../../.gitbook/assets/{3E36DA00-915F-4E99-A834-06AC0A639BAC}.png" alt=""><figcaption></figcaption></figure>

When used, a cookie encrypted in **Base64** is generated and stored on the customer side.

<figure><img src="../../.gitbook/assets/{45D84F5E-FC68-4377-AE0C-264F6B775F2D}.png" alt=""><figcaption></figcaption></figure>

```bash
echo '0HE6oMYJL//S1fLwttqR7WMF3EX4KJmvfFRI53qpVnk=' | base64 -d

# The decoded value is binary ciphertext, not readable text.
```

### Identification of Encryption Oracle

When a valid comment is submitted, no specific response is observed.

<figure><img src="../../.gitbook/assets/{CA4664B4-97B1-454D-BAF5-98D4D7777D0E}.png" alt=""><figcaption></figcaption></figure>

However, if a comment causes an application error (e.g. an invalid email address), the server:

* returns an error message displayed on the screen;

{% code overflow="wrap" %}
```bash
csrf=cFMQUjAyzETtEr8TLsoir7V5p4C3m4ZG&postId=4&comment=test&name=test&email=test&website=https://localhost
```
{% endcode %}

* generates a new cookie `notification`**, encrypted.

The content displayed is for example:

<figure><img src="../../.gitbook/assets/{98731CE0-7072-4F6F-820E-A8ABAAFFE738}.png" alt=""><figcaption></figcaption></figure>

This shows that:

* the server **decrypts the content of the `notification` cookie;

<figure><img src="../../.gitbook/assets/{A516BF0D-8173-48BA-9854-D8E725E90EF8}.png" alt=""><figcaption></figcaption></figure>

The server therefore acts as a **oracle of encryption and decryption**.

* the deciphered text is **reinjected in HTML response**.

<figure><img src="../../.gitbook/assets/{6FA85698-84B5-498A-B262-9B0CAF4181DA}.png" alt=""><figcaption></figcaption></figure>

### Correlation with the Cookie

By injecting the encrypted value of the cookie **

The observed format is:

<figure><img src="../../.gitbook/assets/{2E30F536-1AB8-430A-9F77-F7E116B0D862}.png" alt=""><figcaption></figcaption></figure>

This clearly corresponds to:

* a user name;
* a timestamp.

#### Forgery of an Administrator Identity

The objective is to have the server encrypt the following string:

```bash
administrator:1766913113564
```

<figure><img src="../../.gitbook/assets/{B99DE7CF-7BCE-4058-9E02-DF9F6A451DF9}.png" alt=""><figcaption></figcaption></figure>

To do this, this value is injected into the vulnerable field (invalid comment/email), causing:

* display the error message containing this string;

<figure><img src="../../.gitbook/assets/{F469F5A4-6D70-41BA-9326-889C2BC22AFA}.png" alt=""><figcaption></figcaption></figure>

the generation of a new `notification` cookie, including the text injected.

{% code overflow="wrap" %}
```bash
Set-Cookie: notification=VQbs3ex4CbvKjTm0LM5wuZa79pnAzKI9MEsa1O0MbX%2fJpfl9baj6yL3ryxh4u6nyiWHVwxP7%2fVDPyft%2f1qAbbQ%3d%3d; HttpOnly
```
{% endcode %}

### Encryption Algorithm Identification

By arbitrarily truncating the encrypted value, the server returns the following error

```bash
PTBLGtTtDG1/yaX5fW2o%2bsi968sYeLup8olh1cMT%2b/1Qz8n7f9agG20%3d
```

`Input length must be multiple of 16 when decrypting with padded cipher`

<figure><img src="../../.gitbook/assets/{86526481-7898-40D5-8113-809AAE3C7710}.png" alt=""><figcaption></figcaption></figure>

This clearly indicates the use of **AES with padding**, operating in blocks of **16 bytes**.

<figure><img src="../../.gitbook/assets/{A6A7EDD6-E0F9-4DDC-99CE-CA4AFBE3E432}.png" alt=""><figcaption></figcaption></figure>

#### Cipher Block Manipulation

The problem encountered is the presence of invalid padding characters at the end of the message. /
To remedy this, the injected chain is preceded by filling characters to align the blocks correctly:

```
xxxxxxxxxadministrator:1766913113564
```

<figure><img src="../../.gitbook/assets/{3FB22BF1-1A82-41BE-966D-0E22EFD0D949}.png" alt=""><figcaption></figcaption></figure>

A new encrypted cookie is then generated.

VQbs3ex4CbvKjTm0LM5wuZJqwlVboMZ2IzNuiTfVH6iHj9RZUT59d5kGoS64tVE5wWiEfmp6VbJG%2bb%2fNW5%2bblA%3d%3d

### Cutting and Recomposing the Cookie

By deleting the first **two encrypted blocks** (corresponding to filling), only blocks containing:

<figure><img src="../../.gitbook/assets/{B155871E-4388-4A10-BEB4-7B2665F6EF57}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{C52B4886-B120-45A9-B85C-755072EB80DD}.png" alt=""><figcaption></figcaption></figure>

This final encrypted value is accepted by the server.

```
h4/UWVE%2bfXeZBqEuuLVROcFohH5qelWyRvm/zVufm5Q%3d
```

<figure><img src="../../.gitbook/assets/{9B975810-3156-49D5-BBE6-87F32FCBF48B}.png" alt=""><figcaption></figcaption></figure>

#### Contouring Authentication

Final steps:

1. Delete the existing session cookie.
2. Replace the value of the cookie **
3. Refresh the page.

<figure><img src="../../.gitbook/assets/{F7D93958-A273-4244-8FE3-5A0243528964}.png" alt=""><figcaption></figcaption></figure>
