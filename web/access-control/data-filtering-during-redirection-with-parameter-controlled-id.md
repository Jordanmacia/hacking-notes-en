---
description: >-
  Data Filtering During Redirection with Parameter Controlled Id notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: user-lock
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
# Data Filtering During Redirection with Parameter Controlled Id

### User ID Controlled by Request Parameter with Data Leakage in Redirect

{% embed URL="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-data-leakage-in-redirect" %}

This lab presents an access control vulnerability in which sensitive information is disclosed in the body of a redirect response. /
The goal is to get the API key from the  carlos  user and submit it in solution. /
Credentials provided: **wiener:peter**

#### **Analysis and Exploitation**

When we try to access  carlos  account via:

```bash
/my-account?id=carlos
```

<figure><img src="../../.gitbook/assets/image (275).png" alt="" width="563"><figcaption></figcaption></figure>

The application automatically redirects us to the login page.

To exploit this, **intercept the redirect response**, which involves modifying the proxy configuration to capture the ** responses even without Content-Type** headers.

<figure><img src="../../.gitbook/assets/image (273).png" alt=""><figcaption></figcaption></figure>

By intercepting the answer from:

```bash
/my-account?id=carlos
```

<figure><img src="../../.gitbook/assets/image (274).png" alt=""><figcaption></figcaption></figure>

Another approach would have been to configure a rule in the proxy to **replace code 302 Found with a 200 OK**, which would allow the disclosed content to be displayed directly.

<figure><img src="../../.gitbook/assets/image (276).png" alt="" width="563"><figcaption></figcaption></figure>
