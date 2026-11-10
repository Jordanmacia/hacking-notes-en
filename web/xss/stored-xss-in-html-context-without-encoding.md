---
title: "Stored XSS in HTML Context without Encoding | PortSwigger"
description: >-
  Stored XSS in HTML Context without Encoding notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: code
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
# Stored XSS in HTML Context without Encoding

### Stored XSS Into HTML Context with Nothing Encoded

{% embed URL="https://portswigger.net/web-security/cross-site-scripting/stored/lab-HTML-context-nothing-encoded" %}

This is a cross-site scripting vulnerability stored in a blog comment feature. The data entered in the comment form is inserted into the HTML without being encoded.

#### Lab Objective

Submit a comment that executes `alert()` when the post page is displayed (resolve the lab by causing the visitor alert).

```javascript
<script>alert("comments")</script>
<script>alert("name")</script>
<script>alert("email")</script>
<script>alert("website")</script>
```

<figure><img src="../../.gitbook/assets/{245558FD-619C-425F-B299-038D4AEB2783}.png" alt=""><figcaption></figcaption></figure>

The comment form is vulnerable (the fields sent are inserted into the HTML without encoding).

<figure><img src="../../.gitbook/assets/{2F6F01C9-E40E-4B47-890B-C873C563CA47}.png" alt=""><figcaption></figcaption></figure>
