---
title: CORS
description: >-
  Origin-policy probes, credentialed browser checks, preflight inspection, and cache variation for CORS.
icon: globe
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# CORS

## CORS — Cheat Sheet

{% hint style="info" %}
**What is CORS?**

Cross-Origin Resource Sharing controls which external origins may read responses in a browser. A misconfiguration becomes sensitive when an untrusted origin can read data that should remain restricted; reflected headers alone do not establish that impact.
{% endhint %}

<details open>

<summary>Origin Validation</summary>

{% code title="Probe a foreign origin" overflow="wrap" %}
```bash
curl -sS -D - -o /dev/null 'https://api.example/account' -H 'Origin: https://other.example'
```
{% endcode %}

Compare Access-Control-Allow-Origin against the supplied value and check whether credentials are allowed.

{% code title="Compare related hostnames" overflow="wrap" %}
```text
https://api.example.other.example
https://other-api.example
https://api.example:444
http://api.example
```
{% endcode %}

These are distinct origins. Test exact host, scheme, and port checks rather than assuming substring matching.

{% code title="Probe a null origin" overflow="wrap" %}
```bash
curl -i 'https://api.example/account' -H 'Origin: null'
```
{% endcode %}

A null allowance can apply to sandboxed documents and other opaque origins; establish it in a browser.

</details>

<details open>

<summary>Browser Proof</summary>

{% code title="Read a response from another origin" overflow="wrap" %}
```html
<pre id="result"></pre>
<script>
fetch("https://api.example/account", {credentials: "include"})
  .then(r => r.text())
  .then(t => document.getElementById("result").textContent = t)
  .catch(e => console.log(e));
</script>
```
{% endcode %}

Host the page on the origin under test. Successful authenticated response access is stronger evidence than curl headers.

{% code title="Create an opaque-origin document" overflow="wrap" %}
```html
<iframe sandbox="allow-scripts" srcdoc="<script>fetch('https://api.example/account', {credentials:'include'}).then(r=>r.text()).then(console.log).catch(console.log)</script>"></iframe>
```
{% endcode %}

The sandbox omits allow-same-origin, producing an opaque origin. Cookie and browser privacy policies can still prevent authenticated access.

{% code title="Recognize a blocked credential combination" overflow="wrap" %}
```http
Access-Control-Allow-Origin: *
Access-Control-Allow-Credentials: true
```
{% endcode %}

Browsers reject wildcard origin for credentialed reads; this pair does not automatically expose session data.

</details>

<details open>

<summary>Preflight and Caching</summary>

{% code title="Inspect requested method and headers" overflow="wrap" %}
```bash
curl -i -X OPTIONS 'https://api.example/preferences' -H 'Origin: https://other.example' -H 'Access-Control-Request-Method: PATCH' -H 'Access-Control-Request-Headers: content-type,x-client-id'
```
{% endcode %}

Check allowed origin, methods, and headers, then confirm the browser sends the actual request.

{% code title="Observe a JSON preflight" overflow="wrap" %}
```javascript
fetch("https://api.example/preferences", {
  method: "PATCH", credentials: "include",
  headers: {"Content-Type": "application/json", "X-Client-Id": "cors-marker"},
  body: JSON.stringify({theme: "light"})
});
```
{% endcode %}

Use the Network panel to distinguish OPTIONS from PATCH.

{% code title="Compare origin-dependent responses" overflow="wrap" %}
```bash
curl -sS -D - -o /dev/null 'https://api.example/public' -H 'Origin: https://one.example'
curl -sS -D - -o /dev/null 'https://api.example/public' -H 'Origin: https://two.example'
```
{% endcode %}

When the origin header changes the response, inspect Vary: Origin and any intermediate cache.

{% code title="Inspect readable custom headers" overflow="wrap" %}
```http
Access-Control-Expose-Headers: X-Report-Id
Access-Control-Allow-Origin: https://other.example
```
{% endcode %}

Response-body access and custom response-header access have different controls. CORS does not authenticate API clients.

</details>
