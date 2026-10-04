---
title: Hashcat
description: >-
  Offline password recovery with hash modes, dictionaries, masks, rules, session checkpoints, and result inspection.
icon: lock-open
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

# Hashcat

## Hashcat — Cheat Sheet

{% hint style="info" %}
**What is Hashcat?**

Hashcat compares locally generated password candidates with stored hashes. The hash mode describes the algorithm and input format; the attack mode describes how candidates are produced.
{% endhint %}

<details open>

<summary>Input and Hash Modes</summary>

{% code title="Inspect detected devices" overflow="wrap" %}
```bash
hashcat -I
```
{% endcode %}

{% code title="Review examples and accepted formats" overflow="wrap" %}
```bash
hashcat --example-hashes
```
{% endcode %}

{% code title="Recover raw SHA-256 candidates" overflow="wrap" %}
```bash
hashcat -m 1400 -a 0 sha256.txt candidates.txt
```
{% endcode %}

{% code title="Recover NTLM candidates" overflow="wrap" %}
```bash
hashcat -m 1000 -a 0 ntlm.txt candidates.txt
```
{% endcode %}

NetNTLMv2 challenge responses are not raw NTLM password hashes.

{% code title="Recover NetNTLMv2 challenge-response candidates" overflow="wrap" %}
```bash
hashcat -m 5600 -a 0 netntlmv2.txt candidates.txt
```
{% endcode %}

{% code title="Check bcrypt candidates" overflow="wrap" %}
```bash
hashcat -m 3200 -a 0 bcrypt.txt candidates.txt
```
{% endcode %}

</details>

<details open>

<summary>Candidate Construction</summary>

{% code title="Combine two wordlists" overflow="wrap" %}
```bash
hashcat -m 1400 -a 1 sha256.txt prefixes.txt suffixes.txt
```
{% endcode %}

{% code title="Append four digits to words" overflow="wrap" %}
```bash
hashcat -m 1400 -a 6 sha256.txt candidates.txt '?d?d?d?d'
```
{% endcode %}

{% code title="Prepend a two-digit prefix" overflow="wrap" %}
```bash
hashcat -m 1400 -a 7 sha256.txt '?d?d' candidates.txt
```
{% endcode %}

Quote masks so shell wildcard expansion cannot change them.

{% code title="Use an explicit password mask" overflow="wrap" %}
```bash
hashcat -m 1400 -a 3 sha256.txt '?u?l?l?l?l?d?d'
```
{% endcode %}

{% code title="Define a custom character set" overflow="wrap" %}
```bash
hashcat -m 1400 -a 3 -1 'abcXYZ012' sha256.txt '?1?1?1?1?1'
```
{% endcode %}

{% code title="Apply a local rule file" overflow="wrap" %}
```bash
hashcat -m 1400 -a 0 sha256.txt candidates.txt -r mutations.rule
```
{% endcode %}

</details>

<details open>

<summary>Sessions and Evidence</summary>

{% code title="Name a resumable session" overflow="wrap" %}
```bash
hashcat -m 1400 -a 0 sha256.txt candidates.txt --session=inventory --status --status-timer=15
```
{% endcode %}

{% code title="Resume its checkpoint" overflow="wrap" %}
```bash
hashcat --session=inventory --restore
```
{% endcode %}

{% code title="Show recovered entries" overflow="wrap" %}
```bash
hashcat -m 1400 sha256.txt --show
```
{% endcode %}

{% code title="List entries still unresolved" overflow="wrap" %}
```bash
hashcat -m 1400 sha256.txt --left
```
{% endcode %}

{% code title="Export matches to a dedicated file" overflow="wrap" %}
```bash
hashcat -m 1400 -a 0 sha256.txt candidates.txt -o recovered.txt
```
{% endcode %}

Optimized kernels may impose mode-specific password length limits; inspect the startup output.

{% code title="Benchmark one mode" overflow="wrap" %}
```bash
hashcat -b -m 1400
```
{% endcode %}

</details>
