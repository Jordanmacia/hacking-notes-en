---
description: >-
  DOM XSS in AngularJS with Encoded Angle Brackets and Quotes notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# DOM XSS in AngularJS with Encoded Angle Brackets and Quotes

### DOM XSS in AngularJS Expression with Angle Brackets and Double Quotes HTML-encoded

{% embed URL="https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink-inside-select-element" %}

This activity shows an XSS DOM vulnerability in an AngularJS expression used by the search feature. AngularJS analyzes HTML nodes containing the `ng-app` directive and allows you to evaluate expressions inside double brackets `{{ }}` — which can be abused to run JavaScript even when the `<` and `>` angle brackets and quotes are encoded on the HTML side. Lab objective: Inject an AngularJS expression that runs `alert()`.

<figure><img src="../../.gitbook/assets/{036786BD-5996-461F-9BA2-76A16B88C5B8}.png" alt=""><figcaption></figcaption></figure>

* Site analysis with Wappalyzer indicates the presence of AngularJS.
* The All The ThingsPayloads resource contains useful payloads for this case (examples provided below).

{% embed URL="https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/XSS%20Injection/5%20-%20XSS%20in%20Angular.md" %}

Payloads tested

```javascript
{{constructor.constructor('alert(1)')()}}
```

```
{{[].pop.constructor&#40'alert\u00281\u0029'&#41&#40&#41}}
```

<figure><img src="../../.gitbook/assets/{33B844DD-73A1-4A36-B28C-4FA2CD0C6B61}.png" alt=""><figcaption></figcaption></figure>
