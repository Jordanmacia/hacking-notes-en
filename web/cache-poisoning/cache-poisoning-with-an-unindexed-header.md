---
title: "Cache Poisoning with an Unindexed Header | PortSwigger"
description: >-
  Cache Poisoning with an Unindexed Header notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Cache Poisoning with an Unindexed Header

### Web Cache Poisoning with an Unkeyed Header

{% embed URL="https://portswigger.net/web-security/web-cache-poisoning/exploiting-design-flaws/lab-web-cache-poisoning-with-an-unkeyed-header" %}

This application is vulnerable to a **web cache poisoning** because it deals dangerously with an entry from a **unkeyed header**. /
A legitimate user regularly visits the home page of the site.

** Target:**/
Poison the cache so that the home page serves a response that executes `alert(document.cookie)` in the victim's browser.

<figure><img src="../../.gitbook/assets/{179229EB-5D9E-4D9E-9E35-A159EA43085D}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{94CD8715-1AD2-4EB7-AE7E-E0C9197F1B02}.png" alt=""><figcaption></figcaption></figure>

**Analysis of cache behavior**

* When intercepting the query to the main page, a **`Age`** parameter is observed in the response, indicating that the resource is cached for **30 seconds**.

<figure><img src="../../.gitbook/assets/{5DAC2C14-2A32-4CFE-8F47-6E17F6E5FECD}.png" alt="" width="481"><figcaption></figcaption></figure>

* Adding an arbitrary parameter to the URL, for example `?test=1`, shows that:
* The cache key is regenerated.
* The cached content can be modified and served to other users during the cache.

<figure><img src="../../.gitbook/assets/{DBC5E9F6-DCA1-4066-8943-C3B3ACBD6D6B}.png" alt=""><figcaption></figcaption></figure>

If one manages to poison the root response (`/`), any visitor will see this malicious content during these 30 seconds

**Search for exploitable headers**

* Using **Param Miner** in Burp Suite:

<figure><img src="../../.gitbook/assets/{C15DCB8F-20F5-4081-B4B2-2C2F88B30A2D}.png" alt=""><figcaption></figcaption></figure>

* Since the **Repeater**, the function **Guess headers** is used.

<figure><img src="../../.gitbook/assets/{B56C9431-84E0-4335-978B-95908B200558}.png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{84E094DC-FDF5-4026-A9C8-1FB27790F06D}.png" alt="" width="563"><figcaption></figcaption></figure>

The extension detects a poisoning behavior of the header-bound cache **`X-Forwarded-Host`**.

<figure><img src="../../.gitbook/assets/image (245).png" alt=""><figcaption></figcaption></figure>

**Unindexed header operation**

* The following heading is added to the request:

```http
X-Forwarded-Host: test.com
```

* The answer then includes a loading of JavaScript resource from this domain.

<figure><img src="../../.gitbook/assets/{25847D5E-3B24-4BEF-8549-7390163BBDD4}.png" alt=""><figcaption></figcaption></figure>

* When reloading, the application always tries to retrieve this script, which confirms that the answer is cached.

<figure><img src="../../.gitbook/assets/image (246).png" alt=""><figcaption></figcaption></figure>

**Redirect to the operating server**

* The header value is replaced by the operating **server domain**:

```http
X-Forwarded-Host: exploit-0a1c0025035a473c807ce8e901e3001a.exploit-server.net
```

The application then seeks to load the following resource:

**Malicious Payload Injection**

* On the operating server, you create the file:

```javascript
/resources/js/tracking.js
```

<figure><img src="../../.gitbook/assets/{34CE6099-2EAE-4767-A58C-6CAE0DCC8D77}.png" alt=""><figcaption></figcaption></figure>

File Content:

```javascript
alert(document.cookie)
```

* This script is now included in the cached answer.

<figure><img src="../../.gitbook/assets/{679B2E9B-86AD-486E-9DFD-E24382708011}.png" alt=""><figcaption></figcaption></figure>

**Result**

* When a user visits the home page during the cache validity period:
* The browser loads the poison script.
* A dialog box appears with `document.cookie`.

<figure><img src="../../.gitbook/assets/{6D7693AA-3695-46B7-B5D2-5FDD2B4B5DE7}.png" alt=""><figcaption></figcaption></figure>
