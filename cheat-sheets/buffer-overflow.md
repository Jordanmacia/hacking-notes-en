---
title: Buffer Overflow
description: >-
  Local buffer-overflow analysis using reproducible inputs, crash evidence, debugger state, cyclic offsets, and mitigation inspection.
icon: lock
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

# Buffer Overflow

## Buffer Overflow — Cheat Sheet

{% hint style="info" %}
**What is Buffer Overflow?**

A buffer overflow occurs when an operation writes beyond a buffer's bounds. The consequence depends on overwritten data, memory layout, and protections; start with a reproducible crash and establish which bytes influence the fault.
{% endhint %}

<details open>

<summary>Binary and Mitigation Inventory</summary>

{% code title="Identify binary architecture" overflow="wrap" %}
```bash
file ./sample
```
{% endcode %}

{% code title="Inspect ELF headers" overflow="wrap" %}
```bash
readelf -h ./sample
```
{% endcode %}

{% code title="Inspect executable-stack flags" overflow="wrap" %}
```bash
readelf -W -l ./sample | grep GNU_STACK
```
{% endcode %}

{% code title="Inspect RELRO and immediate binding hints" overflow="wrap" %}
```bash
readelf -W -l ./sample | grep GNU_RELRO
readelf -W -d ./sample | grep -E 'BIND_NOW|FLAGS'
```
{% endcode %}

An imported symbol is a hint; check the particular vulnerable function too.

{% code title="Look for stack-canary imports" overflow="wrap" %}
```bash
readelf -Ws ./sample | grep __stack_chk_fail
```
{% endcode %}

</details>

<details open>

<summary>Crash Reproduction</summary>

{% code title="Create a bounded input file" overflow="wrap" %}
```python
from pathlib import Path
Path("input.bin").write_bytes(b"A" * 256)
```
{% endcode %}

{% code title="Debug the local sample" overflow="wrap" %}
```bash
gdb -q ./sample
```
{% endcode %}

Register names and word sizes here assume x86-64.

{% code title="Run with file input and inspect the fault" overflow="wrap" %}
```text
run < input.bin
info registers
bt
x/32gx $rsp
```
{% endcode %}

{% code title="Generate an offset pattern" overflow="wrap" %}
```python
from pwn import cyclic
with open("pattern.bin", "wb") as stream:
    stream.write(cyclic(512, n=8))
```
{% endcode %}

Use the same n value as generation and confirm byte order from the crash.

{% code title="Resolve an observed pattern value" overflow="wrap" %}
```python
from pwn import cyclic_find
observed = b"REPLACE8"  # Replace with the exact eight observed bytes.
print(cyclic_find(observed, n=8))
```
{% endcode %}

</details>

<details open>

<summary>Data Flow and Root Cause</summary>

{% code title="Inspect the failing function" overflow="wrap" %}
```text
disassemble /r vulnerable
info frame
x/64bx $rsp
```
{% endcode %}

{% code title="Break before a suspect copy" overflow="wrap" %}
```text
break vulnerable
run < input.bin
nexti
info registers
```
{% endcode %}

{% code title="Observe a local variable when symbols are available" overflow="wrap" %}
```text
print sizeof(buffer)
print &buffer
watch sentinel
continue
```
{% endcode %}

{% code title="Record exploitability constraints" overflow="wrap" %}
```text
Architecture and endianness
Exact input length and offset
Overwritten object or saved pointer
Crash instruction and access type
ASLR / PIE / NX / canary / RELRO state
Input byte restrictions
```
{% endcode %}

Instrumentation changes layout; use it to identify invalid writes rather than infer production offsets.

{% code title="Build a local AddressSanitizer diagnostic" overflow="wrap" %}
```bash
cc -g -O1 -fsanitize=address -fno-omit-frame-pointer sample.c -o sample-asan
```
{% endcode %}

</details>
