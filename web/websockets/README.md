---
description: >-
  WebSocket testing, message manipulation, handshake abuse, cross-site WebSocket hijacking, and real-time application attacks.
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
# WebSockets

WebSockets notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

WebSocket testing, message manipulation, handshake abuse, cross-site WebSocket hijacking, and real-time application attacks.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="detournement-de-websocket-inter-sites.md">Cross-Site WebSocket Hijacking</a></td></tr><tr><td><a href="manipulation-de-messages-websocket.md">WebSocket Message Manipulation</a></td></tr><tr><td><a href="manipulation-du-handshake-websocket.md">WebSocket Handshake Manipulation</a></td></tr></tbody></table>
