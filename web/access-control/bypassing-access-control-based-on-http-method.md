---
title: "Bypassing Access Control Based on HTTP Method | PortSwigger"
description: >-
  Bypassing Access Control Based on HTTP Method notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: user-lock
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
# Bypassing Access Control Based on HTTP Method

### Method-based Access Control Can Be Circumvented

{% embed URL="https://portswigger.net/web-security/access-control/lab-method-based-access-control-can-be-circumvented" %}

In this lab, access controls are partly based on the HTTP method used. After connecting with _administrator:admin_ credentials, the administration panel can be freely observed.

The goal is to connect with _wiener:peter_ credentials and exploit the wrong implementation of the control to assign the role of administrator.

<figure><img src="../../.gitbook/assets/{8AB498A1-1904-4707-905C-D860EE732248}.png" alt=""><figcaption></figcaption></figure>

After connecting as an administrator, we discover the interface to increase or decrease the privileges of a user. /
By intercepting the request sent during a modification:

```http
POST /admin-roles
username=carlos&action=upgrade
```

This action requires administrative fees when sent in **POST**.

However, when attempting to reproduce this request with the  wiener  session, the application returns a refused access message.

<figure><img src="../../.gitbook/assets/{95C407C9-E23B-4E6C-932B-7CC6C121A993}.png" alt=""><figcaption></figcaption></figure>

However, if the POST method is replaced by **GET**, the control fails:

```http
GET /admin-roles?username=wiener&action=upgrade
```

This request passes and returns a **200 OK**, which allows to raise the privileges of  wiener  to the rank of administrator.

<figure><img src="../../.gitbook/assets/{3FA4D10C-6735-4843-B5E8-83635038B93A}.png" alt=""><figcaption></figcaption></figure>
