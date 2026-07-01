---
description: >-
  Burp Suite workflow, targeted scanning, non-standard data analysis, browser testing, and PortSwigger lab methodology.
icon: suitcase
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
# Essential Skills

Essential Skills notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Burp Suite workflow, targeted scanning, non-standard data analysis, browser testing, and PortSwigger lab methodology.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="analyse-de-structures-de-donnees-non-standard.md">Analysis of Non-standard Data Structures</a></td></tr><tr><td><a href="analysis-of-non-standard-data-structures.md">Analysis of Non Standard Data Structures</a></td></tr><tr><td><a href="detection-rapide-avec-un-scan-cible.md">Quick Detection with a Target Scan</a></td></tr><tr><td><a href="fast-detection-with-targeted-scanning.md">Fast Detection with Targeted Scanning</a></td></tr></tbody></table>
