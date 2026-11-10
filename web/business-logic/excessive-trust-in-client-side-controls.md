---
title: "Excessive Trust in Client-Side Controls | PortSwigger"
description: >-
  Excessive Trust in Client-Side Controls notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: lightbulb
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
# Excessive Trust in Client-Side Controls

### Excessive Trust in Client-side Controls

{% embed URL="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-excessive-trust-in-client-side-controls" %}

**Description of lab**

This application does not properly validate the data sent by the client. /
It is possible to exploit a logical flaw in the purchasing process in order to change the price of a product. /
The objective is to buy a **

Identifier provided:

* **User**: wiener
* **Password**: peter

**Behavioral analysis**

A shopping cart is available on the website

<figure><img src="../../.gitbook/assets/image (211).png" alt=""><figcaption></figcaption></figure>

When adding a product to the basket, a **POST** query is sent with several parameters, including price.

<figure><img src="../../.gitbook/assets/image (212).png" alt=""><figcaption></figcaption></figure>

Example of a query observed during a standard addition to the basket:

```bash
productId=1&redir=PRODUCT&quantity=1&price=133700
```

The **price** parameter is fully controlled by the client and is not properly checked on the server side.

**Exploitation**

By manually changing the value of the **price** parameter in the query, for example:

```bash
productId=1&redir=PRODUCT&quantity=1&price=0
```

<figure><img src="../../.gitbook/assets/image (213).png" alt=""><figcaption></figcaption></figure>

the server accepts the request without performing strict validation.

<figure><img src="../../.gitbook/assets/image (214).png" alt=""><figcaption></figcaption></figure>

**Result**

The product is added to the basket and the purchase can be validated, despite a handled price on the customer side. /
This demonstrates an excessive reliance on browser-side controls, allowing the expected business logic to be circumvented.

<figure><img src="../../.gitbook/assets/image (215).png" alt=""><figcaption></figcaption></figure>
