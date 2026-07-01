---
description: >-
  Password Brute Force via Password Change Functionality notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Password Brute Force via Password Change Functionality

### Password Brute-force via Password Change

{% embed URL="https://portswigger.net/web-security/authentication/other-mechanisms/lab-password-brute-force-via-password-change" %}

This lab presents a vulnerability in the functionality of **password change**, allowing an attack by **brute force**. \
The goal is to identify the password of **Carlos**, then to access its page **

**Provided credentials:**

* User: `wiener`
* Password: `peter`

**Target user:**

* `carlos`

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

A section allows you to change the password after authentication. \
When an incorrect **current password** is provided, the application returns a specific error message.

<figure><img src="../../.gitbook/assets/{DC9BF2F7-E41F-4D00-ADF9-7111E3DBF354}.png" alt=""><figcaption></figcaption></figure>

Example of a request sent by the application:

{% code overflow="wrap" %}
```bash
username=wiener&current-password=test&new-password-1=test1234&new-password-2=test123
```
{% endcode %}

If the `current-password` field is invalid, the displayed error indicates that the current password is incorrect.

<figure><img src="../../.gitbook/assets/{498293B7-D204-419C-A18B-8BC457FB303A}.png" alt=""><figcaption></figcaption></figure>

When replacing `wiener` with `carlos` in the query, **the error message remains the same**, as long as the password tested is not the right.configure a Burp Intruder attack

<figure><img src="../../.gitbook/assets/{E3795651-6554-4698-B348-00BE94804022}.png" alt=""><figcaption></figcaption></figure>

However, for **the correct password**, the error message changes:\
instead of the incorrect password, the application indicates that **identification information does not match**.

This difference in response allows us to **distinguish a valid password from an invalid**.

<figure><img src="../../.gitbook/assets/{527509D2-E1A4-41E7-A224-3A9100A5010C}.png" alt=""><figcaption></figcaption></figure>
