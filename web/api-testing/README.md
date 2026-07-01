---
description: >-
  API testing, server-side parameter pollution, REST endpoint discovery, mass assignment, OpenAPI documentation abuse, and hidden API exploitation.
icon: plug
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
# API Testing

API Testing notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

API testing, server-side parameter pollution, REST endpoint discovery, mass assignment, OpenAPI documentation abuse, and hidden API exploitation.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="decouverte-et-exploitation-dun-endpoint-api-non-utilise.md">Discovered and Operated an API Endpoint Not Used</a></td></tr><tr><td><a href="exploitation-de-mass-assignment.md">Mass Assignment Exploitation</a></td></tr><tr><td><a href="exploitation-dun-endpoint-a-laide-de-la-documentation.md">Using Documentation</a></td></tr><tr><td><a href="pollution-de-parametres-dans-une-URL-rest-cote-serveur.md">Pollution of Parameters in a Server-side URL Rest</a></td></tr><tr><td><a href="pollution-de-parametres-cote-serveur-dans-la-query-string.md">Server-side Parameter Pollution in the Query String</a></td></tr></tbody></table>
