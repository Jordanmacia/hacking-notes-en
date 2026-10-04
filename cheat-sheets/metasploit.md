---
title: Metasploit
description: >-
  Metasploit console workflows for module discovery, service inventory, option checks, session handling, and repeatable resource files.
icon: flask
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

# Metasploit

## Metasploit — Cheat Sheet

{% hint style="info" %}
**What is Metasploit?**

Metasploit organizes scanners, exploits, payloads, and post-exploitation functions into modules. Each module has its own required options and behavior; inspect its documentation and compatibility before running it.
{% endhint %}

<details open>

<summary>Console and Module Discovery</summary>

{% code title="Launch the console" overflow="wrap" %}
```bash
msfconsole -q
```
{% endcode %}

{% code title="Search by module type" overflow="wrap" %}
```text
search type:auxiliary name:http
```
{% endcode %}

{% code title="Inspect a module before selecting it" overflow="wrap" %}
```text
info auxiliary/scanner/http/http_version
```
{% endcode %}

{% code title="Select an HTTP version scanner" overflow="wrap" %}
```text
use auxiliary/scanner/http/http_version
```
{% endcode %}

{% code title="Check required and advanced options" overflow="wrap" %}
```text
show options
show advanced
```
{% endcode %}

</details>

<details open>

<summary>Service Inventory</summary>

{% code title="Configure a concrete target" overflow="wrap" %}
```text
set RHOSTS 192.0.2.20
set RPORT 8080
set THREADS 2
run
```
{% endcode %}

{% code title="Check PostgreSQL version information" overflow="wrap" %}
```text
use auxiliary/scanner/postgres/postgres_version
set RHOSTS 192.0.2.21
run
```
{% endcode %}

{% code title="Check database connectivity" overflow="wrap" %}
```text
db_status
```
{% endcode %}

{% code title="Create a separate workspace" overflow="wrap" %}
```text
workspace -a inventory-lab
```
{% endcode %}

{% code title="Import an Nmap XML inventory" overflow="wrap" %}
```text
db_import evidence/services.xml
hosts
services
```
{% endcode %}

</details>

<details open>

<summary>Options, Sessions, and Reproducibility</summary>

Available payloads depend on the selected exploit module.

{% code title="Review compatible payloads" overflow="wrap" %}
```text
show payloads
```
{% endcode %}

Support and side effects depend on the module; unsupported checks are reported explicitly.

{% code title="Check a module without invoking its exploit method" overflow="wrap" %}
```text
check
```
{% endcode %}

{% code title="List and enter an existing session" overflow="wrap" %}
```text
sessions -l
sessions -i 1
```
{% endcode %}

{% code title="Inspect background jobs" overflow="wrap" %}
```text
jobs -l
```
{% endcode %}

{% code title="Record console output" overflow="wrap" %}
```text
spool evidence/msfconsole.txt
version
spool off
```
{% endcode %}

A resource file contains the same console commands, one per line.

{% code title="Replay a scanner resource file" overflow="wrap" %}
```bash
msfconsole -q -r inventory.rc
```
{% endcode %}

</details>
