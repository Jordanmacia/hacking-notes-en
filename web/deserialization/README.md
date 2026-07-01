---
description: >-
  Insecure deserialization, serialized object tampering, gadget chains, PHAR, Java, PHP, Ruby, and object injection.
icon: box-open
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
# Deserialization

Deserialization notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Insecure deserialization, serialized object tampering, gadget chains, PHAR, Java, PHP, Ruby, and object injection.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

@@proTECT0@@proTECT1@arTECT@@proTECT2@@proTECT3@@proTECT4@@proTECT5@@proTECT@@proTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ort@ortECT@ort@ortECT@ort@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ort@ortECT@ortECT
