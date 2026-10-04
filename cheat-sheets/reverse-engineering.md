---
title: Reverse Engineering
description: >-
  Static and debugger-assisted binary analysis for symbols, imports, control flow, strings, and calling conventions.
icon: image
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

# Reverse Engineering

## Reverse Engineering — Cheat Sheet

{% hint style="info" %}
**What is Reverse Engineering?**

Reverse engineering infers a program's behavior from its code and data. Start with architecture and file format, then connect strings, imports, and call sites; decompiler output is an interpretation that should be checked against instructions.
{% endhint %}

<details open>

<summary>Static Inventory</summary>

{% code title="Identify the file format and architecture" overflow="wrap" %}
```bash
file ./sample
```
{% endcode %}

{% code title="Read ELF entry point and type" overflow="wrap" %}
```bash
readelf -h ./sample
```
{% endcode %}

{% code title="Inspect linked-library requirements without running the binary" overflow="wrap" %}
```bash
readelf -d ./sample | grep NEEDED
```
{% endcode %}

{% code title="Inspect symbols and imports" overflow="wrap" %}
```bash
readelf -Ws ./sample
```
{% endcode %}

{% code title="Extract printable strings with file offsets" overflow="wrap" %}
```bash
strings -a -t x ./sample
```
{% endcode %}

</details>

<details open>

<summary>Code and Data Relationships</summary>

{% code title="Disassemble with Intel syntax" overflow="wrap" %}
```bash
objdump -d -M intel ./sample
```
{% endcode %}

{% code title="Inspect one symbol when available" overflow="wrap" %}
```bash
objdump -d -M intel --disassemble=main ./sample
```
{% endcode %}

{% code title="Inspect a read-only data section" overflow="wrap" %}
```bash
objdump -s -j .rodata ./sample
```
{% endcode %}

{% code title="Inspect relocations" overflow="wrap" %}
```bash
readelf -r ./sample
```
{% endcode %}

{% code title="Follow a static-analysis lead" overflow="wrap" %}
```text
Interesting string or imported function
Cross-reference to using instruction
Containing function and callers
Input source and comparison logic
Success and failure branches
```
{% endcode %}

</details>

<details open>

<summary>Debugger Confirmation</summary>

Run unfamiliar binaries only in the prepared analysis environment.

{% code title="Open the program in GDB" overflow="wrap" %}
```bash
gdb -q ./sample
```
{% endcode %}

{% code title="Inspect instructions at the current location" overflow="wrap" %}
```text
set disassembly-flavor intel
starti
x/10i $pc
```
{% endcode %}

{% code title="Break on a known comparison function" overflow="wrap" %}
```text
break strcmp
run
info registers
```
{% endcode %}

These registers assume the System V AMD64 calling convention, not Windows x64.

{% code title="Inspect comparison arguments on x86-64 Linux" overflow="wrap" %}
```text
x/s $rdi
x/s $rsi
```
{% endcode %}

{% code title="Record inferred behavior precisely" overflow="wrap" %}
```text
Function or address
Observed inputs
Relevant branch condition
Output or side effect
Calling convention
What was confirmed dynamically
What remains inferred
```
{% endcode %}

</details>
