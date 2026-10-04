---
title: Business Logic
description: >-
  Workflow and state checks for pricing, quantity bounds, discounts, ownership, and repeated operations.
icon: scale-balanced
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Business Logic

## Business Logic — Cheat Sheet

{% hint style="info" %}
**What is Business Logic?**

Business logic vulnerabilities break application rules while using otherwise valid requests. Tests focus on the intended invariant, such as who can perform an action, which workflow steps are required, or how totals and limits should be calculated.
{% endhint %}

<details open>

<summary>Value and Boundary Controls</summary>

{% code title="Probe client-supplied totals" overflow="wrap" %}
```json
{"item_id":"TEST_ITEM","quantity":1,"unit_price":1,"total":1}
```
{% endcode %}

The backend should derive authoritative prices rather than trust supplied totals.

{% code title="Compare quantity boundaries" overflow="wrap" %}
```json
{"item_id":"TEST_ITEM","quantity":0}
```
{% endcode %}

Repeat with -1 and documented maximum boundaries; inspect persisted quantities and calculations.

{% code title="Compare duplicate cart items" overflow="wrap" %}
```json
{"items":[{"id":"TEST_ITEM","quantity":1},{"id":"TEST_ITEM","quantity":1}]}
```
{% endcode %}

Check aggregation, stock limits, and per-item restrictions.

{% code title="Probe discount stacking" overflow="wrap" %}
```json
{"cart_id":"TEST_CART","discounts":["TEST_CODE_A","TEST_CODE_B"]}
```
{% endcode %}

Determine whether the rules permit combining these codes; a discount is not a flaw when stacking is intended.

</details>

<details open>

<summary>Workflow Enforcement</summary>

{% code title="Skip a prerequisite step" overflow="wrap" %}
```text
Create test order -> omit payment confirmation -> request fulfillment
```
{% endcode %}

Check state transitions through the API, using a sandbox order.

{% code title="Replay a completed action" overflow="wrap" %}
```bash
curl -i -X POST 'https://app.example/api/test-orders/ORDER_A/confirm' -b session.txt
```
{% endcode %}

Repeated confirmation should follow documented idempotency rules and not duplicate effects.

{% code title="Swap a workflow ownership reference" overflow="wrap" %}
```json
{"order_id":"ORDER_B","address_id":"ADDRESS_A"}
```
{% endcode %}

Both references need authorization and a valid relationship.

{% code title="Compare channel-specific rules" overflow="wrap" %}
```text
Web checkout, mobile API, legacy endpoint, bulk endpoint
```
{% endcode %}

The same business invariant should hold across interfaces, even when request formats differ.

</details>
