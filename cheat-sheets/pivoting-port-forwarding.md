---
title: Pivoting & Port Forwarding
description: >-
  SSH and SOCKS pivoting patterns with clear listener placement, remote DNS behavior, and tunnel troubleshooting.
icon: hard-drive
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

# Pivoting & Port Forwarding

## Pivoting & Port Forwarding — Cheat Sheet

{% hint style="info" %}
**What is Pivoting & Port Forwarding?**

Port forwarding carries traffic through a reachable intermediate host. Local forwards listen on your machine, remote forwards listen on the SSH server, and dynamic forwards provide a SOCKS proxy for multiple destinations.
{% endhint %}

<details open>

<summary>SSH Local and Remote Forwarding</summary>

{% code title="Forward an internal web port locally" overflow="wrap" %}
```bash
ssh -N -L 127.0.0.1:18080:10.20.0.15:8080 analyst@192.0.2.10
```
{% endcode %}

{% code title="Forward a database connection" overflow="wrap" %}
```bash
ssh -N -L 127.0.0.1:15432:10.20.0.16:5432 analyst@192.0.2.10
```
{% endcode %}

The second loopback address is interpreted from the SSH client side.

{% code title="Expose a local web service on remote loopback" overflow="wrap" %}
```bash
ssh -N -R 127.0.0.1:18080:127.0.0.1:8000 analyst@192.0.2.10
```
{% endcode %}

{% code title="Fail if a requested listener cannot bind" overflow="wrap" %}
```bash
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:18080:10.20.0.15:8080 analyst@192.0.2.10
```
{% endcode %}

{% code title="Use one jump host for a direct SSH session" overflow="wrap" %}
```bash
ssh -J analyst@192.0.2.10 operator@10.20.0.25
```
{% endcode %}

</details>

<details open>

<summary>SOCKS and DNS</summary>

{% code title="Start a loopback-only dynamic forward" overflow="wrap" %}
```bash
ssh -N -D 127.0.0.1:1080 analyst@192.0.2.10
```
{% endcode %}

{% code title="Send DNS resolution through SOCKS" overflow="wrap" %}
```bash
curl --socks5-hostname 127.0.0.1:1080 'http://intranet.example.test/'
```
{% endcode %}

This resolves the hostname locally; internal names may fail or resolve differently.

{% code title="Use local DNS with SOCKS instead" overflow="wrap" %}
```bash
curl --socks5 127.0.0.1:1080 'http://intranet.example.test/'
```
{% endcode %}

{% code title="Configure a ProxyChains SOCKS endpoint" overflow="wrap" %}
```ini
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 1080
```
{% endcode %}

SOCKS does not carry raw SYN scans or ordinary ICMP discovery.

{% code title="Run a TCP-connect check through ProxyChains" overflow="wrap" %}
```bash
proxychains4 nmap -sT -Pn -n -p 80,443 10.20.0.15
```
{% endcode %}

</details>

<details open>

<summary>Multiple Hops and Troubleshooting</summary>

{% code title="Forward through two SSH jump hosts" overflow="wrap" %}
```bash
ssh -N -J analyst@192.0.2.10,operator@10.20.0.25 -L 127.0.0.1:18080:10.30.0.15:8080 reviewer@10.30.0.25
```
{% endcode %}

{% code title="Keep a tunnel responsive to connection loss" overflow="wrap" %}
```bash
ssh -N -o ServerAliveInterval=30 -o ServerAliveCountMax=3 -L 127.0.0.1:18080:10.20.0.15:8080 analyst@192.0.2.10
```
{% endcode %}

{% code title="Inspect SSH negotiation and channel failures" overflow="wrap" %}
```bash
ssh -vv -N -L 127.0.0.1:18080:10.20.0.15:8080 analyst@192.0.2.10
```
{% endcode %}

{% code title="Verify the local listener and application" overflow="wrap" %}
```bash
ss -lnt | grep ':18080'
curl --max-time 10 'http://127.0.0.1:18080/'
```
{% endcode %}

A successful local bind does not prove the jump host can reach the final destination.

{% code title="Test reachability from the jump host" overflow="wrap" %}
```bash
ssh analyst@192.0.2.10 'nc -vz -w 3 10.20.0.15 8080'
```
{% endcode %}

</details>
