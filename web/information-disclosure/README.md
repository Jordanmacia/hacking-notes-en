---
description: >-
  Information disclosure, verbose errors, debug pages, backup files, exposed source code, and version control leaks.
icon: eye
tags:
  - information-disclosure
  - verbose-errors
  - debug-pages
  - backup-files
  - exposed-source-code
  - and-version-control-leaks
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
# Information Disclosure

Information Disclosure notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="authentication-bypass-via-information-disclosure.md">Authentication Bypass via Information Disclosure</a></td></tr><tr><td><a href="information-disclosure-in-error-messages.md">Information Disclosure in Error Messages</a></td></tr><tr><td><a href="information-disclosure-on-a-debug-page.md">Information Disclosure on a Debug Page</a></td></tr><tr><td><a href="information-disclosure-via-version-control-history.md">Information Disclosure via Version Control History</a></td></tr><tr><td><a href="source-code-disclosure-via-backup-files.md">Source Code Disclosure via Backup Files</a></td></tr></tbody></table>
