---
title: "URL Normalization | PortSwigger"
description: >-
  URL Normalization notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: face-woozy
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
# URL Normalization

### URL Normalization

{% embed URL="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-normalization" %}

This lab contains a **XSS** vulnerability that is not directly exploitable, as the browser applies an automatic **dURL** encoding. /
Therefore, the **Cache URL normalization process** must be used to exploit this flaw.

The goal is to inject a payload that runs `alert(1)` into the victim's browser and then provide it with the malicious URL.

<figure><img src="../../.gitbook/assets/{52591DD1-9E12-45A2-812C-3E47D549F1AB}.png" alt=""><figcaption></figcaption></figure>

#### 1) Injection Point Identification

When you access a non-existent page (e.g. `/test`), the site returns a **error page** that re-uses the requested path in the HTML response.

If an HTML tag is closed and a script is injected, it is interpreted as:

```javascript
/test</p><script>alert(1)</script>
```

<figure><img src="../../.gitbook/assets/{ACB59D9B-3776-4314-A88D-599A8DC970A4}.png" alt=""><figcaption></figcaption></figure>

#### 2) Problem Encountered

If this URL is entered directly in the browser, the payload **n is not executed**. /
The reason is that the browser **encodes automatically** special characters (`<`, `>`, `/`, etc.), which prevents script execution.

<figure><img src="../../.gitbook/assets/{3A9DB60A-3A74-4826-80B7-FB0F49F6D1A2}.png" alt=""><figcaption></figcaption></figure>

#### 3) Operation via Cache Standardization

To circumvent this protection, the **cache** is used:

* The malicious request is sent via **Burp Suite**, without going through the browser address bar.
* The cache **normalizes** URL and stores the associated response.
* The cached answer then contains the payload **unencoded**.

#### (4) Triggering the XSS

Once the answer is poisoned in the cache:

* The URL is provided to the victim.
* The cache returns the standard version of the page.
* The script is interpreted and `alert(1)` runs in the victim's browser.

<figure><img src="../../.gitbook/assets/{2A6C09FF-C1B0-4EAB-A5E8-A248B6FB611F}.png" alt="" width="507"><figcaption></figcaption></figure>
