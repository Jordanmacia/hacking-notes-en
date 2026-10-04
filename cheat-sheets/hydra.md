---
title: Hydra
description: >-
  Online authentication checks with protocol modules, paired credentials, explicit response markers, and controlled parallelism.
icon: rocket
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

# Hydra

## Hydra — Cheat Sheet

{% hint style="info" %}
**What is Hydra?**

Hydra submits username and password candidates to network authentication services. Unlike offline hash recovery, each attempt reaches the service; module selection and reliable success criteria determine whether reported matches are meaningful.
{% endhint %}

<details open>

<summary>Modules and Inputs</summary>

{% code title="Inspect SSH module usage" overflow="wrap" %}
```bash
hydra -U ssh
```
{% endcode %}

{% code title="Check one credential pair" overflow="wrap" %}
```bash
hydra -l analyst -p 'REPLACE_PASSWORD' -t 1 ssh://192.0.2.20
```
{% endcode %}

{% code title="Test a password list for one account" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -t 2 ssh://192.0.2.20
```
{% endcode %}

Each input line uses username:password; pairs are not expanded into a Cartesian product.

{% code title="Read pre-paired credentials" overflow="wrap" %}
```bash
hydra -C pairs.txt -t 2 ftp://192.0.2.21
```
{% endcode %}

{% code title="Use a nondefault SSH port" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -s 2222 -t 2 192.0.2.20 ssh
```
{% endcode %}

</details>

<details open>

<summary>Web Authentication</summary>

{% code title="Inspect form module options" overflow="wrap" %}
```bash
hydra -U http-post-form
```
{% endcode %}

{% code title="Match a form failure string" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -t 2 app.example.test http-post-form '/login:user=^USER^&password=^PASS^:F=Invalid credentials'
```
{% endcode %}

Verify the marker does not appear in failed or redirected responses.

{% code title="Use an explicit success marker" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -t 2 app.example.test https-post-form '/login:user=^USER^&password=^PASS^:S=Welcome analyst'
```
{% endcode %}

{% code title="Check HTTP Basic authentication" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -t 2 app.example.test https-get /restricted/
```
{% endcode %}

{% code title="Check an FTP service" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -t 2 ftp://192.0.2.21
```
{% endcode %}

</details>

<details open>

<summary>Run Control</summary>

{% code title="Stop after a match on the host" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -t 2 -f ssh://192.0.2.20
```
{% endcode %}

{% code title="Set response timeout" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -t 1 -w 10 ssh://192.0.2.20
```
{% endcode %}

{% code title="Write the result file" overflow="wrap" %}
```bash
hydra -l analyst -P candidates.txt -t 2 -o evidence/hydra.txt ssh://192.0.2.20
```
{% endcode %}

{% code title="Resume a restore file" overflow="wrap" %}
```bash
hydra -R
```
{% endcode %}

Interactive verification distinguishes a true login from module-specific response ambiguity.

{% code title="Verify a reported SSH match separately" overflow="wrap" %}
```bash
ssh -p 2222 analyst@192.0.2.20
```
{% endcode %}

</details>
