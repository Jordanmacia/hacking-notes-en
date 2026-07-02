---
description: >-
  OS command injection, blind command injection, time delays, output redirection, OOB detection, and command exfiltration.
icon: terminal
tags:
  - os-command-injection
  - blind-command-injection
  - time-delays
  - output-redirection
  - oob-detection
  - and-command-exfiltration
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
# Command Injection

Command Injection notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="basic-os-command-injection.md">Basic OS Command Injection</a></td></tr><tr><td><a href="blind-command-injection-with-oob-exfiltration.md">Blind Command Injection with OOB Exfiltration</a></td></tr><tr><td><a href="blind-command-injection-with-oob-interaction.md">Blind Command Injection with OOB Interaction</a></td></tr><tr><td><a href="blind-command-injection-with-time-delay.md">Blind Command Injection with Time Delay</a></td></tr><tr><td><a href="blind-os-command-injection-with-output-redirection.md">Blind OS Command Injection with Output Redirection</a></td></tr></tbody></table>
