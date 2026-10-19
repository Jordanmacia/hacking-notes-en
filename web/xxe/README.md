---
title: "PortSwigger XXE Labs: File Reads, SSRF and Blind Exfiltration"
description: >-
  XML external entity injection, file read, SSRF via XXE, blind XXE, OOB
  exfiltration, local DTD reuse, and XInclude.
icon: file-code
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
  anchors:
    visible: true
tags:
  - xml-external-entity-injection
  - file-read
  - ssrf-via-xxe
  - blind-xxe
  - oob-exfiltration
  - local-dtd-reuse
  - and-xinclude
---

# PortSwigger XXE Labs: File Reads, SSRF and Blind Exfiltration

XXE notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>Blind XXE Exfiltration via External DTD</h4></td><td>Blind XXE Exfiltration via External DTD notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="blind-xxe-exfiltration-via-external-dtd.md">blind-xxe-exfiltration-via-external-dtd.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>Blind XXE with Out-of-Band XML Parameter Entities</h4></td><td>Blind XXE with Out-of-Band XML Parameter Entities notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="blind-xxe-with-out-of-band-parameter-entities.md">blind-xxe-with-out-of-band-parameter-entities.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>File Reading with XInclude</h4></td><td>File Reading with XInclude notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="file-reading-with-xinclude.md">file-reading-with-xinclude.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>XXE Blind Data Filtering via Error Messages</h4></td><td>XXE Blind Data Filtering via Error Messages notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="blind-xxe-data-exfiltration-via-error-messages.md">blind-xxe-data-exfiltration-via-error-messages.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>XXE Blind with Interaction Out of Band</h4></td><td>XXE Blind with Interaction Out of Band notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="blind-xxe-with-out-of-band-interaction.md">blind-xxe-with-out-of-band-interaction.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>XXE File Read via External Entities</h4></td><td>XXE File Read via External Entities notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="xxe-file-read-via-external-entities.md">xxe-file-read-via-external-entities.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>XXE Reusing a Local DTD to Extract Data</h4></td><td>XXE Reusing a Local DTD to Extract Data notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="xxe-reusing-local-dtd-to-extract-data.md">xxe-reusing-local-dtd-to-extract-data.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>XXE to Perform SSRF Attacks</h4></td><td>XXE to Perform SSRF Attacks notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="xxe-to-perform-ssrf-attacks.md">xxe-to-perform-ssrf-attacks.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$warning;">:file-code:</i></h3></td><td><h4>XXE via Malicious Image Upload</h4></td><td>XXE via Malicious Image Upload notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="xxe-via-malicious-image-upload.md">xxe-via-malicious-image-upload.md</a></td></tr></tbody></table>
