---
title: "Redis Cheat Sheet: Authentication, Keys and Permissions"
description: "Redis authentication, ACLs, key discovery, data access and persistence-related attack prerequisites."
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
# Redis

<p><i class="fa-layer-group" style="color:red;">:layer-group:</i> <strong>6379/TCP</strong></p>

**Port details:** 6379/TCP default; TLS and other listeners are configurable

## Quick start

{% code title="Identify Redis and check the unauthenticated response" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=6379
USER=analyst

nmap -sV -p "$PORT" "$TARGET"
redis-cli -h "$TARGET" -p "$PORT" PING
```
{% endcode %}

PONG proves access to PING only. NOAUTH requires authentication; protected-mode rejection and command ACL denial are different conditions.

<details open>

<summary>Authenticate and inspect capabilities</summary>

For password-only authentication omit `--user`; TLS needs `--tls --cacert lab-ca.pem` and a matching hostname. ACLs can deny individual commands and key patterns. ACL WHOAMI may be unavailable on old versions.

{% code title="Connect with an ACL username and a password prompt" overflow="wrap" %}
```bash
redis-cli -h "$TARGET" -p "$PORT" --user "$USER" --askpass
```
{% endcode %}

{% code title="Redis console: inspect allowed identity and server information" overflow="wrap" %}
```text
ACL WHOAMI
INFO server
INFO keyspace
DBSIZE
```
{% endcode %}

</details>

<details open>

<summary>Read relevant data with bounded iteration</summary>

Follow returned SCAN cursors as needed; COUNT is a hint. Avoid KEYS * on busy instances. Match the reader to TYPE: GET for strings, HSCAN for hashes, LRANGE for lists. Inspect relevant configuration, job and session keys.

{% code title="Redis console: scan a small batch and check a discovered key type" overflow="wrap" %}
```text
SCAN 0 MATCH * COUNT 100
TYPE app:config
```
{% endcode %}

{% code title="Redis console: choose the read operation matching the type" overflow="wrap" %}
```text
GET app:config
HSCAN app:settings 0 COUNT 100
LRANGE app:jobs 0 9
```
{% endcode %}

</details>

<details open>

<summary>Configuration and execution prerequisites</summary>

File attacks need permitted persistence/configuration commands, a writable path and a consumer of the file. RDB is binary, not a clean text write. Module execution needs an allowed, compatible module. Inspect ACL output locally: it may contain authentication metadata.

{% code title="Redis console: inspect persistence settings if permitted" overflow="wrap" %}
```text
CONFIG GET dir
CONFIG GET dbfilename
ACL GETUSER analyst
```
{% endcode %}

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| NOAUTH Authentication required | Use the correct password and, for ACL deployments, username. |
| NOPERM for one command | Inspect the account ACL; successful login does not grant every command or key pattern. |
| WRONGTYPE | Use TYPE first and select a string, hash, list, set or sorted-set reader accordingly. |

## References and next steps

- [Redis CLI authentication and TLS](https://redis.io/docs/latest/develop/tools/cli/)
- [Redis security model and protected mode](https://redis.io/docs/latest/operate/oss_and_stack/management/security/)
- [Redis SCAN semantics](https://redis.io/docs/latest/commands/scan/)
- [Redis configuration inspection](https://redis.io/docs/latest/commands/config-get/)
