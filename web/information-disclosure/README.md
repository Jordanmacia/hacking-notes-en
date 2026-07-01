---
description: >-
  Information disclosure, verbose errors, debug pages, backup files, exposed source code, and version control leaks.
icon: eye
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
# Information Disclosure

Information Disclosure notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Information disclosure, verbose errors, debug pages, backup files, exposed source code, and version control leaks.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="contournement-de-lauthentification-par-divulgation-dinformations.md">Authentication Bypass via Information Disclosure</a></td></tr><tr><td><a href="divulgation-dinformations-dans-les-messages-derreur.md">Information Disclosure in Error Messages</a></td></tr><tr><td><a href="divulgation-dinformations-sur-une-page-de-debogage.md">Information Disclosure on a Debug Page</a></td></tr><tr><td><a href="divulgation-dinformations-via-lhistorique-du-controle-de-versions.md">Information Disclosure via Version Control History</a></td></tr><tr><td><a href="divulgation-du-code-source-via-des-fichiers-de-sauvegarde.md">Source Code Disclosure via Backup Files</a></td></tr></tbody></table>
