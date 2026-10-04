---
title: ffuf
description: >-
  HTTP fuzzing patterns for paths, parameters, virtual hosts, response filters, and JSON result exports.
icon: folder-open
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

# ffuf

## ffuf — Cheat Sheet

{% hint style="info" %}
**What is ffuf?**

ffuf sends HTTP requests with wordlist values substituted at named insertion points. Matching and filtering separate interesting responses from redirects, wildcard pages, and other repeated noise.
{% endhint %}

<details open>

<summary>Insertion Points</summary>

{% code title="Discover URL paths" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ'
```
{% endcode %}

{% code title="Try common file extensions" overflow="wrap" %}
```bash
ffuf -w names.txt -u 'https://app.example.test/FUZZ' -e .json,.txt,.bak
```
{% endcode %}

{% code title="Discover parameter names" overflow="wrap" %}
```bash
ffuf -w parameters.txt -u 'https://app.example.test/search?FUZZ=probe'
```
{% endcode %}

{% code title="Fuzz a single parameter value" overflow="wrap" %}
```bash
ffuf -w items.txt -u 'https://app.example.test/catalog?item=FUZZ'
```
{% endcode %}

{% code title="Fuzz a JSON property" overflow="wrap" %}
```bash
ffuf -w roles.txt -u 'https://api.example.test/profile' -X POST -H 'Content-Type: application/json' -d '{"role":"FUZZ"}'
```
{% endcode %}

</details>

<details open>

<summary>Headers and Multiple Lists</summary>

The IP selects the server; the Host header selects its virtual host.

{% code title="Enumerate virtual hosts" overflow="wrap" %}
```bash
ffuf -w hosts.txt -u 'http://192.0.2.20/' -H 'Host: FUZZ.example.test'
```
{% endcode %}

{% code title="Add a session cookie" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -H 'Cookie: session=REPLACE_SESSION'
```
{% endcode %}

Put FUZZ in the saved request at the value to replace.

{% code title="Load a captured request" overflow="wrap" %}
```bash
ffuf -request requests/search.txt -request-proto https -w terms.txt
```
{% endcode %}

{% code title="Pair corresponding list entries" overflow="wrap" %}
```bash
ffuf -w users.txt:USER -w ids.txt:ID -mode pitchfork -u 'https://app.example.test/USER/items/ID'
```
{% endcode %}

{% code title="Try all pair combinations" overflow="wrap" %}
```bash
ffuf -w areas.txt:AREA -w files.txt:FILE -mode clusterbomb -u 'https://app.example.test/AREA/FILE'
```
{% endcode %}

</details>

<details open>

<summary>Noise Control and Results</summary>

{% code title="Calibrate wildcard responses" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -ac
```
{% endcode %}

{% code title="Match all status codes except one response size" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -mc all -fs 1420
```
{% endcode %}

{% code title="Filter known template text" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -fr 'Page does not exist'
```
{% endcode %}

{% code title="Bound request rate and duration" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -rate 15 -t 5 -maxtime 120
```
{% endcode %}

{% code title="Export machine-readable results" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -o findings.json -of json
```
{% endcode %}

{% code title="Inspect traffic in Burp" overflow="wrap" %}
```bash
ffuf -w paths.txt -u 'https://app.example.test/FUZZ' -x 'http://127.0.0.1:8080'
```
{% endcode %}

</details>
