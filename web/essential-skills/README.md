---
description: >-
  Burp Suite workflow, targeted scanning, non-standard data analysis, browser testing, and PortSwigger lab methodology.
icon: suitcase
tags:
  - burp-suite-workflow
  - targeted-scanning
  - non-standard-data-analysis
  - browser-testing
  - and-portswigger-lab-methodology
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
# Essential Skills

Essential Skills notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="analyzing-non-standard-data-structures.md">Analysis of Non-standard Data Structures</a></td></tr><tr><td><a href="fast-detection-with-targeted-scanning.md">Fast Detection with Targeted Scanning</a></td></tr><tr><td><a href="quick-detection-with-a-target-scan.md">Quick Detection with a Target Scan</a></td></tr></tbody></table>
