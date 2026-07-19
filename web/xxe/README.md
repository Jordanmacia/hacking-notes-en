---
description: >-
  XML external entity injection, file read, SSRF via XXE, blind XXE, OOB exfiltration, local DTD reuse, and XInclude.
icon: file-code
tags:
  - xml-external-entity-injection
  - file-read
  - ssrf-via-xxe
  - blind-xxe
  - oob-exfiltration
  - local-dtd-reuse
  - and-xinclude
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
# XXE Vulnerabilities

XXE notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="blind-xxe-exfiltration-via-external-dtd.md">Blind XXE Exfiltration via External DTD</a></td></tr><tr><td><a href="blind-xxe-with-out-of-band-parameter-entities.md">Blind XXE with Out-of-Band XML Parameter Entities</a></td></tr><tr><td><a href="file-reading-with-xinclude.md">File Reading with XInclude</a></td></tr><tr><td><a href="blind-xxe-data-exfiltration-via-error-messages.md">XXE Blind Data Filtering via Error Messages</a></td></tr><tr><td><a href="blind-xxe-with-out-of-band-interaction.md">XXE Blind with Interaction Out of Band</a></td></tr><tr><td><a href="xxe-file-read-via-external-entities.md">XXE File Read via External Entities</a></td></tr><tr><td><a href="xxe-reusing-local-dtd-to-extract-data.md">XXE Reusing a Local DTD to Extract Data</a></td></tr><tr><td><a href="xxe-to-perform-ssrf-attacks.md">XXE to Perform SSRF Attacks</a></td></tr><tr><td><a href="xxe-via-malicious-image-upload.md">XXE via Malicious Image Upload</a></td></tr></tbody></table>
