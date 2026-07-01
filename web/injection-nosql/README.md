---
description: >-
  NoSQL injection, MongoDB operator injection, authentication bypass, hidden field extraction, and data exfiltration.
icon: database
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
    visible: true
  actions:
    visible: true
---
# NoSQL Injection

NoSQL Injection notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

NoSQL injection, MongoDB operator injection, authentication bypass, hidden field extraction, and data exfiltration.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypass-de-lauthentification-via-injection-doperateurs-nosql.md">Bypass Authentication via Injection NoSQL Controllers</a></td></tr><tr><td><a href="detection-dune-injection-nosql.md">Detection of NoSQL Injection</a></td></tr><tr><td><a href="extraction-de-champs-inconnus-avec-des-operateurs-nosql.md">Extraction of Unknown Fields with NoSQL Operators</a></td></tr><tr><td><a href="extraction-de-donnees-via-une-injection-nosql.md">Data Extraction via NoSQL Injection</a></td></tr></tbody></table>
