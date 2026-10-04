---
title: gRPC Security
description: >-
  gRPC discovery and method checks using reflection, local proto files, TLS, metadata, and per-message authorization.
icon: folder-magnifying-glass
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

# gRPC Security

## gRPC Security — Cheat Sheet

{% hint style="info" %}
**What is gRPC Security?**

gRPC exposes typed remote procedures, commonly transported over HTTP/2. Security depends on TLS configuration, caller authentication, method authorization, and validation of each protobuf message; reflection reveals schemas but is not itself an authentication bypass.
{% endhint %}

<details open>

<summary>Service Discovery</summary>

{% code title="List reflected services over TLS" overflow="wrap" %}
```bash
grpcurl api.example:443 list
```
{% endcode %}

Reflection must be enabled and reachable; a failed list call does not mean ordinary RPCs are unavailable.

{% code title="Describe a known service" overflow="wrap" %}
```bash
grpcurl api.example:443 describe demo.AccountService
```
{% endcode %}

Use the actual service name from reflection or supplied proto files.

{% code title="Use a local schema without reflection" overflow="wrap" %}
```bash
grpcurl -import-path ./protos -proto account.proto api.example:443 describe demo.AccountService
```
{% endcode %}

Local protos provide schema information when reflection is disabled.

{% code title="Inspect a plaintext local service" overflow="wrap" %}
```bash
grpcurl -plaintext localhost:50051 list
```
{% endcode %}

Use plaintext only where the service actually speaks plaintext; do not confuse a TLS mismatch with an authorization failure.

</details>

<details open>

<summary>Authentication and Methods</summary>

{% code title="Call an authenticated unary RPC" overflow="wrap" %}
```bash
grpcurl -H 'authorization: Bearer TOKEN_A' -d '{"id":"ACCOUNT_A"}' api.example:443 demo.AccountService/GetAccount
```
{% endcode %}

Field names and types must match the protobuf schema.

{% code title="Compare cross-account object access" overflow="wrap" %}
```bash
grpcurl -H 'authorization: Bearer TOKEN_A' -d '{"id":"ACCOUNT_B"}' api.example:443 demo.AccountService/GetAccount
```
{% endcode %}

The RPC must enforce object authorization, not merely validate that the token is signed.

{% code title="Call without authentication metadata" overflow="wrap" %}
```bash
grpcurl -d '{"id":"ACCOUNT_A"}' api.example:443 demo.AccountService/GetAccount
```
{% endcode %}

Compare UNAUTHENTICATED and PERMISSION_DENIED outcomes with actual returned data.

{% code title="Supply a client certificate" overflow="wrap" %}
```bash
grpcurl -cacert ca.pem -cert client.pem -key client-key.pem api.example:443 list
```
{% endcode %}

Transport identity and application roles are separate checks; possessing a client certificate need not authorize every method.

</details>
