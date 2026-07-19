---
description: >-
  CORS misconfiguration, origin reflection, null origin trust, insecure protocols, and cross-origin credential theft.
icon: shuffle
tags:
  - cors-misconfiguration
  - origin-reflection
  - null-origin-trust
  - insecure-protocols
  - and-cross-origin-credential-theft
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
# CORS Misconfiguration

CORS notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="cors-basic-origin-reflection.md">CORS Basic Reflection of Origin</a></td></tr><tr><td><a href="cors-null-origin-trusted.md">CORS Null Origin Trusted</a></td></tr><tr><td><a href="cors-with-trusted-insecure-protocols.md">CORS with Trusted Insecure Protocols</a></td></tr></tbody></table>
