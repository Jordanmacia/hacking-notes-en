---
title: "DOM-Based Cookie Manipulation | PortSwigger"
description: >-
  DOM-Based Cookie Manipulation notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: code-branch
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
# DOM-Based Cookie Manipulation

### DOM-based Cookie Manipulation

{% embed URL="https://portswigger.net/web-security/dom-based/cookie-manipulation/lab-dom-cookie-manipulation" %}

This lab shows a client-side manipulation (DOM) of cookies allowing to inject a value into the `lastViewedProduct` cookie. Changing this value can cause a content execution (XSS) on another page and call the `print()` function. Exploitation is done by directing the victim via the exploit server to the necessary pages.

* There is a session cookie named `lastViewedProduct` which contains the link of the last product viewed.

<figure><img src="../../.gitbook/assets/{472575CE-A517-4CD9-8FBF-39B54F2C26C8}.png" alt=""><figcaption></figcaption></figure>

* On the page there is a "Last viewed product" section with an anchor such as `&lt;a href=".../product?productId=1"&gt;Last viewed product&lt;/a&gt;`.

<figure><img src="../../.gitbook/assets/{AB74DE1F-9DE5-4422-8703-CF2DE098F4C0}.png" alt=""><figcaption></figcaption></figure>

* By altering the value stored as "last page view", the displayed link can be interpreted as HTML/JS.
* By replacing the cookie value with an external URL (`https://jord4n.pro`) the link redirects to this site.

<figure><img src="../../.gitbook/assets/{4B4BBFEA-AF87-4629-B241-2623CF31F710}.png" alt=""><figcaption></figcaption></figure>

The insertion of `JavaScript:print()` in the value is interpreted by the browser in this context.

<figure><img src="../../.gitbook/assets/{BEE27B3D-6CE4-443D-A42D-9C8045F1087B}.png" alt=""><figcaption></figcaption></figure>

* By injecting a payload containing HTML, for example `productId=1&'><h1>TEST</h1>`, the content is rendered.

{% code overflow="wrap" %}
```html
<a href="https://0a73004204b35bb980b9218200c90043.web-security-academy.net/product?productId=1">Last viewed product</a>
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{300C232B-B69B-413A-9A59-184840499D71}.png" alt=""><figcaption></figcaption></figure>

A scripting payload like `productId=1&'><script>print()</script>` is also interpreted and triggered `print()`.

```
productId=1&'><script>print()</script>
```

<figure><img src="../../.gitbook/assets/{9AFEBFB1-F361-4A70-80D1-1A4716ABB890}.png" alt=""><figcaption></figcaption></figure>

1. Store the victim in its `lastViewedProduct` cookie a value containing the injection (the product page is used to save this value).
2. Then direct the victim to the home page (or the page that displays "Last viewed product") so that the poorly formed value is returned and executes the script (`print()`).
3. Use the exploit server to orchestrate redirection to the product page (which writes the cookie) and then to the page where the cookie is displayed.

{% code overflow="wrap" %}
```javascript
<iframe src="https://0a73004204b35bb980b9218200c90043.web-security-academy.net/product?productId=1&'><script>print()</script>" onload="if(!window.x){this.src='https://0a73004204b35bb980b9218200c90043.web-security-academy.net/'; window.x=1;}"></iframe>
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{9257C3B5-3544-4697-9B4B-C2DBA4B0441E}.png" alt=""><figcaption></figcaption></figure>
