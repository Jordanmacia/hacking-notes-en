---
title: postMessage Security
description: >-
  Cross-window messaging probes for exact origin checks, sender binding, message types, and unsafe DOM sinks.
icon: paper-plane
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

# postMessage Security

## postMessage Security — Cheat Sheet

{% hint style="info" %}
**What is postMessage Security?**

postMessage lets browser windows communicate across origins. Receivers must validate who sent a message and what its data means, while senders should target the intended origin; unsafe handlers can turn an untrusted message into an action or DOM injection.
{% endhint %}

<details open>

<summary>Sender and Recipient</summary>

{% code title="Send a marker to an iframe" overflow="wrap" %}
```html
<iframe id="target" src="https://app.example/widget"></iframe>
<script>
const frame = document.getElementById("target");
frame.onload = () => frame.contentWindow.postMessage({type:"probe",value:"message-marker"}, "https://app.example");
</script>
```
{% endcode %}

Use the receiver's expected message schema; a delivered event does not prove an unsafe handler.

{% code title="Inspect incoming messages" overflow="wrap" %}
```javascript
addEventListener("message", e => console.log(e.origin, e.source, e.data));
```
{% endcode %}

Log origin and source to understand the channel in a local test page.

{% code title="Compare exact origin checks" overflow="wrap" %}
```javascript
addEventListener("message", e => {
  if (e.origin !== "https://trusted.example") return;
  if (e.source !== expectedWindow) return;
  console.log(e.data);
});
```
{% endcode %}

Exact origin and expected window checks prevent substring and unrelated-window confusion.

{% code title="Probe hostname lookalikes" overflow="wrap" %}
```text
https://trusted.example.other.example
https://other-trusted.example
http://trusted.example
```
{% endcode %}

Each is a different origin. Checks using includes or loosely anchored expressions can misclassify them.

</details>

<details open>

<summary>Message Data and Sinks</summary>

{% code title="Send an HTML-shaped marker" overflow="wrap" %}
```json
{"type":"render","html":"<svg onload=alert('message-marker')>"}
```
{% endcode %}

Only a receiver that accepts this shape and reaches an unsafe HTML sink can execute it.

{% code title="Compare navigation messages" overflow="wrap" %}
```json
{"type":"navigate","url":"https://other.example/message-marker"}
```
{% endcode %}

Destination authorization and scheme checks must apply after message validation.

{% code title="Validate data structure before actions" overflow="wrap" %}
```javascript
if (!e.data || typeof e.data !== "object") return;
if (e.data.type !== "status") return;
if (typeof e.data.value !== "string") return;
output.textContent = e.data.value;
```
{% endcode %}

Type checks and textContent prevent this particular message from becoming markup.

{% code title="Review wildcard target use" overflow="wrap" %}
```javascript
otherWindow.postMessage({type:"status",value:"non-sensitive-marker"}, "*");
```
{% endcode %}

Wildcard targets are especially risky for secrets if the recipient window can navigate. Prefer an explicit origin.

</details>
