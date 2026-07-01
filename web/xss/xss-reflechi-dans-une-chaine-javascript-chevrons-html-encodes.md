---
description: >-
  Reflected XSS in a JavaScript String with HTML-Encoded Angle Brackets notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Reflected XSS in a JavaScript String with HTML-Encoded Angle Brackets

### Reflected XSS Into a JavaScript String with Angle Brackets HTML Encoded

{% embed url="https://portswigger.net/web-security/cross-site-scripting/contexts/lab-javascript-string-angle-brackets-html-encoded" %}

This lab contains a XSS-type vulnerability reflected in the search query tracking mechanism: the angle brackets (`<` and `>`) are encoded in HTML, but the reflected value is inserted inside a ** JavaScript string**. The goal is to get out of this JS string and call `alert()`.

**Extract relevant to the code observed**

{% code overflow="wrap" %}
```javascript
var searchTerms = 'hello';
   document.write('<img src="/resources/images/tracker.gif?searchTerms='+encodeURIComponent(searchTerms)+'">');
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{F4D7F7B2-0557-41E0-A2B0-85CCD872B93F}.png" alt=""><figcaption></figcaption></figure>

The search value (`searchTerms`) is concatenated in a `document.write` instruction inside a JavaScript-built HTML string. By injecting an apostrophe (`'`) into the value, you can close the current JavaScript string and execute arbitrary code.

```javascript
hello'
```

<figure><img src="../../.gitbook/assets/{4C4E6FD2-56BF-4B1F-A489-67C396363992}.png" alt=""><figcaption></figcaption></figure>

By sending the following string as a search value, you close the string, run `alert(0)` and then close:

```javascript
hello' ; alert(0);'
```

<figure><img src="../../.gitbook/assets/{0F4D322D-7C96-4F38-AC0A-BDA64E513A17}.png" alt=""><figcaption></figcaption></figure>
