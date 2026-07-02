---
description: >-
  Path traversal, file read, traversal sequence bypass, URL decoding bypass, null byte tricks, and path validation weaknesses.
icon: folder-tree
tags:
  - path-traversal
  - file-read
  - traversal-sequence-bypass
  - url-decoding-bypass
  - null-byte-tricks
  - and-path-validation-weaknesses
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
# Path Traversal

Path Traversal notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="basic-path-traversal.md">Basic Path Traversal</a></td></tr><tr><td><a href="bypass-by-double-url-decoding.md">Bypass by Double URL Decoding</a></td></tr><tr><td><a href="bypass-with-null-byte-and-extension-validation.md">Bypass with Null Byte and Extension Validation</a></td></tr><tr><td><a href="file-path-traversal-traversal-sequences-removed-without-recursive-processing.md">File Path Traversal Traversal Sequences Removed without Recursive Processing</a></td></tr><tr><td><a href="path-traversal-bypass-via-double-url-decoding.md">Path Traversal Bypass via Double URL Decoding</a></td></tr><tr><td><a href="path-traversal-bypass-with-null-byte-and-extension-validation.md">Path Traversal Bypass with Null Byte and Extension Validation</a></td></tr><tr><td><a href="path-traversal-sequences-stripped-without-recursive-processing.md">Path Traversal Sequences Stripped without Recursive Processing</a></td></tr><tr><td><a href="path-traversal-with-absolute-bypass-when-sequences-are-blocked.md">Path Traversal with Absolute Bypass When Sequences Are Blocked</a></td></tr><tr><td><a href="path-traversal-with-absolute-path-bypass-when-sequences-are-blocked.md">Path Traversal with Absolute Path Bypass When Sequences Are Blocked</a></td></tr><tr><td><a href="path-traversal-with-start-of-path-validation.md">Path Traversal with Start-of-Path Validation</a></td></tr><tr><td><a href="validating-the-start-of-the-path-directory-traversal.md">Validating the Start of the Path Directory Traversal</a></td></tr></tbody></table>
