---
description: >-
  NoSQL injection, MongoDB operator injection, authentication bypass, hidden field extraction, and data exfiltration.
icon: database
tags:
  - nosql-injection
  - mongodb-operator-injection
  - authentication-bypass
  - hidden-field-extraction
  - and-data-exfiltration
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: false
  actions:
    visible: true
---
# NoSQL Injection

NoSQL Injection notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="authentication-bypass-via-nosql-operator-injection.md">Bypass Authentication via Injection NoSQL Controllers</a></td></tr><tr><td><a href="data-extraction-via-nosql-injection.md">Data Extraction via NoSQL Injection</a></td></tr><tr><td><a href="detection-of-nosql-injection.md">Detection of NoSQL Injection</a></td></tr><tr><td><a href="extraction-of-unknown-fields-with-nosql-operators.md">Extraction of Unknown Fields with NoSQL Operators</a></td></tr></tbody></table>
