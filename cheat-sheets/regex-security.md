---
title: "Security Regex Cheat Sheet: Secret Detection and ReDoS Checks"
description: >-
  Security regex patterns for secrets, API keys, URLs and source files, including validation pitfalls, ReDoS checks and grep or ripgrep searches.
icon: asterisk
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

# Security Regex

## Security Regex — Cheat Sheet

{% hint style="info" %}
**What is Security Regex?**

Regular expressions describe text patterns, but syntax and performance vary between engines. Extraction patterns are useful for triage; they do not establish that an address, URL, or security-sensitive input is valid.
{% endhint %}

<details open>

<summary>Secret &amp; Key Detection</summary>

{% code title="git history, .env, JS bundles" overflow="wrap" %}
```text
AKIA[0-9A-Z]{16}
```
{% endcode %}

{% code title="config files" overflow="wrap" %}
```text
(?i)aws(.{0,20})?(secret|sk)(.{0,20})?['\"][0-9a-zA-Z/+]{40}['\"]
```
{% endcode %}

{% code title="localStorage, Authorization headers, URLs" overflow="wrap" %}
```text
eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+
```
{% endcode %}

{% code title="repos, backups, /.ssh" overflow="wrap" %}
```text
-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----
```
{% endcode %}

{% code title="client-side JS" overflow="wrap" %}
```text
AIza[0-9A-Za-z_-]{35}
```
{% endcode %}

{% code title="source, CI logs" overflow="wrap" %}
```text
xox[baprs]-[0-9A-Za-z-]{10,48}
```
{% endcode %}

{% code title="commits, Actions logs" overflow="wrap" %}
```text
gh[pousr]_[0-9A-Za-z]{36,}
```
{% endcode %}

</details>

<details open>

<summary>Extracting from JS &amp; Source</summary>

{% code title="linkfinder-style recon" overflow="wrap" %}
```text
https?://[^\s\"'<>)]+
```
{% endcode %}

{% code title="endpoint enumeration" overflow="wrap" %}
```text
[\"'](\/[a-zA-Z0-9_?&=\/.-]+)[\"']
```
{% endcode %}

{% code title="pages, docs, metadata" overflow="wrap" %}
```text
[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}
```
{% endcode %}

{% code title="cloud recon" overflow="wrap" %}
```text
[a-z0-9.-]+\.s3(?:[.-][a-z0-9-]+)?\.amazonaws\.com
```
{% endcode %}

{% code title="internal-host discovery" overflow="wrap" %}
```text
(?:\b25[0-5]|\b2[0-4][0-9]|\b1?[0-9]?[0-9])(?:\.(?:25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])){3}
```
{% endcode %}

</details>

<details open>

<summary>Validation Patterns &amp; Their Bypasses</summary>

{% code title="the fix, not a bypass" overflow="wrap" %}
```text
^[a-zA-Z0-9_]+$
```
{% endcode %}

{% code title="multiline anchor bypass" overflow="wrap" %}
```text
validvalue%0a<script>alert(1)</script>
```
{% endcode %}

{% code title="blocklist evasion" overflow="wrap" %}
```html
<ScRiPt>
```
{% endcode %}

{% code title="scheme-filter bypass" overflow="wrap" %}
```text
java\u0000script:
```
{% endcode %}

</details>

<details open>

<summary>ReDoS — Catastrophic Backtracking</summary>

{% code title="nested quantifiers" overflow="wrap" %}
```text
^(a+)+$
```
{% endcode %}

{% code title="avoid (X+)* / (X*)*" overflow="wrap" %}
```text
^(\d+)*$
```
{% endcode %}

{% code title="test inputs of 30-50k chars" overflow="wrap" %}
```text
^(.*a){25}$
```
{% endcode %}

{% code title="send against a suspected evil regex" overflow="wrap" %}
```text
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa!
```
{% endcode %}

</details>

<details open>

<summary>grep / ripgrep Recon Recipes</summary>

{% code title="source review" overflow="wrap" %}
```bash
rg -i --no-heading -o '(api[_-]?key|secret|token|passwd|password)\s*[=:]\s*[\x27\"][^\x27\"]+' .
```
{% endcode %}

{% code title="fast triage" overflow="wrap" %}
```bash
rg -o 'AKIA[0-9A-Z]{16}' -g '!node_modules' .
```
{% endcode %}

{% code title="post-build recon" overflow="wrap" %}
```bash
grep -rEho 'https?://[^\"]+' dist/ | sort -u
```
{% endcode %}

{% code title="history is forever" overflow="wrap" %}
```bash
git log -p | rg -i 'BEGIN .*PRIVATE KEY|AKIA[0-9A-Z]{16}'
```
{% endcode %}

</details>
