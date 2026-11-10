---
title: "Web Cache Poisoning via an Unkeyed Query Parameter | PortSwigger"
description: >-
  Web Cache Poisoning via an Unkeyed Query Parameter notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Web Cache Poisoning via an Unkeyed Query Parameter

### Web Cache Poisoning via an Unkeyed Query Parameter

{% embed URL="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-unkeyed-param" %}

This lab is vulnerable to a web cache poisoning attack as a query parameter is not included in the cache key. /
A user regularly visits the home page of the site using Chrome. /
The goal is to poison the cache so that the home page serves a reply running `alert(1)` in the victim's browser.

**Initial analysis**

* By intercepting the root page response, a **canonical** link is observed.
* If you access the URL with an arbitrary parameter, for example `/?hello`, the value is well reflected in the answer

<figure><img src="../../.gitbook/assets/{F524D9FB-B23A-4150-81DA-8F20E7419FC7}.png" alt=""><figcaption></figcaption></figure>

Injecting a payload like:

```bash
/?test'/><script>alert(1)</script>
```

* HTML code is interpreted in response, but no alerts run on victim side.

<figure><img src="../../.gitbook/assets/{734F33BC-EB04-480C-A19E-D18BE89A91C9}.png" alt=""><figcaption></figcaption></figure>

**Identified problem**

The cache considers each variation of the `?test` parameter as a new input. /
Thus, with each change in value, the cache is regenerated and poisoning does not persist.

However, some parameters are **totally ignored** by the cache key:

* Their name and value are not taken into account.
* The cached response remains the same, even if their value changes.

**Identification of the unindexed parameter**

<figure><img src="../../.gitbook/assets/{01DA2100-8C27-4CB0-BFF0-3EFE3043FE34}.png" alt=""><figcaption></figcaption></figure>

Using **Param Miner** (function  Guess query parameters ), the `utm_content` parameter is identified.

<figure><img src="../../.gitbook/assets/{05D74FEB-B745-45BE-B1A4-CC31B5C89F63}.png" alt=""><figcaption></figcaption></figure>

* By testing different values for this parameter, we find that the cache remains unchanged, confirming that it is not included in the cache key.

<pre class="language-bash"><code class="lang-bash"><strong>/?utm_content=test
</strong></code></pre>

<figure><img src="../../.gitbook/assets/{39C0B55B-4D1C-4D05-9E2F-10064DBBE52C}.png" alt=""><figcaption></figcaption></figure>

**Exploitation**

The malicious payload is then injected into this unindexed parameter:

```bash
/?utm_content='/><script>alert(1)</script>
```

The poisoned response is stored in the cache and served to the following visitors.

<figure><img src="../../.gitbook/assets/{B11F48CD-41CB-4DF8-8C99-A21C820C843B}.png" alt=""><figcaption></figcaption></figure>
