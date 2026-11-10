---
title: "Web Cache Poisoning via an Unkeyed Query String | PortSwigger"
description: >-
  Web Cache Poisoning via an Unkeyed Query String notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Web Cache Poisoning via an Unkeyed Query String

### Web Cache Poisoning via an Unkeyed Query String

{% embed URL="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-unkeyed-query" %}

This lab presents a vulnerability to poisoning of the web cache due to the fact that the **query string is not included in the cache key**. A legitimate user regularly visits the home page of the site using **Google Chrome**.

The objective is to poison the home page so that it returns a response containing a **JavaScript running `alert(1)`** in the victim's browser.

***

**Step 1: Home Page Interception**

The request to the site root (`/`) is intercepted. /
In the response, we observe the presence of a canonical **link**, which indicates that some elements of the URL can be reflected in HTML.

***

**Step 2: Query string test**

An arbitrary query string is added to the URL:

```bash
/?test
```

The value is well **taken in the response**, which confirms that the query string influences the returned content.

<figure><img src="../../.gitbook/assets/{F4380530-5577-4C17-81E1-72A4F44209FD}.png" alt=""><figcaption></figcaption></figure>

**Step 3: HTML Injection**

The query string is then modified to inject HTML:

```bash
/?test'/><h1>JORDAN</h1>
```

The `<h1>` tag is correctly interpreted by the browser, demonstrating a usable ** HTML injection**.

<figure><img src="../../.gitbook/assets/{B9746F67-1733-44BE-9C4D-DE7C12128D48}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{A8006643-5C60-46F6-959E-A7C7195FB8BD}.png" alt=""><figcaption></figcaption></figure>

**Step 4: JavaScript Injection (Cache poisoning)**

Replace the HTML injection with a JavaScript payload:

```bash
/?test'/><script>alert(1)</script>
```

The answer now contains the script, which is ** run by the browser**.

<figure><img src="../../.gitbook/assets/{789452C2-9E94-4AC9-B846-69E03388E23A}.png" alt=""><figcaption></figcaption></figure>

**Result**

Since the query string is **not included in the cache key**, the poisoned response is stored and served to other users visiting the home page. /
The victim then automatically triggers the execution of `alert(1)` during his visit, which validates the operation of the lab.

<figure><img src="../../.gitbook/assets/{42C67203-FBC2-45CF-8CC8-6502A3A33DD4}.png" alt=""><figcaption></figcaption></figure>
