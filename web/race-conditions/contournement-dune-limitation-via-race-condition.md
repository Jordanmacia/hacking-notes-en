---
description: >-
  Circumvention of a Limitation via Race Condition notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: stopwatch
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
# Circumvention of a Limitation via Race Condition

### Multi-endpoint Race Conditions

{% embed url="https://portswigger.net/web-security/race-conditions/lab-race-conditions-multi-endpoint" %}

### **Contexte Du Lab**

The site purchase process includes a ** race condition between several endpoints**. By using the timing between queries, a purchase can be validated **at an unplanned price** (or with an inconsistent shopping cart status). \
Purpose: buy the **Lightweight L33t Leather Jacket** while normally the server blocks with:\
* Not enough store credit for this purchase**.

Identifiers: `wiener:peter`

<figure><img src="../../.gitbook/assets/{B47E8373-ECD4-494A-9AA6-A888E3EAE15C}.png" alt=""><figcaption></figcaption></figure>

### (1) Get Credit via a Gift Card

We have the possibility to buy a **gift card of $10**.

1. Buy the gift card.
2. Validating the map: the site provides a code, for example: `vataqFjyFB`

<figure><img src="../../.gitbook/assets/{DC3F7EEC-C060-4C59-B367-846FF624912C}.png" alt="" width="563"><figcaption></figcaption></figure>

Enter code in the expected field → the **store credit** increases.

<figure><img src="../../.gitbook/assets/{85D2CA60-EC8B-4680-A26A-18DA2DFD382E}.png" alt="" width="563"><figcaption></figcaption></figure>

### 2) Understanding Server-side Protection

When you try to buy the jacket without enough credit, the server returns:

`Not enough store credit for this purchase`

<figure><img src="../../.gitbook/assets/{536DBA98-EF59-40EB-8C88-08342EB010F1}.png" alt=""><figcaption></figcaption></figure>

So there is a server validation that checks if the credit is sufficient **at the time of checkout**.

### 3) Idea of the Attack: Race Between

<figure><img src="../../.gitbook/assets/{77810539-D005-46B4-ABA2-6A463283C64B}.png" alt=""><figcaption></figcaption></figure>

We're going to operate a **desynchronization**:

<figure><img src="../../.gitbook/assets/{C706307E-2C01-4C09-BE66-4FE23681F417}.png" alt=""><figcaption></figcaption></figure>

The **checkout** query is **faster** (ex: \~40 ms)

<figure><img src="../../.gitbook/assets/{DE68FA63-B5A9-4959-8773-F5CA3165D355}.png" alt=""><figcaption></figcaption></figure>

The **add-to-cart** request of the jacket is ** slower** (ex: \~342 ms)

<figure><img src="../../.gitbook/assets/{84074567-80C4-4163-B929-80C6A7EF0C27}.png" alt=""><figcaption></figcaption></figure>

If requests are sent in such a way that the checkout is processed before the actual update of the basket**, the server can:

* check a favourable condition, (basket, or price/total not yet recalculated),
* then finalise the purchase while the actual state of the basket changes immediately after.

### (4) Implementation in Burp (general Logic)

#### A. Preparing Requests

Create a group containing:

1. **Add to cart** (for jacket)
2. **Checkout** (validation/purchase)

The goal is to send them **in parallel** but **in the same TCP connection** (to maximize timing collision and session consistency).

#### B. Implementation

* Send **add-to-cart** and **checkout**
* Since  add-to-cart  is slower, the  checkout  can pass validation **before** that adding the jacket is fully taken into account on the server side.

<figure><img src="../../.gitbook/assets/{3090F464-6468-43BC-B33C-C1850727B4F4}.png" alt=""><figcaption></figcaption></figure>

### (5) Important Detail: Add a Request

In order for the exploit to function reliably, one additional request** must be added to the group:

* **GET /** (request to root)

<figure><img src="../../.gitbook/assets/{42A8C415-8358-4337-B8CB-07D1D059DA16}.png" alt=""><figcaption></figcaption></figure>
