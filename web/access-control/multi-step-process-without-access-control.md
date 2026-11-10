---
title: "Multi Step Process without Access Control | PortSwigger"
description: >-
  Multi Step Process without Access Control notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Multi Step Process without Access Control

### Multi-step Process with No Access Control on One Step

{% embed URL="https://portswigger.net/web-security/access-control/lab-multi-step-process-with-no-access-control-on-one-step" %}

The lab offers an administration panel with a multi-step process to change the role of a user. This stream contains a flaw: one of the steps n-aplica no access control. /
To train, it is possible to first examine the admin panel with the **administrator:admin** credentials. /
To solve the lab, you need to connect with **wiener:peter** and use the vulnerable step to raise your own role to the admin level.

<figure><img src="../../.gitbook/assets/{C5BCF681-95C5-4A42-AD53-8EF6B1BD8161}.png" alt=""><figcaption></figcaption></figure>

### Process Analysis

The role change occurs in two separate requests:

<figure><img src="../../.gitbook/assets/{3A702DFF-D0F5-4E3A-AC2C-EBC746E050D8}.png" alt=""><figcaption></figcaption></figure>

#### **First Step: Request for Upgrade**

```bash
username=carlos&action=upgrade
```

With the  wiener  session, this request is refused: /
The server indicates that the user is not allowed.

<figure><img src="../../.gitbook/assets/{879095E1-6421-4D1C-AC1B-B11AA9766E79}.png" alt=""><figcaption></figcaption></figure>

#### **Step 2: Confirmation of Action**

```bash
action=upgrade&confirmed=true&username=carlos
```

This second stage does not include **no access control**. /
By sending this request with  wiener's session cookie:

<figure><img src="../../.gitbook/assets/{E6D8E9B1-FB0B-423E-98FB-8DBC382865A2}.png" alt=""><figcaption></figcaption></figure>

The server responds **OK**, although  wiener  should not have the necessary rights
