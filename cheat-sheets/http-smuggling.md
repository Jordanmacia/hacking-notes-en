---
title: HTTP Smuggling
description: >-
  HTTP message-boundary examples for CL.TE, TE.CL, duplicate lengths, and protocol translation.
icon: shuffle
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

# HTTP Smuggling

## HTTP Smuggling — Cheat Sheet

{% hint style="info" %}
**What is HTTP Smuggling?**

HTTP request smuggling occurs when two HTTP processors disagree about where one request ends and the next begins. Examples require byte-accurate framing, compatible connection reuse, and a measurable backend effect; HTTP/2 uses different framing from textual HTTP/1.1.
{% endhint %}

<details open>

<summary>Framing Baselines</summary>

{% code title="Start with an unambiguous request" overflow="wrap" %}
```http
POST /boundary-check HTTP/1.1
Host: app.example
Content-Length: 1

A
```
{% endcode %}

Use CRLF for every displayed line break. The body here is exactly one byte.

{% code title="Compare a valid chunked request" overflow="wrap" %}
```http
POST /boundary-check HTTP/1.1
Host: app.example
Transfer-Encoding: chunked

1
A
0


```
{% endcode %}

Chunk lines need CRLF. Do not allow an editor to silently change line endings.

{% code title="Inspect conflicting length headers" overflow="wrap" %}
```http
POST /boundary-check HTTP/1.1
Host: app.example
Content-Length: 1
Content-Length: 2

AB
```
{% endcode %}

A compliant recipient should reject conflicting lengths; observe whether layers agree.

</details>

<details open>

<summary>Parser Disagreement Templates</summary>

{% code title="CL.TE boundary probe" overflow="wrap" %}
```http
POST /boundary-check HTTP/1.1
Host: app.example
Content-Length: 6
Transfer-Encoding: chunked

0

X
```
{% endcode %}

With CRLF, the body is 0\r\n\r\nX: six bytes. A chunk parser stops before X, while a length parser consumes it.

{% code title="TE.CL boundary probe" overflow="wrap" %}
```http
POST /boundary-check HTTP/1.1
Host: app.example
Content-Length: 3
Transfer-Encoding: chunked

1
X
0


```
{% endcode %}

A length parser consumes 1\r\n; a chunk parser consumes the complete chunked body. This template may produce a parsing error rather than a demonstrated exploit.

{% code title="Inspect a legacy whitespace ambiguity" overflow="wrap" %}
```http
Transfer-Encoding : chunked
```
{% endcode %}

Whitespace before the colon is invalid field syntax. The important result is inconsistent rejection between processors.

{% code title="Inspect conflicting transfer codings" overflow="wrap" %}
```http
Transfer-Encoding: chunked
Transfer-Encoding: identity
```
{% endcode %}

This is a malformed probe, not a valid chunked baseline. Record which processor rejects it.

</details>

<details open>

<summary>Tool and Translation Checks</summary>

{% code title="Keep an HTTP/1.1 baseline" overflow="wrap" %}
```bash
curl --http1.1 -i 'https://app.example/boundary-check' --data-binary 'A'
```
{% endcode %}

curl may normalize framing; it is not a substitute for sending an exact malformed byte sequence.

{% code title="Measure exact body length locally" overflow="wrap" %}
```python
body = b'0\r\n\r\nX'
print(len(body))
print(body.hex())
```
{% endcode %}

Use local byte counting before building a request. Do not count rendered lines.

{% code title="Compare protocol translation observations" overflow="wrap" %}
```text
Client protocol: HTTP/2
Proxy-to-backend protocol: HTTP/1.1
Check: length validation, prohibited transfer-encoding, embedded CR/LF
```
{% endcode %}

HTTP/2 testing requires frame-aware tooling. Pasting an HTTP/1.1 request with an HTTP/2 label is not equivalent.

</details>

