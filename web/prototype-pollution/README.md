---
description: >-
  Prototype pollution, client-side DOM XSS, server-side prototype pollution, filter bypass, privilege escalation, and RCE.
icon: code-branch
tags:
  - prototype-pollution
  - client-side-dom-xss
  - server-side-prototype-pollution
  - filter-bypass
  - privilege-escalation
  - and-rce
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
# Prototype Pollution

Prototype Pollution notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypassing-filters-for-server-side-prototype-pollution.md">Bypassing Filters for Server-Side Prototype Pollution</a></td></tr><tr><td><a href="client-side-prototype-pollution-in-third-party-libraries.md">Client-Side Prototype Pollution in Third-Party Libraries</a></td></tr><tr><td><a href="client-side-prototype-pollution-via-browser-apis.md">Client-Side Prototype Pollution via Browser APIs</a></td></tr><tr><td><a href="client-side-prototype-pollution-via-flawed-sanitization.md">Client-Side Prototype Pollution via Flawed Sanitization</a></td></tr><tr><td><a href="detection-without-reflection-of-modified-properties.md">Detection without Reflection of Modified Properties</a></td></tr><tr><td><a href="dom-xss-via-alternative-prototype-pollution-vector.md">DOM XSS via an Alternative Prototype Pollution Vector</a></td></tr><tr><td><a href="dom-xss-via-client-side-prototype-pollution.md">DOM XSS via Client-Side Prototype Pollution</a></td></tr><tr><td><a href="exfiltration-of-sensitive-data-via-server-side-prototype-pollution.md">Exfiltration of Sensitive Data via Server Side Prototype Pollution</a></td></tr><tr><td><a href="privilege-escalation-via-server-side-prototype-pollution.md">Privilege Escalation via Server-Side Prototype Pollution</a></td></tr><tr><td><a href="reflection-free-detection-of-changed-properties.md">Reflection-Free Detection of Changed Properties</a></td></tr><tr><td><a href="remote-code-execution-via-server-side-prototype-pollution.md">Remote Code Execution via Server Side Prototype Pollution</a></td></tr><tr><td><a href="server-side-prototype-pollution-filter-bypass.md">Server-Side Prototype Pollution Filter Bypass</a></td></tr></tbody></table>
