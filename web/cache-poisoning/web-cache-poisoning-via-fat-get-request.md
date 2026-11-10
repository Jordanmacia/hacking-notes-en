---
title: "Web Cache Poisoning via a Fat GET Request | PortSwigger"
description: >-
  Web Cache Poisoning via a Fat GET Request notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Web Cache Poisoning via a Fat GET Request

### Web Cache Poisoning via a Fat GET Request

{% embed URL="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-fat-get" %}

This lab is vulnerable to poisoning of the web cache because it accepts **GET requests with a body**, but **the body is not included in the cache key**. /
A user regularly visits the home page of the site with Chrome. /
The goal is to poison the cache so that the response runs `alert(1)` in the victim's browser.

**Initial analysis**

By intercepting the request to the home page, we observe the presence of the following cookie

<pre class="language-HTTP"><code class="lang-HTTP"><strong>Cookie: country=[object Object]
</strong></code></pre>

This cookie is generated from the JavaScript file loaded by the page:

```bash
/js/geolocate.js
```

<figure><img src="../../.gitbook/assets/{37A0209B-9D6E-4FEF-BB1E-9D33093BCC00}.png" alt=""><figcaption></figcaption></figure>

**Analysis of `geolocate.js`**

Accessing the following directly:/
`/js/geolocate.js?callback=setCountryCookie`

The following code is obtained:

{% code overflow="wrap" %}
```javascript
const setCountryCookie = (country) => {
    document.cookie = 'country=' + country;
};
const setLangCookie = (lang) => {
    document.cookie = 'lang=' + lang;
};
setCountryCookie"({"country":"United Kingdom"});
```
{% endcode %}

We observe that:

* The `callback` parameter is used to define the function called.
* The passed value is then executed on the client side.

**Exploitation of vulnerability**

When loading the home page, the site automatically calls:/
`/js/geolocate.js?callback=setCountryCookie`

By exploiting the fact that:

* The server accepts GET requests with a body.
* The body is not included in the cache key.

```bash
callback=alert(1)
```

<figure><img src="../../.gitbook/assets/{772A3B06-9123-4953-BACB-06F8D08DABA6}.png" alt=""><figcaption></figcaption></figure>

We force a **new parameter `callback`** in the body of the GET request, giving it the following value:

<figure><img src="../../.gitbook/assets/{E92EC295-36D2-427D-8221-3BCC26B2A8BF}.png" alt=""><figcaption></figcaption></figure>

The cached response now contains the call to `alert(1)`.

<figure><img src="../../.gitbook/assets/{234018E6-2202-4AE5-8C2D-E76CAC9D34C2}.png" alt=""><figcaption></figcaption></figure>
