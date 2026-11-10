---
title: "Poorly Applied Business Rules | PortSwigger"
description: >-
  Poorly Applied Business Rules notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Poorly Applied Business Rules

### Flawed Enforcement of Business Rules

{% embed URL="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-flawed-enforcement-of-business-rules" %}

This lab contains a logical flaw in the purchasing process. /
The objective is to exploit this weakness in order to buy a **

Identifier provided:

* **User**: `wiener`
* **Password**: `peters`

**Coupon system analysis**

After login, the site automatically provides a welcome coupon:

<figure><img src="../../.gitbook/assets/image (230).png" alt=""><figcaption></figcaption></figure>

**NEWCUST5** → reduction of 5 €

<figure><img src="../../.gitbook/assets/image (231).png" alt=""><figcaption></figcaption></figure>

Then, by subscribing to the newsletter, a second coupon is given:

<figure><img src="../../.gitbook/assets/image (232).png" alt=""><figcaption></figcaption></figure>

* **SIGNUP30** → reduction of 30 €

<figure><img src="../../.gitbook/assets/image (233).png" alt=""><figcaption></figcaption></figure>

Each coupon is valid individually and works correctly when used alone.

<figure><img src="../../.gitbook/assets/image (234).png" alt="" width="563"><figcaption></figcaption></figure>

**Problem of business logic**

The system applies insufficient verification on the use of coupons:

* Validation controls only ** the last coupon applied**
* There is no overall verification** that prevents re-use or chaining of the same coupons

**Operation of the fault**

By alternating the two coupons, it is possible to bypass the expected logic:

```bash
NEWCUST5
SIGNUP30
NEWCUST5
SIGNUP30
NEWCUST5
SIGNUP30
```

Each new coupon is accepted because the audit compares only the previous coupon.

**Result**

By repeating this sequence, the total price of the jacket is gradually reduced to:

* **Total : 0 €**

<figure><img src="../../.gitbook/assets/image (236).png" alt="" width="563"><figcaption></figcaption></figure>
