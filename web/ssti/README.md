---
description: >-
  Server-side template injection, sandbox escape, template engine detection, documented exploits, custom payloads, and RCE.
icon: brackets-curly
tags:
  - server-side-template-injection
  - sandbox-escape
  - template-engine-detection
  - documented-exploits
  - custom-payloads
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
# SSTI Vulnerabilities

SSTI notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="basic-ruby-server-side-template-injection.md">Basic Ruby Server-Side Template Injection</a></td></tr><tr><td><a href="basic-ssti-in-a-python-code-context.md">Basic SSTI in a Python Code Context</a></td></tr><tr><td><a href="ssti-in-sandboxed-environment.md">SSTI in a Sandbox Environment</a></td></tr><tr><td><a href="ssti-in-an-unknown-language-with-a-documented-node-js-exploit.md">SSTI in an Unknown Language with a Documented Node.js Exploit</a></td></tr><tr><td><a href="ssti-information-disclosure-via-python-user-objects.md">SSTI Information Disclosure via Python User Objects</a></td></tr><tr><td><a href="ssti-using-java-template-engine-documentation.md">SSTI Using Java Template Engine Documentation</a></td></tr><tr><td><a href="ssti-with-custom-exploit.md">SSTI with a Custom Exploit</a></td></tr></tbody></table>
