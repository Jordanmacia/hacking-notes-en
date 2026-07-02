---
description: >-
  Web cache deception, path mapping quirks, cacheable private responses, delimiter abuse, and origin normalization issues.
icon: shield-halved
tags:
  - web-cache-deception
  - path-mapping-quirks
  - cacheable-private-responses
  - delimiter-abuse
  - and-origin-normalization-issues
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
# Web Cache Deception

Web Cache Deception notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="cheating-cache-via-origin-server-side-normalization.md">Cheating Cache via Origin Server Side Normalization</a></td></tr><tr><td><a href="cheating-the-cache-by-manipulating-paths.md">Cheating the Cache by Manipulating Paths</a></td></tr><tr><td><a href="cheating-the-cache-via-cache-server-side-normalization.md">Cheating the Cache via Cache Server Side Normalization</a></td></tr><tr><td><a href="cheating-the-cache-with-delimiters-in-the-path.md">Cheating the Cache with Delimiters in the Path</a></td></tr><tr><td><a href="web-cache-deception-via-cache-server-normalization.md">Web Cache Deception via Cache Server-Side Normalization</a></td></tr><tr><td><a href="web-cache-deception-via-origin-server-normalization.md">Web Cache Deception via Origin Server-Side Normalization</a></td></tr><tr><td><a href="web-cache-deception-by-path-manipulation.md">Web Cache Deception via Path Manipulation</a></td></tr><tr><td><a href="web-cache-deception-with-exact-match-rules.md">Web Cache Deception with Exact-Match Rules</a></td></tr><tr><td><a href="web-cache-deception-with-path-delimiters.md">Web Cache Deception with Path Delimiters</a></td></tr></tbody></table>
