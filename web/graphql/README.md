---
description: >-
  GraphQL testing, introspection, private fields, CSRF, brute force bypass, cached endpoints, and IDOR.
icon: diagram-project
tags:
  - graphql-testing
  - introspection
  - private-fields
  - csrf
  - brute-force-bypass
  - cached-endpoints
  - and-idor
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
# GraphQL Attacks

GraphQL notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="accessing-private-graphql-posts.md">Access to Private GraphQL Posts</a></td></tr><tr><td><a href="accidental-exposure-of-private-graphql-fields.md">Accidental Exposure of Private GraphQL Fields</a></td></tr><tr><td><a href="csrf-exploitation-via-graphql.md">CSRF Exploitation via GraphQL</a></td></tr><tr><td><a href="graphql-anti-brute-force-protection-bypass.md">GraphQL Anti-Brute-Force Protection Bypass</a></td></tr><tr><td><a href="graphql-cached-endpoint-discovery.md">GraphQL Cached Endpoint Discovery</a></td></tr></tbody></table>
