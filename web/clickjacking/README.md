---
description: >-
  Clickjacking, UI redressing, iframe abuse, CSRF-assisted attacks, prefilled forms, and anti-frame bypass.
icon: arrow-pointer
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
# Clickjacking

Clickjacking notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Clickjacking, UI redressing, iframe abuse, CSRF-assisted attacks, prefilled forms, and anti-frame bypass.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="clickjacking-basique-avec-protection-CSRF.md">Basic Clickjacking with CSRF Protection</a></td></tr><tr><td><a href="clickjacking-champs-de-formulaire-preremplis-via-parametre-durl.md">Clickjacking with Prefilled Form Fields via URL Parameter</a></td></tr><tr><td><a href="clickjacking-en-plusieurs-etapes.md">Multi-Step Clickjacking</a></td></tr><tr><td><a href="clickjacking-avec-script-anti-frame.md">Clickjacking with Anti Frame Script</a></td></tr><tr><td><a href="exploitation-clickjacking-pour-declencher-une-XSS-dom.md">Clickjacking to Trigger DOM XSS</a></td></tr></tbody></table>
