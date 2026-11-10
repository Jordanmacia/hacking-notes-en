---
title: "Insufficient Workflow Validation | PortSwigger"
description: >-
  Insufficient Workflow Validation notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Insufficient Workflow Validation

### Insufficient Workflow Validation

{% embed URL="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-insufficient-workflow-validation" %}

**Description of lab**

This lab is based on incorrect assumptions about the logical sequence of the stages of the purchasing process. The application does not properly verify that all the necessary conditions (including actual payment) have been met before validating an order.

** Target:**/
Use this flaw to buy the product **

**Credentials provided:**

* User: `wiener`
* Password: `peter`

**Analysis of application behaviour**

* When a user tries to pay an item without sufficient credit, the application returns the following error:

    ```bash
    ?err=INSUFFICIENT_FUNDS
    Not enough store credit for this purchase
    ```

<figure><img src="../../.gitbook/assets/{EDD9DFB2-C9C5-4749-BA7A-450153B99568}.png" alt=""><figcaption></figcaption></figure>

However, the order confirmation is based only on access to the following URL:

```bash
/cart/order-confirmation?order-confirmed=true
```

* This page does not check whether the payment was actually made or whether the balance was sufficient.

<figure><img src="../../.gitbook/assets/{79F90F1B-431F-46CF-9A26-1353CD8B498D}.png" alt=""><figcaption></figcaption></figure>

**Operation of the fault**

1. Add to cart an item with a price of **1337 €** (e.g. the targeted jacket).

<figure><img src="../../.gitbook/assets/{AF4B9004-5F2B-4C13-BBC9-86CC57C00665}.png" alt=""><figcaption></figcaption></figure>

Do not complete the payment normally (which fails due to lack of credit).

Access directly, via a **GET** request, to the following URL:

`/cart/order-confirmation?order-confirmed=true`

* The application then validates the command without performing additional control.

<figure><img src="../../.gitbook/assets/{E599D805-FED4-425A-8145-90899B7F8C79}.png" alt=""><figcaption></figcaption></figure>
