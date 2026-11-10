---
title: "Parameter Cloaking | PortSwigger"
description: >-
  Parameter Cloaking notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Parameter Cloaking

### Parameter Cloaking

{% embed URL="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-param-cloaking" %}

This lab is vulnerable to **web cache poisoning** because a specific parameter is excluded from the cache key. /
In addition, there is a **incoherence in the interpretation of parameters** between the cache system and the back-end. /
A user regularly visits the home page of the site with **Google Chrome**.

Objective:/
Poison the cache using the **parameter cloaking** technique to run `alert(1)` in the victim's browser.

**Observation initiale**

The following cookie appears in the request:

```bash
Cookie: country=[object Object]
```

In the server response, a **geolocate** script is loaded. /
This script uses the cookie value to define the user's country on the client side.

<figure><img src="../../.gitbook/assets/{D9BBC0AD-F7D9-4429-9D29-5FF0E36D48E1}.png" alt=""><figcaption></figcaption></figure>

**Identification of the vulnerable parameter**

Using **Param Miner (Guess query params)**, we detect a behavior of **parameter cloaking**.

<figure><img src="../../.gitbook/assets/{59183D27-91D4-4A67-B37F-9A29856BD6AA}.png" alt=""><figcaption></figcaption></figure>

The parameter discovered is:

```bash
utm_content
```

<figure><img src="../../.gitbook/assets/{7A4C69CA-3BE9-4DCA-8BB2-47C9992BAB3D}.png" alt=""><figcaption></figcaption></figure>

If you access the following URL:

```bash
/?utm_content=z9qc51
```

<figure><img src="../../.gitbook/assets/{F8FDA3E8-345E-4BA2-8936-875627D058CE}.png" alt=""><figcaption></figcaption></figure>

We observe that:

* The parameter value can be freely changed
* The cache ** is not invalidated**
* The answer remains the same for the following users

This confirms that `utm_content` is **excluded from the cache key**.

**Operation via geolocate script**

The script loaded by the page is:

```bash
/js/geolocate.js?callback=setCountryCookie
```

Adding the parameter ignored by the cache:

```bash
/js/geolocate.js?callback=setCountryCookie=test?utm_content=z9111
```

The following behavior is observed:

* The `test` value is reflected in the response
* The cache remains unchanged

This indicates that the back-end interprets the parameters differently from the cache.

<figure><img src="../../.gitbook/assets/{8770FD66-DE7B-489B-918D-FD164C725FD0}.png" alt=""><figcaption></figcaption></figure>

**Injection via Parameter Cloaking**

This parsing difference is exploited by injecting a **second parameter callback** masked by `utm_content`:

```bash
/js/geolocate.js?callback=setCountryCookie&utm_content=z9111;callback=alert(1)
```

Outcome:

* The cache always considers the request identical

<figure><img src="../../.gitbook/assets/{E0C7D0B7-48EF-4AA5-89D4-C313340F619F}.png" alt=""><figcaption></figcaption></figure>

The backend interprets `callback=alert(1)` as a valid new parameter

The generated JavaScript runs `alert(1)`

<figure><img src="../../.gitbook/assets/{8AB5CB75-F0E8-4DD7-B637-93BC769301E4}.png" alt=""><figcaption></figcaption></figure>
