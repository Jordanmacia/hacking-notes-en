---
description: >-
  Server-side request forgery, blind SSRF, blacklist bypass, whitelist bypass, internal service access, and Shellshock-based exfiltration.
icon: server
tags:
  - server-side-request-forgery
  - blind-ssrf
  - blacklist-bypass
  - whitelist-bypass
  - internal-service-access
  - and-shellshock-based-exfiltration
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
# SSRF Vulnerabilities

SSRF notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="basic-ssrf-against-internal-system.md">Basic SSRF Against an Internal System</a></td></tr><tr><td><a href="basic-ssrf-against-local-server.md">Basic SSRF Against the Local Server</a></td></tr><tr><td><a href="blind-ssrf-exploited-via-shellshock.md">Blind SSRF Exploited via Shellshock</a></td></tr><tr><td><a href="blind-ssrf-with-out-of-band-detection.md">Blind SSRF with Out-of-Band Detection</a></td></tr><tr><td><a href="ssrf-bypass-via-open-redirection.md">SSRF Bypass via Open Redirect</a></td></tr><tr><td><a href="ssrf-with-blacklist-based-filter.md">SSRF with Blacklist-Based Filtering</a></td></tr><tr><td><a href="ssrf-with-whitelist-based-filter.md">SSRF with Whitelist-Based Filtering</a></td></tr></tbody></table>
