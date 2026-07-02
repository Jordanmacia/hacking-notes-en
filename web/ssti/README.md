---
description: >-
  Server-side template injection, sandbox escape, template engine detection, documented exploits, custom payloads, and RCE.
icon: brackets-curly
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
# SSTI

SSTI notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Server-side template injection, sandbox escape, template engine detection, documented exploits, custom payloads, and RCE.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

@@proTECT0@@@@proTECT1@@@@@@proTECT2@@@@@proTECT3@@@@@proTECT4@@@@@@@proTECT5@@@@@@proTECT6@@@@@proTECT7@@@@@@proTECT8@@@@@@proTECT9@@@@@proTECT9@@@@proTECT11@@@@proTECT11@@@@proTECT12@@@@proTECT13@@@@@@proTECT14@@@@@proTECT15@@@@proTECT16@@@proTECT11@@@proTECT11@@@@@proTECT@@@@@proTECT@@@@@proTECT@@@@@proTECT21@@@proTECT21@proT@proT@@proTECT -proTECT

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="basic-ruby-server-side-template-injection.md">Basic Ruby Server-Side Template Injection</a></td></tr><tr><td><a href="basic-ssti-in-a-python-code-context.md">Basic SSTI in a Python Code Context</a></td></tr><tr><td><a href="ssti-in-sandboxed-environment.md">SSTI in a Sandbox Environment</a></td></tr><tr><td><a href="ssti-in-an-unknown-language-with-a-documented-node-js-exploit.md">SSTI in an Unknown Language with a Documented Node.js Exploit</a></td></tr><tr><td><a href="ssti-information-disclosure-via-python-user-objects.md">SSTI Information Disclosure via Python User Objects</a></td></tr><tr><td><a href="ssti-using-java-template-engine-documentation.md">SSTI Using Java Template Engine Documentation</a></td></tr><tr><td><a href="ssti-with-custom-exploit.md">SSTI with a Custom Exploit</a></td></tr></tbody></table>
