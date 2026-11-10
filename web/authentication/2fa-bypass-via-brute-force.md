---
title: "2FA Bypass via Brute Force | PortSwigger"
description: >-
  2FA Bypass via Brute Force notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# 2FA Bypass via Brute Force

### 2FA Bypass Using a Brute-force Attack

{% embed URL="https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-bypass-using-a-brute-force-attack" %}

This lab has two factors that are vulnerable to brute force attack. /
User IDs are already known, but the 2FA verification code is not accessible. /
The objective is to force the MFA code in order to access the account of **Carlos**.

* **Victime**: `carlos`
* **Password**: `montoya`

<figure><img src="../../.gitbook/assets/{4DED2AEE-EA63-4072-9E04-BAF3CFC206DC}.png" alt=""><figcaption></figcaption></figure>

**2FA Authentication Context**

After a successful connection with the username and password, the application requires an MFA code.

The server-side query looks like this:

```bash
csrf=pqkmb1Cny2T3wbbgKEdqZPweWFpyCv0A&mfa-code=1234
```

**Problem met**

* When testing several MFA codes, the server indicates that the **token CSRF is no longer valid**.

<figure><img src="../../.gitbook/assets/{C01D1654-0FBB-418B-9281-E7AE950854A1}.png" alt="" width="464"><figcaption></figcaption></figure>

* The application then automatically redirects to the login page.

With each new access to the login page, a **new token CSRF** is generated.

This prevents a direct brute force attack on the `mfa-code` parameter.

<figure><img src="../../.gitbook/assets/{AA71B106-2316-4CD6-ADDA-6F8FA67512DD}.png" alt=""><figcaption></figcaption></figure>

**Setting up the solution (Burp Suite)**

To circumvent this protection, a **macro** is used to automatically regenerate a valid CSRF token at each attempt.

<figure><img src="../../.gitbook/assets/{CC2731F5-E07D-487D-8B38-81D8336FEA6B}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{3EF5EB33-F316-4FF5-AFDA-E9FEFFC38E36}.png" alt="" width="461"><figcaption></figcaption></figure>

**Steps:**

1. Create a new **macro** in Burp Suite.

<figure><img src="../../.gitbook/assets/{595C3E70-CED1-4912-A6E8-C88D680E9903}.png" alt="" width="459"><figcaption></figcaption></figure>

* Include the following requests in the macro:
* `GET /login`
* `POST /login`
* `GET /login2`

<figure><img src="../../.gitbook/assets/{3863FEBE-6FF4-468F-B4D3-A7747BA24BD0}.png" alt=""><figcaption></figcaption></figure>

1. Verify that the macro allows to extract a **new token CSRF** at each execution.

<figure><img src="../../.gitbook/assets/{C488BB59-A9A6-4DFB-B938-5A3750FFBD80}.png" alt=""><figcaption></figcaption></figure>

The macro is now ready and functional.

**MFA Code Brute-Force Attack**

1. Intercept the `POST` query containing the `mfa-code` parameter.

<figure><img src="../../.gitbook/assets/{E49939DA-088C-4E64-96CC-34CD2A46A4F4}.png" alt=""><figcaption></figcaption></figure>

* Send this request to **Intruder**.
* Set payload on the `mfa-code` field.
* Set a range of values from **0000 to 9999**, with a format of **4 required digits**.

<figure><img src="../../.gitbook/assets/{C0CE4BB8-36E4-47F9-BC97-82B1FFB7FB68}.png" alt="" width="394"><figcaption></figcaption></figure>

Associate the macro so that **CSRF is automatically updated** to each query.

<figure><img src="../../.gitbook/assets/{C167ABD2-994F-4D27-B3BE-B95DFB48A301}.png" alt=""><figcaption></figcaption></figure>

**Result**

* The CSRF token changes correctly with each attempt.
* When a valid MFA code is tested, the server response differs.
* The correct code is identifiable by a **`302 Found`** response, indicating a successful redirect to the user account.

<figure><img src="../../.gitbook/assets/{D4634311-3A29-461E-9A0E-79F7D5407B5F}.png" alt=""><figcaption></figcaption></figure>
