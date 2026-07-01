---
description: >-
  Host header attacks, password reset poisoning, routing-based SSRF, cache poisoning, and ambiguous request handling.
icon: globe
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
# Host Header Attacks

Host Header Attacks notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Host header attacks, password reset poisoning, routing-based SSRF, cache poisoning, and ambiguous request handling.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

@@proTECT0@@proTECT1@proTECT@@proTECT2@@proTECT3@@proTECT4@@@proTECT5@@proTECT@@proTECT@wwwproTECT@orTECT@proTECT@proTECT@proTECT@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@proTECT@proTECT@proTECT@proTECT@proTECT@proTECT@proTECT@proTECT@proTECT@proTECT@proTECT@proT@proT@proTECT@proT@proTECT@proT@proT@proTECT@proT@proT@proTECT@proT@proT@proTECT@proT@proTECT@proT@proT@proTECT@proT@proT@proTECT@proTEC
