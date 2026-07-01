---
description: >-
  Cross-site scripting, reflected XSS, stored XSS, DOM XSS, CSP bypass, AngularJS sandbox escape, cookie theft, and credential capture.
icon: code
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
# XSS

XSS notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Cross-site scripting, reflected XSS, stored XSS, DOM XSS, CSP bypass, AngularJS sandbox escape, cookie theft, and credential capture.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table>PROTECT1@proTECT<tr>PROTECT3@PROTECT3</th>@PROTECT5@@PROTECT3@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@@PROTECT@@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROTECT@PROT@PROTECT@PROTECT@PROT@PROTECT@PROTECT@PROT@PROTECT@PROTECT@PROTECT@PROT@PROTECT@PROT@PROT@PROTECT@PROTECT
