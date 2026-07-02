---
description: >-
  Clickjacking, UI redressing, iframe abuse, CSRF-assisted attacks, prefilled forms, and anti-frame bypass.
icon: arrow-pointer
tags:
  - clickjacking
  - ui-redressing
  - iframe-abuse
  - csrf-assisted-attacks
  - prefilled-forms
  - and-anti-frame-bypass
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
# Clickjacking

Clickjacking notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="basic-clickjacking-with-csrf-protection.md">Basic Clickjacking with CSRF Protection</a></td></tr><tr><td><a href="clickjacking-to-trigger-dom-xss.md">Clickjacking to Trigger DOM XSS</a></td></tr><tr><td><a href="clickjacking-with-frame-buster-script.md">Clickjacking with Anti Frame Script</a></td></tr><tr><td><a href="clickjacking-with-prefilled-form-inputs.md">Clickjacking with Prefilled Form Fields via URL Parameter</a></td></tr><tr><td><a href="multistep-clickjacking.md">Multi-Step Clickjacking</a></td></tr></tbody></table>
