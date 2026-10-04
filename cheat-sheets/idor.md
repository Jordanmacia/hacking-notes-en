---
title: IDOR
description: >-
  Object-authorization checks for paths, query fields, nested resources, downloads, and bulk endpoints.
icon: user-lock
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

# IDOR

## IDOR — Cheat Sheet

{% hint style="info" %}
**What is IDOR?**

Insecure Direct Object Reference occurs when an application accepts an object identifier without enforcing access to that object. Predictable identifiers are not required: UUIDs, filenames, and opaque references still need server-side authorization.
{% endhint %}

<details open>

<summary>Read Authorization</summary>

{% code title="Compare two test-account objects" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/orders/ORDER_A' -b account-a.txt
curl -i 'https://app.example/api/orders/ORDER_B' -b account-a.txt
```
{% endcode %}

ORDER_A belongs to account A; ORDER_B belongs to account B. Compare the returned object, not status alone.

{% code title="Change a query-based reference" overflow="wrap" %}
```bash
curl -i --get 'https://app.example/api/invoice' -b account-a.txt --data-urlencode 'invoice_id=INVOICE_B'
```
{% endcode %}

Check whether the endpoint loads another account's invoice.

{% code title="Check a download reference" overflow="wrap" %}
```bash
curl -i 'https://app.example/files/FILE_B/download' -b account-a.txt
```
{% endcode %}

Repeat with direct storage URLs where available; application authorization and storage access can differ.

{% code title="Check unauthenticated access" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/orders/ORDER_A'
```
{% endcode %}

An object accessible without a session may be intentionally public; examine its sensitivity and documented visibility.

</details>

<details open>

<summary>Write and Parent-Child Checks</summary>

{% code title="Change an object-owned note" overflow="wrap" %}
```bash
curl -i -X PATCH 'https://app.example/api/orders/ORDER_B' -b account-a.txt -H 'Content-Type: application/json' --data '{"note":"idor-marker"}'
```
{% endcode %}

Read back with account B to verify the change. A successful status may hide rejection.

{% code title="Swap a nested child object" overflow="wrap" %}
```text
GET /api/projects/PROJECT_A/documents/DOCUMENT_B HTTP/1.1
Host: app.example
Cookie: session=SESSION_A
```
{% endcode %}

The child must be authorized independently and belong to the selected parent.

{% code title="Change an ownership field" overflow="wrap" %}
```json
{"document_id":"DOCUMENT_A","owner_id":"ACCOUNT_B","title":"ownership-marker"}
```
{% endcode %}

Check whether supplied ownership fields override the authenticated account.

{% code title="Compare tenant context and resource ID" overflow="wrap" %}
```http
GET /api/tenants/TENANT_A/reports/REPORT_B HTTP/1.1
Host: app.example
Cookie: session=SESSION_A
```
{% endcode %}

A tenant identifier is not proof that a resource belongs to that tenant.

</details>

<details open>

<summary>Bulk and Alternate Interfaces</summary>

{% code title="Request mixed-ownership objects" overflow="wrap" %}
```json
{"ids":["ORDER_A","ORDER_B"]}
```
{% endcode %}

Bulk endpoints should filter or reject unauthorized objects individually.

{% code title="Check GraphQL object resolution" overflow="wrap" %}
```graphql
query { order(id: "ORDER_B") { id note } }
```
{% endcode %}

Authorization must apply in resolvers as well as REST routes.

{% code title="Compare authorization by method" overflow="wrap" %}
```text
GET /api/orders/ORDER_B
PATCH /api/orders/ORDER_B
HEAD /api/orders/ORDER_B
```
{% endcode %}

Use meaningful operations and inspect effects. Different handlers sometimes apply inconsistent checks.

</details>

