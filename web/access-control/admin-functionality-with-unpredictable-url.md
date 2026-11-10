---
title: "Admin Functionality with Unpredictable URL | PortSwigger"
description: >-
  Admin Functionality with Unpredictable URL notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Admin Functionality with Unpredictable URL

### Unprotected Admin Functionality with Unpredictable URL

{% embed URL="https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality-with-unpredictable-URL" %}

This lab contains an unprotected administration panel. This is at a URL that is difficult to guess, but the location is revealed somewhere in the application.

To solve the lab, you must access the admin panel and then delete the user **carlos**.

<figure><img src="../../.gitbook/assets/image (260).png" alt=""><figcaption></figcaption></figure>

By inspecting the source code of the page, we discover the route used by the administration interface:

```bash
/admin-u4m901
```

<figure><img src="../../.gitbook/assets/image (261).png" alt=""><figcaption></figcaption></figure>
