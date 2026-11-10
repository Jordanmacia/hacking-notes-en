---
title: "Information Disclosure on a Debug Page | PortSwigger"
description: >-
  Information Disclosure on a Debug Page notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: eye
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
# Information Disclosure on a Debug Page

### Information Disclosure on Debug Page

{% embed URL="https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-on-debug-page" %}

**Description of lab**

This lab contains a debugging page that discloses sensitive information about the application. /
The objective is to identify and submit the environment variable **SECRET/ KEY**.

**Observation initiale**

By intercepting HTTP requests, we see the sending of a **GET** query containing a  socket key -related parameter. /
This indicates the presence of exposed debugging or diagnostic mechanisms.

**Analysis with Burp Suite**

* By exploring the **Map Site** of Burp Suite, a sensitive page is identified.
* A **phpinfo** page is accessible, which is a critical information leak.

<figure><img src="../../.gitbook/assets/image (197).png" alt=""><figcaption></figcaption></figure>

**Vulnerable resource**

Path identified:

```bash
/cgi-bin/phpinfo.php
```

This page displays the full configuration of PHP, including environment variables.

**Disclosed sensitive data**

On the `phpinfo.php` page, the following variable is displayed:

* **SECRET/_KEY** :

<figure><img src="../../.gitbook/assets/image (198).png" alt=""><figcaption></figcaption></figure>
