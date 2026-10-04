---
title: Prototype Pollution
description: >-
  JavaScript prototype probes for recursive merges, parsed query paths, inherited options, and cleanup.
icon: cubes-stacked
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

# Prototype Pollution

## Prototype Pollution — Cheat Sheet

{% hint style="info" %}
**What is Prototype Pollution?**

Prototype pollution occurs when untrusted property paths modify shared JavaScript prototypes. An inherited property can then influence unrelated objects, but practical impact requires code that uses that property as a security-sensitive option or value.
{% endhint %}

<details open>

<summary>Input Shapes</summary>

{% code title="Probe a parsed JSON prototype key" overflow="wrap" %}
```json
{"__proto__":{"pp_marker":"unique-pp-marker"}}
```
{% endcode %}

JSON.parse creates an ordinary own key here. Pollution happens only if later assignment or merging treats that key unsafely.

{% code title="Probe a constructor path" overflow="wrap" %}
```json
{"constructor":{"prototype":{"pp_marker":"unique-pp-marker"}}}
```
{% endcode %}

This targets recursive path traversal through constructor.prototype; behavior depends on the merge implementation.

{% code title="Try bracket-style query paths" overflow="wrap" %}
```text
?__proto__[pp_marker]=unique-pp-marker
?constructor[prototype][pp_marker]=unique-pp-marker
```
{% endcode %}

Only parsers supporting nested bracket notation can interpret these as property paths.

{% code title="Try dotted query paths" overflow="wrap" %}
```text
?__proto__.pp_marker=unique-pp-marker
?constructor.prototype.pp_marker=unique-pp-marker
```
{% endcode %}

Do not assume dotted keys are expanded; inspect the parser's output.

</details>

<details open>

<summary>Local Confirmation</summary>

{% code title="Observe inherited versus own properties" overflow="wrap" %}
```javascript
const obj = {};
console.log(obj.pp_marker);
console.log(Object.hasOwn(obj, "pp_marker"));
console.log(Object.prototype.pp_marker);
```
{% endcode %}

A marker inherited by fresh objects suggests prototype modification in that runtime.

{% code title="Demonstrate an unsafe assignment locally" overflow="wrap" %}
```javascript
const input = JSON.parse('{"__proto__":{"pp_marker":"local-marker"}}');
const target = {};
Object.assign(target, input);
console.log(target.pp_marker, Object.hasOwn(target, "pp_marker"));
console.log(({}).pp_marker);
```
{% endcode %}

This changes target's prototype via the legacy setter; it does not by itself modify Object.prototype globally.

{% code title="Remove a local marker" overflow="wrap" %}
```javascript
delete Object.prototype.pp_marker;
console.log(({}).pp_marker);
```
{% endcode %}

Clean up the exact marker in your test runtime. Remote process state may persist and cannot be reset through this console.

</details>

<details open>

<summary>Gadgets and Object Handling</summary>

{% code title="Identify inherited option consumption" overflow="wrap" %}
```javascript
const options = {};
if (options.template) {
  console.log("Inherited or own template selected:", options.template);
}
```
{% endcode %}

Trace an actual option into its sink. A marker alone does not demonstrate script or command execution.

{% code title="Use an own-property check" overflow="wrap" %}
```javascript
if (Object.hasOwn(options, "template")) {
  useTemplate(options.template);
}
```
{% endcode %}

Own-property checks prevent inherited values from satisfying this lookup, but do not replace input validation.

{% code title="Compare a null-prototype dictionary" overflow="wrap" %}
```javascript
const options = Object.create(null);
options["__proto__"] = {pp_marker: "dictionary-marker"};
console.log(Object.getPrototypeOf(options));
console.log(Object.hasOwn(options, "__proto__"));
```
{% endcode %}

Null-prototype dictionaries treat this key as ordinary data; nested handling still needs review.

</details>

