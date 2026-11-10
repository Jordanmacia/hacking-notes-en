---
title: "Reverse Engineering Cheat Sheet: Binary Analysis and Debugging"
description: >-
  Reverse engineering commands for binary triage, strings, symbols, imports, disassembly, debugging, patching and anti-analysis checks.
icon: microscope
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

<summary>Static Triage</summary>

{% code title="first command" overflow="wrap" %}
```bash
file ./binary
```
{% endcode %}

{% code title="quick wins" overflow="wrap" %}
```bash
strings -n 6 ./binary
```
{% endcode %}

{% code title="pwn" overflow="wrap" %}
```text
checksec --file=./binary
```
{% endcode %}

{% code title="no GUI needed" overflow="wrap" %}
```bash
objdump -d -M intel ./binary | less
```
{% endcode %}

{% code title="ELF internals" overflow="wrap" %}
```bash
readelf -a ./binary
```
{% endcode %}

</details>

<details open>

<summary>Disassemblers &amp; Decompilers</summary>

{% code title="best free decompiler" overflow="wrap" %}
```text
ghidra
```
{% endcode %}

{% code title="CLI RE" overflow="wrap" %}
```bash
r2 -A ./binary
```
{% endcode %}

{% code title="inside r2" overflow="wrap" %}
```text
[r2] s main; VV
```
{% endcode %}

{% code title="xref hunting" overflow="wrap" %}
```text
[r2] axt @ sym.target
```
{% endcode %}

</details>

<details open>

<summary>Dynamic Analysis</summary>

{% code title="runtime" overflow="wrap" %}
```bash
gdb -q ./binary
```
{% endcode %}

{% code title="pinpoint logic" overflow="wrap" %}
```text
[gdb] b *main+42 ; run ; info registers
```
{% endcode %}

{% code title="memory inspection" overflow="wrap" %}
```text
[gdb] x/20gx $rsp
```
{% endcode %}

{% code title="often reveals the flag/key" overflow="wrap" %}
```text
ltrace ./binary
```
{% endcode %}

{% code title="behavior" overflow="wrap" %}
```text
strace -f ./binary
```
{% endcode %}

</details>

<details open>

<summary>Patching &amp; Anti-Analysis</summary>

{% code title="binary patching" overflow="wrap" %}
```bash
r2 -w ./binary
```
{% endcode %}

{% code title="live bypass" overflow="wrap" %}
```text
[gdb] set $eax = 1
```
{% endcode %}

{% code title="common packer" overflow="wrap" %}
```text
upx -d ./packed_binary
```
{% endcode %}

{% code title="anti-debug" overflow="wrap" %}
```text
# Defeat ptrace anti-debug: LD_PRELOAD a stub ptrace() returning 0
```
{% endcode %}

</details>
