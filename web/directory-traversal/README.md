---
description: >-
  Directory traversal, path traversal, file read, traversal sequence bypass, URL decoding bypass, and null byte tricks.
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
# Directory Traversal

Directory Traversal notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Directory traversal, path traversal, file read, traversal sequence bypass, URL decoding bypass, and null byte tricks.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypass-by-double-URL-decoding.md">Bypass by Double URL Decoding</a></td></tr><tr><td><a href="bypass-with-null-byte-and-extension-validation.md">Bypass with Null Byte and Extension Validation</a></td></tr><tr><td><a href="file-path-traversal-traversal-sequences-removed-without-recursive-processing.md">File Path Traversal Traversal Sequences Removed without Recursive Processing</a></td></tr><tr><td><a href="path-traversal-cas-simple.md">Basic Path Traversal</a></td></tr><tr><td><a href="path-traversal-with-absolute-bypass-when-sequences-are-blocked.md">Path Traversal with Absolute Bypass When Sequences Are Blocked</a></td></tr><tr><td><a href="validating-the-start-of-the-path-directory-traversal.md">Validating the Start of the Path Directory Traversal</a></td></tr></tbody></table>
