---
title: API Security
description: >-
  API security testing cheat sheets for authorization, GraphQL, gRPC, WebSocket,
  rate limiting, SSRF, and API penetration testing.
icon: code
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# API Security

Use these API security testing cheat sheets for practical penetration-testing commands, payloads, and validation workflows. Cover API authorization, GraphQL, gRPC, WebSocket security, rate-limit bypasses, SSRF, and sensitive-data exposure.

<table data-view="cards" data-full-width="true" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-comments" style="color:purple;">:comments:</i></h3></td><td><h4>WebSocket</h4></td><td>WebSocket security tests for handshake origins, cross-site hijacking, authentication, message injection and protocol checks with Burp and wscat.</td><td><a href="../websocket.md">websocket.md</a></td></tr><tr><td><h3><i class="fa-gauge-high" style="color:purple;">:gauge-high:</i></h3></td><td><h4>Rate Limit Bypass</h4></td><td>Rate-limit testing probes for client identity headers, URL and method variations, concurrent requests, authentication limits and response checks.</td><td><a href="../rate-limit-bypass.md">rate-limit-bypass.md</a></td></tr><tr><td><h3><i class="fa-circle-nodes" style="color:purple;">:circle-nodes:</i></h3></td><td><h4>API Security</h4></td><td>API security testing examples for object and function authorization, mass assignment, data exposure, resource limits, SSRF and undocumented endpoints.</td><td><a href="../api-security.md">api-security.md</a></td></tr><tr><td><h3><i class="fa-diagram-project" style="color:purple;">:diagram-project:</i></h3></td><td><h4>GraphQL Injection</h4></td><td>GraphQL testing queries for schema discovery, introspection restrictions, batch and alias attacks, argument injection and sensitive field exposure.</td><td><a href="../graphql-injection.md">graphql-injection.md</a></td></tr><tr><td><h3><i class="fa-circle-nodes" style="color:purple;">:circle-nodes:</i></h3></td><td><h4>gRPC Security</h4></td><td>gRPC testing commands for server reflection, proto files, method calls, message tampering, authentication metadata, fuzzing and proxy inspection.</td><td><a href="../grpc-security.md">grpc-security.md</a></td></tr></tbody></table>
