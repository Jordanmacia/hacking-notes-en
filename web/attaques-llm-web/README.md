---
description: >-
  Prompt injection, insecure LLM tool use, excessive agency, output handling flaws, and LLM API exploitation.
icon: brain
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
# LLM Web Attacks

LLM Web Attacks notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Prompt injection, insecure LLM tool use, excessive agency, output handling flaws, and LLM API exploitation.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="exploitation-by-dangerous-management-of-exits-in-llm.md">Exploitation by Dangerous Management of Exits in Llm</a></td></tr><tr><td><a href="exploitation-of-llm-apis-with-excessive-agency.md">Exploitation of Llm Apis with Excessive Agency</a></td></tr><tr><td><a href="exploitation-of-vulnerabilities-in-llm-apis.md">Exploitation of Vulnerabilities in Llm Apis</a></td></tr><tr><td><a href="indirect-prompt-injection.md">Indirect Prompt Injection</a></td></tr></tbody></table>
