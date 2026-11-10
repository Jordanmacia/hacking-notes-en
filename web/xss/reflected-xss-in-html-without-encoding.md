---
title: "XSS Reflected in HTML without Encoding | PortSwigger"
description: >-
  XSS Reflected in HTML without Encoding notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# XSS Reflected in HTML without Encoding

### Reflected XSS Into HTML Context with Nothing Encoded

{% embed URL="https://portswigger.net/web-security/cross-site-scripting/reflected/lab-HTML-context-nothing-encoded" %}

The lab has a basic XSS reflected vulnerability in the search function. The string returned by the application inserts into the HTML context without any transformation.

<figure><img src="../../.gitbook/assets/{8806A36C-D64A-499F-BA3D-B13ADA10D4EA}.png" alt=""><figcaption></figcaption></figure>

#### Payload Example

Exploit vulnerability by a reflected XSS attack that executes the `alert` function.

```javascript
<script>alert("xss")</script>
```

<figure><img src="../../.gitbook/assets/{1AE0AB9D-873F-4724-895A-EF8F10A8CC78}.png" alt=""><figcaption></figcaption></figure>
