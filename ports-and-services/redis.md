---
title: "6379 - Redis"
description: "Redis authentication, permitted commands, key types and selected data reads."
icon: layer-group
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
  tags:
    visible: false
---

# 6379 - Redis

<p><i class="fa-layer-group" style="color:red;">:layer-group:</i> <strong>6379/TCP</strong></p>

<details open>

<summary>Connection and access</summary>

{% code title="Identify Redis and test PING" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=6379

nmap -sV -p "$PORT" "$TARGET"
redis-cli -h "$TARGET" -p "$PORT" PING
```
{% endcode %}

{% code title="Connect with an ACL account and password prompt" overflow="wrap" %}
```bash
redis-cli -h "$TARGET" -p "$PORT" --user analyst --askpass
```
{% endcode %}

Omit --user for legacy password-only authentication. For TLS add --tls --cacert lab-ca.pem and use a certificate-matching hostname.

</details>

<details open>

<summary>Server and key discovery</summary>

{% code title="Inspect allowed server information" overflow="wrap" %}
```text
ACL WHOAMI
INFO server
INFO keyspace
DBSIZE
```
{% endcode %}

{% code title="Scan a batch of keys and inspect one type" overflow="wrap" %}
```text
SCAN 0 MATCH * COUNT 100
TYPE app:config
```
{% endcode %}

Continue with the returned cursor as needed. COUNT is a hint; avoid KEYS * on busy instances.

</details>

<details open>

<summary>Read data and inspect persistence</summary>

{% code title="Choose the reader matching the key type" overflow="wrap" %}
```text
GET app:config
HSCAN app:settings 0 COUNT 100
LRANGE app:jobs 0 9
```
{% endcode %}

{% code title="Inspect persistence settings if allowed" overflow="wrap" %}
```text
CONFIG GET dir
CONFIG GET dbfilename
```
{% endcode %}

GET, HSCAN and LRANGE are alternatives for string, hash and list keys. ACLs apply per command and key. RDB persistence is binary; configuration access alone does not establish OS execution.

</details>
