---
title: "XSS Reflected in an Attribute with Encoded Angle Brackets | PortSwigger"
description: >-
  XSS Reflected in an Attribute with Encoded Angle Brackets notes for
  PortSwigger Web Security Academy labs, including exploitation workflow,
  payload testing, Burp Suite validation, and remediation cont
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

# XSS Reflected in an Attribute with Encoded Angle Brackets

### Reflected XSS Into Attribute with Angle Brackets HTML-encoded

This lab contains a XSS vulnerability reflected in the blog's search feature: the content provided by the user is injected into the value of a `value` attribute of a `<input>`, and the `<` and `>` angle brackets are encoded in HTML (`&lt;`, `&gt;`). The goal is to inject a new attribute that triggers `alert()`.

<figure><img src="../../.gitbook/assets/{71527070-CD57-4432-8AD8-7E00987CB4F4}.png" alt=""><figcaption></figcaption></figure>

#### Observations

* The text entered appears in the `value` attribute of the input.
* Trying to insert `">test` is neutralized by encoding the angle brackets, so you cannot open a new tag this way.

```
">test
```

<figure><img src="../../.gitbook/assets/{82974CE5-7E55-4164-8A8F-751731A6044B}.png" alt=""><figcaption></figcaption></figure>

However, since the value is surrounded by quotes, it is possible to close the `value` value and add a new attribute to the same `<input>` element by injecting a sequence containing a closing quote.

```javascript
hola" test="hello
```

<figure><img src="../../.gitbook/assets/{850D47D6-C680-4C82-BD99-5AD8970B57D3}.png" alt=""><figcaption></figcaption></figure>

1. Close the `value` value with an injected double quota.
2. Add a new event attribute (e.g. `onmouseover`) containing the call to `alert()`.

```javascript
test" onmouseover="alert(0)
```

<figure><img src="../../.gitbook/assets/{0E533FFC-4354-4775-8107-4E803A6783B4}.png" alt=""><figcaption></figcaption></figure>

* Payload closes the `value` attribute and adds `onmouseover="alert(0)"` to the `<input>` element.

<figure><img src="../../.gitbook/assets/{192F39F4-2CA5-4E94-A757-93B77022B775}.png" alt=""><figcaption></figcaption></figure>
