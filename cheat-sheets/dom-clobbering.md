---
title: DOM Clobbering
description: >-
  Named-element probes and DOM type checks for globals, form properties, collections, and unsafe URL sinks.
icon: object-group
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

# DOM Clobbering

## DOM Clobbering — Cheat Sheet

{% hint style="info" %}
**What is DOM Clobbering?**

DOM clobbering uses injected HTML names or IDs to influence properties exposed by the DOM. Application code can mistake an element or collection for a configuration value; exploitability depends on which lookup and sink the page actually uses.
{% endhint %}

<details open>

<summary>Named Property Probes</summary>

{% code title="Create a named global candidate" overflow="wrap" %}
```html
<a id="config" href="https://other.example/marker"></a>
```
{% endcode %}

Check whether window.config resolves to an element in the target browser and page.

{% code title="Inspect value and type" overflow="wrap" %}
```javascript
console.log(window.config);
console.log(typeof window.config);
console.log(window.config instanceof Element);
```
{% endcode %}

A named element is not automatically a string or configuration object.

{% code title="Create a collection-shaped value" overflow="wrap" %}
```html
<a id="config"></a>
<a id="config" name="endpoint" href="https://other.example/marker"></a>
```
{% endcode %}

Duplicate IDs can create a collection with named access. Behavior depends on DOM and property lookup.

</details>

<details open>

<summary>Form and Sink Behavior</summary>

{% code title="Shadow a form method" overflow="wrap" %}
```html
<form id="probe"><input name="submit" value="marker"></form>
```
{% endcode %}

A control named submit can shadow form.submit, usually causing a type error rather than script execution.

{% code title="Inspect a named form member" overflow="wrap" %}
```javascript
const form = document.getElementById("probe");
console.log(form.submit, typeof form.submit);
```
{% endcode %}

Verify the actual shadowed property instead of assuming all names override built-ins.

{% code title="Identify a dangerous fallback" overflow="wrap" %}
```javascript
const endpoint = window.config?.endpoint || "/api/default";
console.log(endpoint);
```
{% endcode %}

Trace conversion into a URL or script sink. Optional chaining does not enforce value types.

</details>

<details open>

<summary>Type Boundaries</summary>

{% code title="Require a string configuration value" overflow="wrap" %}
```javascript
const candidate = window.config;
const endpoint = typeof candidate === "string" ? candidate : "/api/default";
```
{% endcode %}

A type check prevents this fallback from accepting elements or collections.

{% code title="Use explicit DOM lookup" overflow="wrap" %}
```javascript
const root = document.getElementById("app-root");
console.log(root?.getAttribute("data-endpoint"));
```
{% endcode %}

Explicit lookups avoid accidental named globals, though their attribute values still need validation.

</details>
