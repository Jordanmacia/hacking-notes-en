---
description: >-
  Path traversal, file read, traversal sequence bypass, URL decoding bypass, null byte tricks, and path validation weaknesses.
icon: folder-tree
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
# Path Traversal

Path Traversal notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Path traversal, file read, traversal sequence bypass, URL decoding bypass, null byte tricks, and path validation weaknesses.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypass-par-double-decodage-durl.md">Path Traversal Bypass via Double URL Decoding</a></td></tr><tr><td><a href="bypass-avec-octet-nul-et-validation-dextension.md">Path Traversal Bypass with Null Byte and Extension Validation</a></td></tr><tr><td><a href="file-path-traversal-sequences-de-traversal-supprimees-sans-traitement-recursif.md">Path Traversal Sequences Stripped without Recursive Processing</a></td></tr><tr><td><a href="path-traversal-cas-simple.md">Basic Path Traversal</a></td></tr><tr><td><a href="path-traversal-avec-contournement-absolu-lorsque-les-sequences-sont-bloquees.md">Path Traversal with Absolute Path Bypass When Sequences Are Blocked</a></td></tr><tr><td><a href="validation-du-debut-du-chemin-traversee-de-repertoires.md">Path Traversal with Start-of-Path Validation</a></td></tr></tbody></table>
