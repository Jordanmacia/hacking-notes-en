---
title: "User Role Controlled by a Parameter | PortSwigger"
description: >-
  User Role Controlled by a Parameter notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# User Role Controlled by a Parameter

### User Role Controlled by Request Parameter

{% embed URL="https://portswigger.net/web-security/access-control/lab-user-role-controlled-by-request-parameter" %}

This lab has an administration panel accessible via **/admin**, which determines whether a user is an administrator based on a cookie **easily falsifiable**. /
The goal is to access the administration panel and then delete the user **carlos**. /
You can connect with the following credentials: **wiener:peter**.

<figure><img src="../../.gitbook/assets/image (262).png" alt=""><figcaption></figcaption></figure>

After changing the email address, we notice that a cookie simply indicates **true** or **false** for the admin role.

<figure><img src="../../.gitbook/assets/image (263).png" alt="" width="563"><figcaption></figcaption></figure>

By changing its value to **true**, the administration panel becomes accessible.

<figure><img src="../../.gitbook/assets/image (264).png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (265).png" alt="" width="537"><figcaption></figcaption></figure>
