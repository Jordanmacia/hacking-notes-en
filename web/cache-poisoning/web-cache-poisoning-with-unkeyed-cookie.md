---
title: "Cache Poisoning with an Unkeyed Cookie | PortSwigger"
description: >-
  Cache Poisoning with an Unkeyed Cookie notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Cache Poisoning with an Unkeyed Cookie

### Web Cache Poisoning with an Unkeyed Cookie

{% embed URL="https://portswigger.net/web-security/web-cache-poisoning/exploiting-design-flaws/lab-web-cache-poisoning-with-an-unkeyed-cookie" %}

This lab is vulnerable to  web cache poisoning  as cookies are not included in the cache key. A legitimate user regularly visits the home page. /
The goal is to poison the cache with a response that executes `alert(1)` in the victim's browser.

#### Analysis of the Response

* The request is intercepted to the root (`/`).
* In the HTML response, we observe a JavaScript script containing dynamic data:

```javascript
<script>
  data = {
    "host":"0ab5006d03269ea785b94a9e000100c5.web-security-academy.net",
    "path":"/",
    "frontend":"prod-cache-01"
  }
</script>
```

* The `frontend` field is the value of a cookie sent by the browser

#### Cookie Observation

* In the query, a cookie named `fehost` is present:

```bash
fehost=prod-cache-01
```

* This value is reused directly in the response without being integrated into the cache key.

<figure><img src="../../.gitbook/assets/{07D90C20-F8F7-4821-95C8-7142DBB12738}.png" alt=""><figcaption></figcaption></figure>

#### Cookie Manipulation

* By changing the value of the `fehost` cookie, the answer immediately reflects the new value:

```bash
fehost=test
```

* This confirms that the cookie is **not indexed in the cache** and that it influences the cached content.

<figure><img src="../../.gitbook/assets/{BEF704EB-BEDE-42C4-8612-2C71E2DE82A2}.png" alt=""><figcaption></figcaption></figure>

#### Payload Injection

* A malicious value is then injected into the cookie to break the JavaScript context and execute arbitrary code:

```javascript
test"-alert(1)-"efffe
```

<figure><img src="../../.gitbook/assets/{27D4A359-AE55-4B4A-A5F7-7DF4E04072BA}.png" alt=""><figcaption></figcaption></figure>

* Payload escapes from the JavaScript string and injects a call to `alert(1)`.

<figure><img src="../../.gitbook/assets/{FC59DDFE-FF56-4E6A-AD69-C21EFF02B573}.png" alt=""><figcaption></figcaption></figure>
