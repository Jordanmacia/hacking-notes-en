---
title: "Unprotected Admin Functionality | PortSwigger"
description: >-
  Unprotected Admin Functionality notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Unprotected Admin Functionality

### Unprotected Admin Functionality

{% embed URL="https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality" %}

This lab displays an accessible administration panel without any form of access control.

#### Objective

Delete user **carlos** via the administration interface.

#### Analysis

By exploring directories, for example with **gobuster**, hidden paths can be identified:

{% code overflow="wrap" %}
```bash
gobuster dir -u https://0a7a004004ed1cdf8016bc3f0056007f.web-security-academy.net/ -w /usr/share/SecLists/Discovery/Web-Content/common.txt -t 50
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (259).png" alt="" width="495"><figcaption></figcaption></figure>

The **robots file. txt** reveals a sensitive URL pointing to the administration panel: /
`/administrator-panel`

<figure><img src="../../.gitbook/assets/image (258).png" alt=""><figcaption></figcaption></figure>

By accessing this unprotected interface directly, users can be managed. /
Simply select the user **carlos** and delete it.
