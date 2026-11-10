---
title: "Blind SSRF with Out-of-Band Detection | PortSwigger"
description: >-
  Blind SSRF with Out-of-Band Detection notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: server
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
# Blind SSRF with Out-of-Band Detection

### Blind SSRF with Out-of-band Detection

{% embed URL="https://portswigger.net/web-security/SSRF/blind/lab-out-of-band-detection" %}

This lab uses an analysis module that performs an HTTP request to the URL in the **Referer** header when a product page is loaded. /
To solve the lab, you must use this behavior to trigger a request to the public server **Burp Collaborator**.

<figure><img src="../../.gitbook/assets/image (344).png" alt=""><figcaption></figcaption></figure>

We find that the page recovers the value of the header  Referer. /
The aim is therefore to redirect this request to our Collaborator body.

Just send a query containing a malicious  Refererer, for example:

```
Referer: https://ld2xyh6ornbpdovp5ww0sartzk5bt1hq.oastify.com
```

The server then performs an outgoing query, which appears in Burp Collaborator, confirming blind SSRF operation.

<figure><img src="../../.gitbook/assets/image (345).png" alt=""><figcaption></figcaption></figure>
