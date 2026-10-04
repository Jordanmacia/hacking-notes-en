---
title: WebSocket
description: >-
  WebSocket handshake inspection, cross-site origin checks, message authorization, and session lifecycle probes.
icon: comments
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

# WebSocket

## WebSocket — Cheat Sheet

{% hint style="info" %}
**What is WebSocket?**

WebSockets establish a persistent bidirectional connection after an HTTP handshake. Security depends on authenticating that connection, checking browser origins where relevant, and enforcing authorization on every message rather than only on the initial upgrade.
{% endhint %}

<details open>

<summary>Handshake and Browser Origin</summary>

{% code title="Inspect the HTTP/1.1 upgrade" overflow="wrap" %}
```http
GET /socket HTTP/1.1
Host: app.example
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13
Origin: https://app.example
```
{% endcode %}

A 101 response establishes the upgrade, not access to authenticated actions.

{% code title="Open a browser socket from another origin" overflow="wrap" %}
```javascript
const ws = new WebSocket("wss://app.example/socket");
ws.onopen = () => ws.send(JSON.stringify({action: "whoami"}));
ws.onmessage = e => console.log(e.data);
ws.onerror = console.log;
```
{% endcode %}

Host the snippet on another origin. Cookie availability depends on browser policy and cookie scope.

{% code title="Compare a command-line origin" overflow="wrap" %}
```bash
wscat -c 'wss://app.example/socket' -o 'https://other.example'
```
{% endcode %}

A CLI can forge an Origin header, unlike browser JavaScript; browser proof remains necessary for cross-site hijacking.

</details>

<details open>

<summary>Message-Level Boundaries</summary>

{% code title="Request another test object's data" overflow="wrap" %}
```json
{"action":"readDocument","id":"DOCUMENT_B"}
```
{% endcode %}

Use account A's connection and account B's test document to check per-message authorization.

{% code title="Probe a message string sink" overflow="wrap" %}
```json
{"action":"setNickname","value":"<svg onload=alert('ws-marker')>"}
```
{% endcode %}

Execution depends on how recipients render the message; JSON content is not itself executable.

{% code title="Compare pre-authentication actions" overflow="wrap" %}
```json
{"action":"whoami"}
```
{% endcode %}

Send before the expected authentication exchange and compare accessible actions.

</details>

<details open>

<summary>Connection Lifecycle</summary>

{% code title="Compare an expired session" overflow="wrap" %}
```text
Open socket -> log out in another tab -> request whoami on existing socket
```
{% endcode %}

Determine whether logout revokes established connections and their privileges.

{% code title="Inspect subprotocol requirements" overflow="wrap" %}
```javascript
const ws = new WebSocket("wss://app.example/socket", ["chat.v1"]);
ws.onopen = () => console.log(ws.protocol);
```
{% endcode %}

Match supported subprotocols; a failed handshake may be a protocol mismatch rather than origin protection.

</details>
