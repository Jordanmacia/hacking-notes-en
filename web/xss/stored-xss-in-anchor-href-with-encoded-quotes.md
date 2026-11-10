---
title: "Stored XSS in an Anchor href with Encoded Quotes | PortSwigger"
description: >-
  Stored XSS in an Anchor href with Encoded Quotes notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Stored XSS in an Anchor href with Encoded Quotes

### Stored XSS Into Anchor href Attribute with Double Quotes HTML-encoded

{% embed URL="https://portswigger.net/web-security/cross-site-scripting/contexts/lab-href-attribute-double-quotes-HTML-encoded" %}

This lab contains an XSS vulnerability stored in the comment feature. Double quotes in the `href` attribute are HTML-encoded ("), which affects how to inject payload.

A saved comment can control the `href` attribute of the author's name in the comments section; the attribute is returned as an anchor such as `&lt;a href="..."&gt;`, and the double quotes are encoded, but the anchor URI remains usable.

<figure><img src="../../.gitbook/assets/{A69FED61-6A73-40EA-9542-A5251320CB15}.png" alt=""><figcaption></figcaption></figure>

Submit a comment so that when the author's name is clicked, a `alert()` will run in the visitor's browser.

Use a JavaScript URI in the comment `href`, for example

```javascript
javascript:alert(document.cookie)
```

<figure><img src="../../.gitbook/assets/{AA7246A7-E75D-4FAF-B5C5-066833D26D20}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{534A1E11-FCCD-4E87-9691-C965D601782F}.png" alt=""><figcaption></figcaption></figure>
