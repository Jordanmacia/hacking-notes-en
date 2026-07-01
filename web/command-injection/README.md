---
description: >-
  OS command injection, blind command injection, time delays, output redirection, OOB detection, and command exfiltration.
icon: terminal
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
# Command Injection

Command Injection notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

OS command injection, blind command injection, time delays, output redirection, OOB detection, and command exfiltration.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

@@proTECT0@@@proTECT1@@@@proTECT2@@@proTECT3@@@proTECT4@@@proTECT5@@@proTECT@@@@proTECT@@@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@@@proTECT@@@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@@proTECT@@proT@proT@proTECT@@proTECT@@proTECT@@@proTECT@@proTECT@@proTECT@proT@proT@proTECT@proT@proT@proTECT@proT@proT@proTECT@proT@proT@proT@proT
