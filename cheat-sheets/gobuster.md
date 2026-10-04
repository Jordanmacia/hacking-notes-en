---
title: Gobuster
description: >-
  Path, DNS, and virtual-host discovery with explicit wordlists, wildcard filtering, and saved results.
icon: hashtag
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

# Gobuster

## Gobuster — Cheat Sheet

{% hint style="info" %}
**What is Gobuster?**

Gobuster checks candidate resource names against HTTP or DNS responses. Choose its mode for the object being discovered and establish how the target handles nonexistent names before interpreting hits.
{% endhint %}

<details open>

<summary>HTTP Resource Discovery</summary>

{% code title="Review mode-specific flags" overflow="wrap" %}
```bash
gobuster dir --help
```
{% endcode %}

{% code title="Search a path wordlist" overflow="wrap" %}
```bash
gobuster dir -u 'https://app.example.test/' -w paths.txt
```
{% endcode %}

{% code title="Include extension variants" overflow="wrap" %}
```bash
gobuster dir -u 'https://app.example.test/' -w names.txt -x json,txt,bak
```
{% endcode %}

{% code title="Filter a wildcard response length" overflow="wrap" %}
```bash
gobuster dir -u 'https://app.example.test/' -w paths.txt --exclude-length 1420
```
{% endcode %}

Do not automatically treat every redirect as a distinct resource.

{% code title="Retain redirect responses" overflow="wrap" %}
```bash
gobuster dir -u 'https://app.example.test/' -w paths.txt -b 404
```
{% endcode %}

</details>

<details open>

<summary>Authentication and Request Control</summary>

{% code title="Supply an application session" overflow="wrap" %}
```bash
gobuster dir -u 'https://app.example.test/' -w paths.txt -c 'session=REPLACE_SESSION'
```
{% endcode %}

{% code title="Set a bearer header" overflow="wrap" %}
```bash
gobuster dir -u 'https://api.example.test/' -w paths.txt -H 'Authorization: Bearer REPLACE_TOKEN'
```
{% endcode %}

{% code title="Route through an HTTP proxy" overflow="wrap" %}
```bash
gobuster dir -u 'https://app.example.test/' -w paths.txt --proxy 'http://127.0.0.1:8080'
```
{% endcode %}

{% code title="Limit worker concurrency" overflow="wrap" %}
```bash
gobuster dir -u 'https://app.example.test/' -w paths.txt -t 5 --delay 200ms
```
{% endcode %}

{% code title="Save a discovery run" overflow="wrap" %}
```bash
gobuster dir -u 'https://app.example.test/' -w paths.txt -o evidence/gobuster.txt
```
{% endcode %}

</details>

<details open>

<summary>DNS and Virtual Hosts</summary>

{% code title="Search subdomain candidates" overflow="wrap" %}
```bash
gobuster dns -d example.test -w subdomains.txt
```
{% endcode %}

{% code title="Use an internal DNS server" overflow="wrap" %}
```bash
gobuster dns -d example.test -w subdomains.txt -r 192.0.2.53
```
{% endcode %}

{% code title="Include resolved addresses" overflow="wrap" %}
```bash
gobuster dns -d example.test -w subdomains.txt -i
```
{% endcode %}

{% code title="Append the virtual-host domain" overflow="wrap" %}
```bash
gobuster vhost -u 'http://example.test/' -w hosts.txt --append-domain
```
{% endcode %}

Compare a candidate with a random Host header before confirming it.

{% code title="Remove default virtual-host pages" overflow="wrap" %}
```bash
gobuster vhost -u 'http://example.test/' -w hosts.txt --append-domain --exclude-length 1420
```
{% endcode %}

</details>
