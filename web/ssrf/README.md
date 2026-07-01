---
description: >-
  Server-side request forgery, blind SSRF, blacklist bypass, whitelist bypass, internal service access, and Shellshock-based exfiltration.
icon: server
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
# SSRF

SSRF notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Server-side request forgery, blind SSRF, blacklist bypass, whitelist bypass, internal service access, and Shellshock-based exfiltration.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypass-SSRF-via-redirection-ouverte.md">Bypass SSRF via Redirection Ouverte</a></td></tr><tr><td><a href="SSRF-a-laveugle-avec-detection-out-of-band.md">Blind SSRF with Out-of-Band Detection</a></td></tr><tr><td><a href="SSRF-basique-contre-le-serveur-local.md">Basic SSRF Against the Local Server</a></td></tr><tr><td><a href="SSRF-aveugle-exploite-via-shellshock.md">Blind SSRF Exploited via Shellshock</a></td></tr><tr><td><a href="SSRF-de-base-contre-systeme-interne.md">Basic SSRF Against an Internal System</a></td></tr><tr><td><a href="SSRF-avec-filtre-base-sur-une-blacklist.md">SSRF with Blacklist-Based Filtering</a></td></tr><tr><td><a href="SSRF-avec-filtrage-base-sur-une-liste-blanche.md">SSRF with Whitelist-Based Filtering</a></td></tr></tbody></table>
