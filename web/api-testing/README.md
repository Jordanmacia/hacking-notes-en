---
description: >-
  API testing, server-side parameter pollution, REST endpoint discovery, mass assignment, OpenAPI documentation abuse, and hidden API exploitation.
icon: plug
tags:
  - api-testing
  - server-side-parameter-pollution
  - rest-endpoint-discovery
  - mass-assignment
  - openapi-documentation-abuse
  - and-hidden-api-exploitation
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
# API Testing

API Testing notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="discovery-and-exploitation-of-an-unused-api-endpoint.md">Discovery and Exploitation of an Unused API Endpoint</a></td></tr><tr><td><a href="exploiting-an-api-endpoint-using-documentation.md">Exploiting an Endpoint Using Documentation</a></td></tr><tr><td><a href="mass-assignment-exploitation.md">Mass Assignment Exploitation</a></td></tr><tr><td><a href="operating-an-endpoint-using-documentation.md">Operating an Endpoint Using Documentation</a></td></tr><tr><td><a href="server-side-parameter-pollution-in-a-query-string.md">Server-Side Parameter Pollution in a Query String</a></td></tr><tr><td><a href="server-side-parameter-pollution-in-a-rest-url.md">Server-Side Parameter Pollution in a REST URL</a></td></tr><tr><td><a href="server-side-parameter-pollution-in-the-query-string.md">Server-side Parameter Pollution in the Query String</a></td></tr></tbody></table>
