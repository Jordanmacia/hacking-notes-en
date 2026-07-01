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

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="contournement-de-filtres-pour-la-prototype-pollution-cote-serveur.md">Server-Side Prototype Pollution Filter Bypass</a></td></tr><tr><td><a href="detection-sans-reflet-de-proprietes-modifiees.md">Detection without Reflection of Modified Properties</a></td></tr><tr><td><a href="dom-XSS-via-un-vecteur-alternatif-de-prototype-pollution.md">DOM XSS via an Alternative Prototype Pollution Vector</a></td></tr><tr><td><a href="escalade-de-privileges-par-prototype-pollution-cote-serveur.md">Privilege Escalation via Server-Side Prototype Pollution</a></td></tr><tr><td><a href="execution-de-code-a-distance-via-pollution-de-prototype-cote-serveur.md">Remote Code Execution via Server-side Prototype Pollution</a></td></tr><tr><td><a href="exfiltration-de-donnees-sensibles-via-la-pollution-de-prototype-cote-serveur.md">Exfiltration of Sensitive Data via Server-side Prototype Pollution</a></td></tr><tr><td><a href="prototype-pollution-cote-client-dans-des-bibliotheques-tierces.md">Client-Side Prototype Pollution in Third-Party Libraries</a></td></tr><tr><td><a href="prototype-pollution-cote-client-via-les-apis-du-navigateur.md">Client-Side Prototype Pollution via Browser APIs</a></td></tr><tr><td><a href="prototype-pollution-cote-client-via-sanitisation-defectueuse.md">Client-Side Prototype Pollution via Flawed Sanitization</a></td></tr><tr><td><a href="XSS-dom-via-prototype-pollution-cote-client.md">DOM XSS via Client-Side Prototype Pollution</a></td></tr></tbody></table>
