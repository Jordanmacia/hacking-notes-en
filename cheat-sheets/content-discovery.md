---
title: Content Discovery
description: >-
  HTTP resource discovery from application hints, wordlists, extension variants, and response comparison.
icon: sliders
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

# Content Discovery

## Content Discovery — Cheat Sheet

{% hint style="info" %}
**What is Content Discovery?**

Content discovery locates reachable application resources that ordinary navigation may omit. A URL hit becomes useful evidence only after distinguishing the resource from wildcard responses, redirects, and authentication templates.
{% endhint %}

<details open>

<summary>Application Hints</summary>

{% code title="Inspect robots directives" overflow="wrap" %}
```bash
curl --silent --show-error 'https://app.example.test/robots.txt'
```
{% endcode %}

{% code title="Read a sitemap" overflow="wrap" %}
```bash
curl --silent --show-error 'https://app.example.test/sitemap.xml'
```
{% endcode %}

{% code title="Search captured HTML for references" overflow="wrap" %}
```bash
rg -o '(href|src)="[^"]+"' homepage.html
```
{% endcode %}

Static string extraction misses computed routes and can return non-endpoint values.

{% code title="Extract path-shaped strings from JavaScript" overflow="wrap" %}
```bash
rg -o '"/[A-Za-z0-9_./?=&-]+"' app.js
```
{% endcode %}

{% code title="Probe a documented metadata endpoint" overflow="wrap" %}
```bash
curl --include 'https://app.example.test/.well-known/security.txt'
```
{% endcode %}

</details>

<details open>

<summary>Wordlist Discovery</summary>

{% code title="Probe root paths" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -ac
```
{% endcode %}

{% code title="Check a known application prefix" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/portal/FUZZ' -ac
```
{% endcode %}

{% code title="Try backup-shaped file variants" overflow="wrap" %}
```bash
ffuf -w names.txt -u 'https://app.example.test/FUZZ' -e .bak,.old,.zip
```
{% endcode %}

{% code title="Check extensionless and API routes" overflow="wrap" %}
```bash
ffuf -w routes.txt -u 'https://api.example.test/v1/FUZZ' -mc all -fc 404
```
{% endcode %}

{% code title="Use a logged-in session" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -H 'Cookie: session=REPLACE_SESSION' -rate 10
```
{% endcode %}

</details>

<details open>

<summary>Confirmation and Evidence</summary>

{% code title="Establish a nonexistent-path baseline" overflow="wrap" %}
```bash
curl --include 'https://app.example.test/probe-path-7f53-not-found'
```
{% endcode %}

{% code title="Inspect a candidate without following redirects" overflow="wrap" %}
```bash
curl --include 'https://app.example.test/reports/'
```
{% endcode %}

{% code title="Inspect the full redirect chain" overflow="wrap" %}
```bash
curl --location --max-redirs 5 --dump-header headers.txt --output body.html 'https://app.example.test/reports/'
```
{% endcode %}

{% code title="Save structured discovery results" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -ac -o discovery.json -of json
```
{% endcode %}

{% code title="Extract result URL candidates" overflow="wrap" %}
```bash
jq -r '.results[].url' discovery.json
```
{% endcode %}

</details>
