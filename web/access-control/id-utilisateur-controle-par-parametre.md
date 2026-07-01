---
description: >-
  User ID Controlled by Parameter notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# User ID Controlled by Parameter

### User ID Controlled by Request Parameter

{% embed url="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter" %}

This lab presents a vulnerability of horizontal elevation of privileges** on the user account page. \
To resolve the lab, you need to recover the **user API key&#x20;** **carlos**  and submit it as a solution. \
You can connect with the following identifiers: **wiener:peter**.

<figure><img src="../../.gitbook/assets/image (266).png" alt=""><figcaption></figcaption></figure>

In our own user panel (that of  wiener ), we observe that the account ID is transmitted in a URL parameter.

By changing this parameter and replacing our ID with  carlos, for example:

```bash
/my-account?id=carlos
```

The page then displays  carlos  account information, allowing us to recover its ** API key**.

<figure><img src="../../.gitbook/assets/image (267).png" alt=""><figcaption></figcaption></figure>
