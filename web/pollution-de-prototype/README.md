---
description: >-
  Prototype pollution, client-side DOM XSS, server-side prototype pollution, filter bypass, privilege escalation, and RCE.
icon: code-branch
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
# Prototype Pollution

Prototype Pollution notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Prototype pollution, client-side DOM XSS, server-side prototype pollution, filter bypass, privilege escalation, and RCE.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypassing-filters-for-server-side-pollution-prototype.md">Bypassing Filters for Server Side Pollution Prototype</a></td></tr><tr><td><a href="client-side-pollution-prototype-via-browser-apis.md">Client Side Pollution Prototype via Browser Apis</a></td></tr><tr><td><a href="customer-side-pollution-prototype-via-defective-sanitation.md">Customer Side Pollution Prototype via Defective Sanitation</a></td></tr><tr><td><a href="dom-xss-via-an-alternative-prototype-pollution-vector.md">DOM XSS via an Alternative Prototype Pollution Vector</a></td></tr><tr><td><a href="exfiltration-of-sensitive-data-via-server-side-prototype-pollution.md">Exfiltration of Sensitive Data via Server Side Prototype Pollution</a></td></tr><tr><td><a href="privilege-escalation-by-server-side-pollution-prototype.md">Privilege Escalation by Server Side Pollution Prototype</a></td></tr><tr><td><a href="prototype-client-side-pollution-in-third-party-libraries.md">Prototype Client Side Pollution in Third Party Libraries</a></td></tr><tr><td><a href="reflection-free-detection-of-changed-properties.md">Reflection Free Detection of Changed Properties</a></td></tr><tr><td><a href="remote-code-execution-via-server-side-prototype-pollution.md">Remote Code Execution via Server Side Prototype Pollution</a></td></tr><tr><td><a href="xss-dom-via-client-side-pollution-prototype.md">XSS DOM via Client Side Pollution Prototype</a></td></tr></tbody></table>
