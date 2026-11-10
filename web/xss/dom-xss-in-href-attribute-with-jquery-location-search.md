---
title: "DOM XSS in an href Attribute with jQuery and location.search | PortSwigger"
description: >-
  DOM XSS in an href Attribute with jQuery and location.search notes for
  PortSwigger Web Security Academy labs, including exploitation workflow,
  payload testing, Burp Suite validation, and remediation c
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

# DOM XSS in an href Attribute with jQuery and location.search

### DOM XSS in JQuery Anchor href Attribute Sink Using location.search Source

Vulnerability DOM XSS on the feedback page. The site uses the `$` function of jQuery to select a `<a>` element (the back link) and replaces its `href` attribute with a value extracted from `location.search`. This value can be controlled via URL.

**Study of the lab:**/ Make the "back" link trigger `alert(document.cookie)` when you click on it (run an alert containing the cookies on the page).

<figure><img src="../../.gitbook/assets/{DEA680DF-93BC-4DBC-8C56-DE289A554F15}.png" alt=""><figcaption></figcaption></figure>

**Observations :**

* The "back" button refers to the root of the site; it is connected to a `returnPath` parameter in the URL.
* By modifying `returnPath`, you can define the destination of the `href` link.

Use a JavaScript scheme in `href`:

```javascript
javascript:alert(0)
```

To retrieve the session cookie and display:

```javascript
javascript:alert(document.cookie)
```

<figure><img src="../../.gitbook/assets/{1F6159B5-826F-4C62-B7BD-553F80FC3367}.png" alt=""><figcaption></figcaption></figure>
