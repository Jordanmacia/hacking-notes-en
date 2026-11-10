---
title: "User Id Controlled by Parameter | PortSwigger"
description: >-
  User Id Controlled by Parameter notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# User Id Controlled by Parameter

### User ID Controlled by Request Parameter

{% embed URL="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter" %}

This lab presents a **horizontal privilege escalation** issue on the user account page. /
To resolve the lab, you need to recover the **user API key&#x20;** **carlos**  and submit it as a solution. /
You can connect with the following credentials: **wiener:peter**.

<figure><img src="../../.gitbook/assets/image (266).png" alt=""><figcaption></figcaption></figure>

In our own user panel (that of  wiener ), we observe that the account ID is transmitted in a URL parameter.

By changing this parameter and replacing our ID with  carlos, for example:

```bash
/my-account?id=carlos
```

The page then displays  carlos  account information, allowing us to recover its ** API key**.

<figure><img src="../../.gitbook/assets/image (267).png" alt=""><figcaption></figcaption></figure>
