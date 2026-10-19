---
title: "PortSwigger Path Traversal Labs: File Reads and Filter Bypasses"
description: >-
  Path traversal, file read, traversal sequence bypass, URL decoding bypass,
  null byte tricks, and path validation weaknesses.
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
    visible: false
  actions:
    visible: true
  anchors:
    visible: true
tags:
  - path-traversal
  - file-read
  - traversal-sequence-bypass
  - url-decoding-bypass
  - null-byte-tricks
  - and-path-validation-weaknesses
---

# PortSwigger Path Traversal Labs: File Reads and Filter Bypasses

Path Traversal notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Basic Path Traversal</h4></td><td>Basic Path Traversal notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="basic-path-traversal.md">basic-path-traversal.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Bypass by Double URL Decoding</h4></td><td>Bypass by Double URL Decoding notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="bypass-by-double-url-decoding.md">bypass-by-double-url-decoding.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Bypass with Null Byte and Extension Validation</h4></td><td>Bypass with Null Byte and Extension Validation notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="bypass-with-null-byte-and-extension-validation.md">bypass-with-null-byte-and-extension-validation.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>File Path Traversal Traversal Sequences Removed without Recursive Processing</h4></td><td>File Path Traversal Traversal Sequences Removed without Recursive Processing notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, a</td><td><a href="file-path-traversal-traversal-sequences-removed-without-recursive-processing.md">file-path-traversal-traversal-sequences-removed-without-recursive-processing.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Path Traversal Bypass via Double URL Decoding</h4></td><td>Path Traversal Bypass via Double URL Decoding notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="path-traversal-bypass-via-double-url-decoding.md">path-traversal-bypass-via-double-url-decoding.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Path Traversal Bypass with Null Byte and Extension Validation</h4></td><td>Path Traversal Bypass with Null Byte and Extension Validation notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation</td><td><a href="path-traversal-bypass-with-null-byte-and-extension-validation.md">path-traversal-bypass-with-null-byte-and-extension-validation.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Path Traversal Sequences Stripped without Recursive Processing</h4></td><td>Path Traversal Sequences Stripped without Recursive Processing notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation</td><td><a href="path-traversal-sequences-stripped-without-recursive-processing.md">path-traversal-sequences-stripped-without-recursive-processing.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Path Traversal with Absolute Bypass When Sequences Are Blocked</h4></td><td>Path Traversal with Absolute Bypass When Sequences Are Blocked notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation</td><td><a href="path-traversal-with-absolute-bypass-when-sequences-are-blocked.md">path-traversal-with-absolute-bypass-when-sequences-are-blocked.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Path Traversal with Absolute Path Bypass When Sequences Are Blocked</h4></td><td>Path Traversal with Absolute Path Bypass When Sequences Are Blocked notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remedi</td><td><a href="path-traversal-with-absolute-path-bypass-when-sequences-are-blocked.md">path-traversal-with-absolute-path-bypass-when-sequences-are-blocked.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Path Traversal with Start-of-Path Validation</h4></td><td>Path Traversal with Start-of-Path Validation notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="path-traversal-with-start-of-path-validation.md">path-traversal-with-start-of-path-validation.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$warning;">:folder-tree:</i></h3></td><td><h4>Validating the Start of the Path Directory Traversal</h4></td><td>Validating the Start of the Path Directory Traversal notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="validating-the-start-of-the-path-directory-traversal.md">validating-the-start-of-the-path-directory-traversal.md</a></td></tr></tbody></table>
