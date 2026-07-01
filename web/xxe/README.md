---
description: >-
  XML external entity injection, file read, SSRF via XXE, blind XXE, OOB exfiltration, local DTD reuse, and XInclude.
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
    visible: true
  actions:
    visible: true
---
# XXE

XXE notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

XML external entity injection, file read, SSRF via XXE, blind XXE, OOB exfiltration, local DTD reuse, and XInclude.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="xinclude-lecture-de-fichiers.md">File Reading with XInclude</a></td></tr><tr><td><a href="xxe-aveugle-entites-de-parametres-xml-oob.md">Blind XXE with Out-of-Band XML Parameter Entities</a></td></tr><tr><td><a href="xxe-aveugle-exfiltration-via-dtd-externe.md">XXE Aveugle Exfiltration via DTD Externe</a></td></tr><tr><td><a href="xxe-aveugle-filtrage-de-donnees-via-messages-derreur.md">XXE Blind Data Filtering via Error Messages</a></td></tr><tr><td><a href="xxe-aveugle-avec-interaction-out-of-band.md">XXE Blind with Interaction Out of Band</a></td></tr><tr><td><a href="xxe-reutilisation-dune-dtd-locale-pour-extraire-des-donnees.md">XXE Reusing a Local DTD to Extract Data</a></td></tr><tr><td><a href="xxe-pour-lire-des-fichiers-avec-des-entites-externes.md">XXE to Play Files with External Entries</a></td></tr><tr><td><a href="xxe-pour-realiser-des-attaques-ssrf.md">XXE to Achieve SSRF Attacks</a></td></tr><tr><td><a href="xxe-via-televersement-dimage-malveillante.md">XXE via Malicious Image Upload</a></td></tr></tbody></table>
