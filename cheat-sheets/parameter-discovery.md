---
title: Parameter Discovery
description: >-
  Hidden query and body parameter discovery using marker reflection, differential responses, and content-type-aware probes.
icon: share-nodes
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

# Parameter Discovery

## Parameter Discovery — Cheat Sheet

{% hint style="info" %}
**What is Parameter Discovery?**

Parameter discovery identifies input names an endpoint accepts beyond its visible forms or documentation. A changed response suggests a candidate parameter, but confirmation requires repeated baseline comparisons and a concrete behavior change.
{% endhint %}

<details open>

<summary>Manual Baselines</summary>

{% code title="Capture a parameter-free response" overflow="wrap" %}
```bash
curl --silent --show-error --dump-header baseline.headers --output baseline.body 'https://app.example.test/search'
```
{% endcode %}

{% code title="Add one uniquely identifiable query value" overflow="wrap" %}
```bash
curl --get --data-urlencode 'probe=marker-7f53' 'https://app.example.test/search'
```
{% endcode %}

Dynamic tokens or timestamps can change hashes and lengths without meaningful behavior.

{% code title="Compare two repeat responses" overflow="wrap" %}
```bash
sha256sum baseline.body repeat.body
wc -c baseline.body repeat.body
```
{% endcode %}

Allow headers are hints, not proof of method behavior.

{% code title="Check accepted methods" overflow="wrap" %}
```bash
curl --include --request OPTIONS 'https://app.example.test/search'
```
{% endcode %}

</details>

<details open>

<summary>Name Fuzzing</summary>

{% code title="Match a reflected marker" overflow="wrap" %}
```bash
ffuf -w params.txt -u 'https://app.example.test/search?FUZZ=marker-7f53' -mr 'marker-7f53'
```
{% endcode %}

{% code title="Filter a stable query baseline" overflow="wrap" %}
```bash
ffuf -w params.txt -u 'https://app.example.test/search?FUZZ=marker-7f53' -mc all -fs 1420
```
{% endcode %}

{% code title="Discover form-body keys" overflow="wrap" %}
```bash
ffuf -w params.txt -u 'https://app.example.test/search' -X POST -H 'Content-Type: application/x-www-form-urlencoded' -d 'FUZZ=marker-7f53' -ac
```
{% endcode %}

{% code title="Discover JSON-body keys" overflow="wrap" %}
```bash
ffuf -w params.txt -u 'https://api.example.test/search' -X POST -H 'Content-Type: application/json' -d '{"FUZZ":"marker-7f53"}' -mc all
```
{% endcode %}

{% code title="Keep an existing parameter while probing" overflow="wrap" %}
```bash
ffuf -w params.txt -u 'https://app.example.test/search?q=notebook&FUZZ=marker-7f53' -ac
```
{% endcode %}

</details>

<details open>

<summary>Behavior Confirmation</summary>

{% code title="Check duplicate-key precedence" overflow="wrap" %}
```bash
curl --get --data-urlencode 'sort=name' --data-urlencode 'sort=date' 'https://app.example.test/search'
```
{% endcode %}

Compare with an integer limit; validation errors can identify a recognized field.

{% code title="Check an unexpected JSON type" overflow="wrap" %}
```bash
curl --include 'https://api.example.test/search' -H 'Content-Type: application/json' --data '{"limit":"probe"}'
```
{% endcode %}

Read the profile again and compare stored values rather than assuming a successful status means acceptance.

{% code title="Check whether a discovered field persists" overflow="wrap" %}
```http
PATCH /api/profile HTTP/1.1
Host: app.example.test
Content-Type: application/json
Cookie: session=REPLACE_SESSION

{"displayName":"marker-7f53"}
```
{% endcode %}

{% code title="Record the parameter contract" overflow="wrap" %}
```text
Endpoint and method
Parameter location and exact spelling
Expected data type
Baseline response
Observed effect
Required account or application state
```
{% endcode %}

</details>
