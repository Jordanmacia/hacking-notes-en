---
title: "Redis Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Establish the Redis authentication boundary, inspect permitted server information, and read selected keys without confusing data access with OS command execution."
icon: database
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

**Default ports:** 6379/TCP default; TLS and other listeners are configurable

Establish the Redis authentication boundary, inspect permitted server information, and read selected keys without confusing data access with OS command execution.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=6379
USER=analyst
```
{% endcode %}


{% code title="Identify Redis and check the unauthenticated response" overflow="wrap" %}
```bash
nmap -sV -p "$PORT" "$TARGET"
redis-cli -h "$TARGET" -p "$PORT" PING
```
{% endcode %}

PONG proves access to PING only. NOAUTH requires authentication; protected-mode rejection and command ACL denial are different conditions.

<details open>

<summary>Authenticate and inspect capabilities</summary>

{% code title="Connect with an ACL username and a password prompt" overflow="wrap" %}
```bash
redis-cli -h "$TARGET" -p "$PORT" --user "$USER" --askpass
```
{% endcode %}


For legacy password-only authentication, omit `--user`. Add `--tls --cacert lab-ca.pem` for a TLS listener, using a certificate-matching hostname where necessary.

{% code title="Redis console: inspect allowed identity and server information" overflow="wrap" %}
```text
ACL WHOAMI
INFO server
INFO keyspace
DBSIZE
```
{% endcode %}


Commands can be independently denied by ACLs. A missing ACL WHOAMI command may indicate a pre-ACL version rather than authentication failure.

</details>

<details open>

<summary>Read relevant data with bounded iteration</summary>

{% code title="Redis console: scan a small batch and check a discovered key type" overflow="wrap" %}
```text
SCAN 0 MATCH * COUNT 100
TYPE app:config
```
{% endcode %}


Continue with the returned cursor until 0 only when needed. COUNT is a work hint, not a strict result limit. Avoid KEYS * on a busy database.

{% code title="Redis console: choose the read operation matching the type" overflow="wrap" %}
```text
GET app:config
HSCAN app:settings 0 COUNT 100
LRANGE app:jobs 0 9
```
{% endcode %}


These are alternatives for string, hash and list keys, respectively. Inspect selected application configuration, jobs or session artifacts; a key name does not establish its contents or privilege impact.

</details>

<details open>

<summary>Configuration and execution prerequisites</summary>

{% code title="Redis console: inspect persistence settings if permitted" overflow="wrap" %}
```text
CONFIG GET dir
CONFIG GET dbfilename
ACL GETUSER analyst
```
{% endcode %}


A Redis-to-file attack additionally requires allowed configuration/persistence commands, a writable destination and a consumer that will interpret the resulting file. An RDB snapshot is a binary database file, not a generic clean text write. Module loading also requires a compatible module and permission and may be disabled. Record the exact allowed capabilities rather than advertising universal Redis RCE; inspect ACL output locally because it can contain sensitive authentication metadata.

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
