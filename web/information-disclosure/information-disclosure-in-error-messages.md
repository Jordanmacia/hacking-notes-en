---
title: "Information Disclosure in Error Messages | PortSwigger"
description: >-
  Information Disclosure in Error Messages notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Information Disclosure in Error Messages

### Information Disclosure in Error Messages

{% embed URL="https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-in-error-messages" %}

**Lab objective**

This lab is based on too verbose ** error messages** which reveal sensitive information about the application. /
The objective is to identify and submit the version of a vulnerable third party framework** used by the server.

**Observation initiale**

By manipulating the `productId` parameter with a non-existent value, for example:

```bash
/product?productId=ufeenu
```

The application returns a **detailed error page** instead of a generic message.

<figure><img src="../../.gitbook/assets/image (195).png" alt=""><figcaption></figcaption></figure>

**Disclosed information**

The error message explicitly sets out internal details of the application, including the framework used and its exact version.

In this case, the error reveals that the application works with:

```bash
Apache Struts 2 2.3.31
```
