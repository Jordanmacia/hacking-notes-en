---
title: Bash One-Liners
description: >-
  Shell patterns for reliable pipelines, null-delimited file handling, HTTP checks, inventory, and repeatable evidence collection.
icon: terminal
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

# Bash One-Liners

## Bash One-Liners — Cheat Sheet

{% hint style="info" %}
**What are Bash One-Liners?**

Bash combines shell expansion, pipelines, and redirection to automate small tasks. Quoting variables, preserving exit status, and using null delimiters prevent filenames or input data from changing command behavior.
{% endhint %}

<details open>

<summary>Reliable Shell Operations</summary>

{% code title="Catch failed pipeline stages" overflow="wrap" %}
```bash
set -o pipefail
curl --fail --silent --show-error 'https://app.example.test/health' | tee health.json
```
{% endcode %}

{% code title="Process lines without stripping backslashes" overflow="wrap" %}
```bash
while IFS= read -r endpoint; do printf '%s\n' "$endpoint"; done < endpoints.txt
```
{% endcode %}

{% code title="Handle filenames with spaces and newlines" overflow="wrap" %}
```bash
find ./evidence -type f -print0 | while IFS= read -r -d '' file; do sha256sum -- "$file"; done
```
{% endcode %}

{% code title="Check a tool is available" overflow="wrap" %}
```bash
command -v curl >/dev/null 2>&1 || printf '%s\n' 'curl is missing'
```
{% endcode %}

{% code title="Create a restrictive output directory" overflow="wrap" %}
```bash
umask 077
mkdir -p ./evidence
```
{% endcode %}

</details>

<details open>

<summary>HTTP and Encoding</summary>

{% code title="Inspect response headers" overflow="wrap" %}
```bash
curl --silent --show-error --dump-header - --output /dev/null 'https://app.example.test/'
```
{% endcode %}

{% code title="Show status and elapsed time" overflow="wrap" %}
```bash
curl --silent --show-error --output /dev/null --write-out '%{http_code} %{time_total}\n' 'https://app.example.test/health'
```
{% endcode %}

{% code title="Encode a query value correctly" overflow="wrap" %}
```bash
curl --get --data-urlencode 'q=notebook & pen' 'https://app.example.test/search'
```
{% endcode %}

{% code title="Encode and decode a marker" overflow="wrap" %}
```bash
printf '%s' 'probe-marker' | base64
printf '%s' 'cHJvYmUtbWFya2Vy' | base64 --decode
```
{% endcode %}

{% code title="Filter JSON with jq" overflow="wrap" %}
```bash
jq -r '.items[] | [.id, .name] | @tsv' response.json
```
{% endcode %}

</details>

<details open>

<summary>Inventory and Evidence</summary>

{% code title="List local listening TCP sockets" overflow="wrap" %}
```bash
ss -lnt
```
{% endcode %}

{% code title="Inspect addresses and routes" overflow="wrap" %}
```bash
ip -brief address
ip route
```
{% endcode %}

{% code title="Count distinct log values" overflow="wrap" %}
```bash
sort events.txt | uniq -c | sort -nr
```
{% endcode %}

{% code title="Search literal text recursively" overflow="wrap" %}
```bash
rg --fixed-strings --line-number 'probe-marker' ./evidence
```
{% endcode %}

GNU utilities are assumed for -z and --decode examples.

{% code title="Build a file integrity manifest" overflow="wrap" %}
```bash
find ./evidence -type f -print0 | sort -z | xargs -0 sha256sum
```
{% endcode %}

{% code title="Generate an unambiguous timestamp" overflow="wrap" %}
```bash
date -u '+%Y-%m-%dT%H:%M:%SZ'
```
{% endcode %}

</details>
