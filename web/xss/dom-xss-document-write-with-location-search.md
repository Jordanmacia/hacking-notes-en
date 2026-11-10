---
title: "XSS DOM document.write with location.search | PortSwigger"
description: >-
  XSS DOM document.write with location.search notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# XSS DOM document.write with location.search

### DOM XSS in document.write Sink Using Source location.search

{% embed URL="https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink" %}

This lab contains an XSS-side DOM vulnerability in the search query tracking feature. The page uses `document.write` to write data from `location.search` into the DOM, which can be controlled via URL.

**Description of vulnerability**/
`document.write` is called with the `location.search` string without sanitation. As the input comes directly from the URL, an attacker can inject HTML/JS into the page by manipulating `location.search`.

<figure><img src="../../.gitbook/assets/{71C2914B-1181-4283-97D9-BE369005ECA2}.png" alt=""><figcaption></figcaption></figure>

**Objective for resolution**
Perform an XSS attack on the DOM side that calls the `alert()` function when the page is loaded.

**Comments/indices**/
The code generates something like a `<img>` tag containing a `searchTerms` parameter between quotes, for example:

```html
<img src="/resources/images/tracker.gif?searchTerms=Jordan">
```

<figure><img src="../../.gitbook/assets/{D88B1544-A14A-483D-843A-87C3D304FE97}.png" alt=""><figcaption></figcaption></figure>

If you close the `<img>` tag and quotes, you can insert arbitrary HTML/JS content.

**Examples of tested payloads (provided)**/
Close the tag and inject HTML:

```html
"><h1>hack</h1>
```

<figure><img src="../../.gitbook/assets/{69F16E73-C94E-482E-B6AE-BAC849952B9E}.png" alt=""><figcaption></figcaption></figure>

Close the tag and inject script to trigger `alert`:

```javascript
"><script>alert("xss")</script>
```

<figure><img src="../../.gitbook/assets/{6656AD8C-DF1B-4935-AE99-1203574875DC}.png" alt=""><figcaption></figcaption></figure>
