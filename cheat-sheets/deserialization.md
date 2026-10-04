---
title: Deserialization
description: >-
  Serialization fingerprints, harmless format probes, object hooks, and signature checks across common runtimes.
icon: box-archive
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

# Deserialization

## Deserialization — Cheat Sheet

{% hint style="info" %}
**What is Deserialization?**

Insecure deserialization occurs when untrusted serialized data is reconstructed with unsafe object types or behavior. Impact depends on available classes, loading rules, signatures, and object hooks; a recognizable format does not guarantee an exploitable gadget chain.
{% endhint %}

<details open>

<summary>Format Recognition</summary>

{% code title="Recognize common binary prefixes" overflow="wrap" %}
```text
Java serialization: ac ed 00 05 (Base64 often starts rO0AB)
Python pickle: 80 04 or 80 05 for common binary protocols
PHP: O: for objects, a: for arrays, s: for strings
```
{% endcode %}

These are clues, not definitive proof. Transport encoding can hide the underlying format.

{% code title="Inspect an encoded sample as bytes" overflow="wrap" %}
```python
import base64
sample = 'BASE64_SAMPLE'
raw = base64.b64decode(sample, validate=True)
print(raw[:16].hex())
```
{% endcode %}

Decode for inspection without invoking a deserializer.

{% code title="Compare serialized PHP scalar values" overflow="wrap" %}
```php
<?php
$sample = ["role" => "reader", "marker" => "deser-marker"];
echo serialize($sample);
?>
```
{% endcode %}

Generate your own baseline with correct string lengths.

</details>

<details open>

<summary>Harmless Object Probes</summary>

{% code title="Build a local PHP object sample" overflow="wrap" %}
```php
<?php
class Probe { public $marker = "deser-marker"; }
echo serialize(new Probe());
?>
```
{% endcode %}

The receiving application must recognize or autoload a relevant class; this local class name alone conveys no remote behavior.

{% code title="Generate a benign Python pickle" overflow="wrap" %}
```python
import pickle, base64
sample = {'marker': 'deser-marker', 'count': 1}
print(base64.b64encode(pickle.dumps(sample, protocol=4)).decode())
```
{% endcode %}

Use only trusted local data for generation; do not load unknown pickle data for inspection.

{% code title="Create a Java serialization baseline" overflow="wrap" %}
```java
import java.io.*;
class Probe {
  public static void main(String[] args) throws Exception {
    try (ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("probe.ser"))) {
      out.writeObject("deser-marker");
    }
  }
}
```
{% endcode %}

A serialized string establishes format handling without relying on gadget classes.

</details>

<details open>

<summary>Type and Integrity Boundaries</summary>

{% code title="Probe supplied type metadata" overflow="wrap" %}
```json
{"@type":"com.example.Marker","marker":"deser-marker"}
```
{% endcode %}

Type-property names vary by framework. Unexpected class-loading errors can indicate polymorphic binding, but generic JSON parsing is not object deserialization.

{% code title="Inspect PHP object hooks" overflow="wrap" %}
```text
__wakeup()
__unserialize(array $data)
__destruct()
```
{% endcode %}

Trace reachable hooks and properties in the actual application; a hook name alone is not an exploit.

{% code title="Compare tampering with signed data" overflow="wrap" %}
```text
1. Capture serialized data and its signature.
2. Change one harmless field without changing the signature.
3. Confirm rejection before object construction.
```
{% endcode %}

Distinguish decoding failures from signature enforcement.

{% code title="Compare data-only parsing" overflow="wrap" %}
```python
import json
value = json.loads('{"marker":"deser-marker"}')
print(type(value).__name__)
```
{% endcode %}

Data-only JSON parsing avoids arbitrary object reconstruction; later dynamic type handling can reintroduce risk.

</details>

