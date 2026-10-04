---
title: Secrets in Code
description: >-
  Finding secrets accidentally committed in source code, configuration, builds, and history.
icon: map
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

# Secrets in Code

## Secrets in Code — Cheat Sheet

{% hint style="info" %}
**What are Secrets in Code?**

Secrets in code are credentials stored in source files, configuration or commit history. Finding them requires examining both present files and earlier revisions; a pattern match is only a candidate until its purpose and validity are established.
{% endhint %}

Pattern matches identify candidates, not confirmed credentials. The first searches return filenames; scanner reports redact matched values so findings can be triaged by location.

<details open>

<summary>Candidate Files</summary>

{% code title="Find common credential-bearing filenames, including ignored files" overflow="wrap" %}
```bash
rg --files --hidden --no-ignore -g '!.git/**' -g '.env*' -g '*.pem' -g '*credentials*'
```
{% endcode %}

{% code title="Return filenames with credential assignments" overflow="wrap" %}
```bash
rg -l --hidden -g '!.git/**' '(?i)(api[_-]?key|client[_-]?secret|password)\s*[:=]' .
```
{% endcode %}

{% code title="Find private key headers without printing key values" overflow="wrap" %}
```bash
rg -l --hidden -g '!.git/**' 'BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY' .
```
{% endcode %}

{% code title="Locate AWS-style access-key identifiers" overflow="wrap" %}
```bash
rg -l --hidden -g '!.git/**' '\b(AKIA|ASIA)[A-Z0-9]{16}\b' .
```
{% endcode %}

</details>

<details open>

<summary>Commit History</summary>

{% code title="Inspect recent changed filenames" overflow="wrap" %}
```bash
git log --all --name-status --oneline -n 30
```
{% endcode %}

{% code title="Find commits mentioning credential field changes" overflow="wrap" %}
```bash
git log --all -G 'client_secret|api_key|password' --format='%h %s' --name-only
```
{% endcode %}

{% code title="Identify tracked sensitive configuration files" overflow="wrap" %}
```bash
git ls-files '*.env' '.env*' '*.pem' '*credentials*'
```
{% endcode %}

</details>

<details open>

<summary>Redacted Scanner Reports</summary>

{% code title="Scan history with redacted Gitleaks output" overflow="wrap" %}
```bash
gitleaks git . --redact --report-format json --report-path gitleaks-history.json
```
{% endcode %}

{% code title="Scan current files with redacted Gitleaks output" overflow="wrap" %}
```bash
gitleaks dir . --redact --report-format json --report-path gitleaks-files.json
```
{% endcode %}

{% code title="Display finding locations without secret values" overflow="wrap" %}
```bash
jq '.[] | {RuleID,File,StartLine,Commit}' gitleaks-history.json
```
{% endcode %}

</details>
