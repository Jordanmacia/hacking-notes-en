---
title: "Logical Flaw Allowing You to Generate Infinite Money | PortSwigger"
description: >-
  Logical Flaw Allowing You to Generate Infinite Money notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Logical Flaw Allowing You to Generate Infinite Money

### Infinite Money Logic Flaw

{% embed URL="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-infinite-money" %}

**Description of lab**

This lab contains a logical flaw in the purchasing process. By using a bad interaction between ** gift cards**, ** promotional coupons** and **order confirmation**, it is possible to generate credit unlimitedly, then buy the  Lightweight l33t leather jacket.

Identifier provided:

* **User**: wiener
* **Password**: peter

<figure><img src="../../.gitbook/assets/{B513ED00-D597-4B79-A334-DA892468C359}.png" alt=""><figcaption></figcaption></figure>

### Fault Principle

After registration for the newsletter, a promotional coupon is awarded:

* **Coupon** : `SIGNUP30`

<figure><img src="../../.gitbook/assets/{D56D3280-BB4D-43F8-8847-6272878AAA4B}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{AD53D7B2-725A-4FFC-95FD-DFA14AF52FE4}.png" alt=""><figcaption></figcaption></figure>

In the shop it is possible to buy ** gift cards**.

The problem is that the coupon can be applied when purchasing these cards.

<figure><img src="../../.gitbook/assets/{A5CC399E-BDD2-43A3-AC1A-7FF29C413D6D}.png" alt=""><figcaption></figcaption></figure>

#### Initial Exploitation Example

* Purchase of a gift card of **$10**
* Coupon application `SIGNUP30`
* Final price paid: **$7**

<figure><img src="../../.gitbook/assets/{218DFB98-4FA8-49E4-870E-3E1BD7F2B23A}.png" alt=""><figcaption></figcaption></figure>

* Receipt of a **gift card code** (example: `DbWseYFi2v`)

<figure><img src="../../.gitbook/assets/{05028327-3014-4261-AC5C-87AE4946C996}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{2922EBC9-E4DA-4AFA-BF5C-77AFE41E241B}.png" alt="" width="563"><figcaption></figcaption></figure>

When this code is used in the  Gift Cards  section, the account balance increases by **10$** while only **7$** was spent.

The net gain is therefore **$3**, increasing the total credit to **$103**.

<figure><img src="../../.gitbook/assets/{5F7BEF80-054D-4C94-8965-2D2DDB5EB7D4}.png" alt=""><figcaption></figcaption></figure>

### Logic Issues Identified

1. The coupon can be used **several times** to buy gift cards.
2. Credit for gift cards is **still applied at full value**, regardless of the price actually paid.
3. Order confirmation via the endpoint:

    ```bash
    /cart/order-confirmation?order-confirmed=true
    ```

allows dynamic recovery of the gift card code.

No limitation prevents automation of this process.

<figure><img src="../../.gitbook/assets/{9C7CB844-596C-4813-8814-5CD251A30BE7}.png" alt=""><figcaption></figcaption></figure>

### Attack Automation (macro)

To exploit the large-scale fault, a **macro Burp Suite** is implemented.

<figure><img src="../../.gitbook/assets/{C0FB1618-3BD6-4892-8DD0-09C160A6911E}.png" alt=""><figcaption></figcaption></figure>

#### Requests Intercepted in the Macro

1. Add a product **Gift card** to the basket
2. Application of the newsletter coupon (`SIGNUP30`)
3. Order validation (`place order`)
4. Recovery of order confirmation response
5. Registration of gift card on user account

<figure><img src="../../.gitbook/assets/{A0690E08-23D1-409E-85CF-82E673868463}.png" alt=""><figcaption></figcaption></figure>

#### Key Macro Points

* The **gift card code** is extracted dynamically from the `cart/order-confirmation` response.

<figure><img src="../../.gitbook/assets/{509B7CC2-BE19-44A3-9990-84933C1553E9}.png" alt=""><figcaption></figcaption></figure>

* This code is then reinjected by POST request to the Gift Card Management Endpoint.
* A custom **parameter** is set in the GET query to store the code value.

<figure><img src="../../.gitbook/assets/{147C5FCB-AA53-4DDF-8B09-ADE105FABEF6}.png" alt=""><figcaption></figcaption></figure>

The applied coupon recovers its value from a previous query, allowing for automatic re-use.

<figure><img src="../../.gitbook/assets/{0B3C9369-8100-4A35-AF59-3DB19D928851}.png" alt=""><figcaption></figcaption></figure>

### Mass Execution

Once the macro is configured:

All requests for the **URL scope** automatically trigger the macro.

* A **Intruder** query is sent to the site root.
* Configuration:
* **500 requests**
* **Payload null**

<figure><img src="../../.gitbook/assets/{FB2280E9-9ABE-4875-93B2-CBD08DCB4B7B}.png" alt=""><figcaption></figcaption></figure>

**Resource pool** limited to **1 concurrent request**

<figure><img src="../../.gitbook/assets/{7B673C75-A05B-4061-8C29-80E55C2DBF87}.png" alt="" width="364"><figcaption></figcaption></figure>

This approach makes it possible to chain purchases, confirmations and credits of gift cards without interruption.

#### Result

The account balance increases indefinitely. /
Once sufficient credit is accumulated, the purchase of the **Lightweight l33t leather jacket** becomes possible without financial constraint.

<figure><img src="../../.gitbook/assets/{9EBF5FDD-31DC-41F4-9B62-DC0272D14FDD}.png" alt="" width="375"><figcaption></figcaption></figure>
