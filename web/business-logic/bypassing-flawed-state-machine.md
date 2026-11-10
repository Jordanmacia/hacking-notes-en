---
title: "Bypass via Flawed State Machine | PortSwigger"
description: >-
  Bypass via Flawed State Machine notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Bypass via Flawed State Machine

### Authentication Bypass via Flawed State Machine

{% embed URL="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-authentication-bypass-via-flawed-state-machine" %}

This lab is based on incorrect assumptions about the sequence of steps in the authentication process. By using this poorly designed state machine it is possible to bypass authentication, access the administration interface and delete the user **carlos**.

Identifier provided:

* **User:** wiener
* **Password:** peter

**Observation principale**

The connection flow is cut into several successive steps, including an intermediate role selection step.

The application assumes that all steps are executed in the order and that each request has been properly validated before proceeding to the next one.

**Operation stages**

1. Connection with valid `wiener:peter` credentials.
2. After login, the application proposes a step of **role selection**.

<figure><img src="../../.gitbook/assets/{63EBA66C-DEAF-415F-9D3E-EC96C18DCCD6}.png" alt=""><figcaption></figcaption></figure>

* Click  forward  to move forward.
* At the time of GET request to the **role selector**, intercept the request.

<figure><img src="../../.gitbook/assets/{62FB8FD5-0978-4914-9A9F-C3F596FC720E}.png" alt=""><figcaption></figcaption></figure>

**Do not let the request go**: block or delete it ( drop ).

* It is at this stage that validation of the role is carried out.

<figure><img src="../../.gitbook/assets/{8DC352D5-6BD1-4A86-921D-ABCC671D43AE}.png" alt=""><figcaption></figcaption></figure>

Continue the flow without this validation.

**Result**

The application wrongly considers that all steps have been properly validated. /
The user accesses the ** admin panel** directly, without having selected or validated a legitimate role.

From there it is possible to remove the user **carlos** and validate the lab.

<figure><img src="../../.gitbook/assets/{4348027A-A520-4C3D-BBC6-0F1FA5ECC8F1}.png" alt=""><figcaption></figcaption></figure>
