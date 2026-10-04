---
title: Chisel
description: >-
  Chisel TCP and SOCKS tunnels with forward and reverse listeners, explicit bindings, authentication, and fingerprint pinning.
icon: wave-square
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

# Chisel

## Chisel — Cheat Sheet

{% hint style="info" %}
**What is Chisel?**

Chisel carries TCP or UDP streams inside an HTTP transport secured with SSH. A normal remote listens on the client side; an R: remote listens on the server side when reverse forwarding is enabled.
{% endhint %}

<details open>

<summary>Forward TCP Tunnels</summary>

{% code title="Inspect remote syntax" overflow="wrap" %}
```bash
chisel client --help
```
{% endcode %}

This exposes the transport listener, not an application service.

{% code title="Start the transport server" overflow="wrap" %}
```bash
chisel server --host 0.0.0.0 --port 8443
```
{% endcode %}

{% code title="Forward a local port to the server network" overflow="wrap" %}
```bash
chisel client http://192.0.2.10:8443 127.0.0.1:18080:10.20.0.15:8080
```
{% endcode %}

{% code title="Check the forwarded HTTP service" overflow="wrap" %}
```bash
curl 'http://127.0.0.1:18080/'
```
{% endcode %}

{% code title="Carry a client-side SOCKS proxy" overflow="wrap" %}
```bash
chisel server --host 0.0.0.0 --port 8443 --socks5
# Run separately on the client:
chisel client http://192.0.2.10:8443 127.0.0.1:1080:socks
```
{% endcode %}

</details>

<details open>

<summary>Reverse Listeners</summary>

{% code title="Enable reverse forwarding on the server" overflow="wrap" %}
```bash
chisel server --host 0.0.0.0 --port 8443 --reverse
```
{% endcode %}

Run the client on the host that can reach the internal database.

{% code title="Expose an internal TCP service on server loopback" overflow="wrap" %}
```bash
chisel client http://192.0.2.10:8443 R:127.0.0.1:15432:10.20.0.15:5432
```
{% endcode %}

{% code title="Expose a reverse SOCKS listener" overflow="wrap" %}
```bash
chisel client http://192.0.2.10:8443 R:127.0.0.1:1080:socks
```
{% endcode %}

{% code title="Resolve a hostname through SOCKS" overflow="wrap" %}
```bash
curl --socks5-hostname 127.0.0.1:1080 'http://intranet.example.test/'
```
{% endcode %}

{% code title="Carry multiple remotes in one connection" overflow="wrap" %}
```bash
chisel client http://192.0.2.10:8443 R:127.0.0.1:18080:10.20.0.15:8080 R:127.0.0.1:15432:10.20.0.15:5432
```
{% endcode %}

</details>

<details open>

<summary>Transport Identity and Troubleshooting</summary>

{% code title="Require client authentication" overflow="wrap" %}
```bash
chisel server --host 0.0.0.0 --port 8443 --reverse --auth 'analyst:REPLACE_SECRET'
```
{% endcode %}

{% code title="Authenticate the client" overflow="wrap" %}
```bash
chisel client --auth 'analyst:REPLACE_SECRET' http://192.0.2.10:8443 R:127.0.0.1:1080:socks
```
{% endcode %}

Copy the actual fingerprint printed by the server through a trusted channel.

{% code title="Pin the server key fingerprint" overflow="wrap" %}
```bash
chisel client --fingerprint 'REPLACE_SERVER_FINGERPRINT' http://192.0.2.10:8443 127.0.0.1:18080:10.20.0.15:8080
```
{% endcode %}

{% code title="Inspect a Linux listener" overflow="wrap" %}
```bash
ss -lntp | grep -E ':1080|:18080|:8443'
```
{% endcode %}

{% code title="Enable tunnel diagnostics" overflow="wrap" %}
```bash
chisel client -v http://192.0.2.10:8443 R:127.0.0.1:1080:socks
```
{% endcode %}

</details>
