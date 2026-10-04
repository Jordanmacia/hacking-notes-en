---
title: Crypto Attacks
description: >-
  Cryptographic review patterns for encoding, randomness, key inspection, signature verification, and oracle detection.
icon: magnifying-glass-chart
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

# Crypto Attacks

## Crypto Attacks — Cheat Sheet

{% hint style="info" %}
**What are Crypto Attacks?**

Cryptographic weaknesses usually arise from construction or key-management choices rather than broken encodings. Distinguish confidentiality, integrity, and authenticity, then test the exact operation and failure behavior involved.
{% endhint %}

<details open>

<summary>Representations and Randomness</summary>

{% code title="Decode a hex-encoded marker" overflow="wrap" %}
```python
value = bytes.fromhex("70726f6265")
print(value)
```
{% endcode %}

Base64 is reversible encoding, not encryption.

{% code title="Decode Base64 strictly" overflow="wrap" %}
```python
import base64
print(base64.b64decode("cHJvYmU=", validate=True))
```
{% endcode %}

{% code title="Generate a token from secure randomness" overflow="wrap" %}
```python
import secrets
print(secrets.token_urlsafe(32))
```
{% endcode %}

No observed collisions do not prove unpredictability.

{% code title="Inspect collisions in a token sample" overflow="wrap" %}
```python
from collections import Counter
from pathlib import Path
values = Path("tokens.txt").read_text().splitlines()
print([(value, count) for value, count in Counter(values).items() if count > 1])
```
{% endcode %}

</details>

<details open>

<summary>Keys, Certificates, and Signatures</summary>

{% code title="Inspect public-key parameters" overflow="wrap" %}
```bash
openssl pkey -pubin -in public.pem -text -noout
```
{% endcode %}

{% code title="Inspect certificate key and signature algorithms" overflow="wrap" %}
```bash
openssl x509 -in certificate.pem -text -noout
```
{% endcode %}

{% code title="Verify an RSA SHA-256 signature" overflow="wrap" %}
```bash
openssl dgst -sha256 -verify public.pem -signature message.sig message.bin
```
{% endcode %}

{% code title="Check private-key structural consistency" overflow="wrap" %}
```bash
openssl pkey -in private.pem -check -noout
```
{% endcode %}

A nontrivial shared factor splits both example moduli. Real keys must be extracted and compared separately.

{% code title="Identify shared factors in a local RSA sample" overflow="wrap" %}
```python
from math import gcd
n1 = 61 * 53
n2 = 61 * 47
shared = gcd(n1, n2)
print(shared)
```
{% endcode %}

</details>

<details open>

<summary>Construction and Oracle Checks</summary>

Requires PyCryptodome. Repeated plaintext blocks reveal structure in ECB.

{% code title="Demonstrate equal-block behavior in ECB" overflow="wrap" %}
```python
from Crypto.Cipher import AES
key = b"K" * 16
ciphertext = AES.new(key, AES.MODE_ECB).encrypt(b"A" * 32)
print(ciphertext[:16] == ciphertext[16:])
```
{% endcode %}

Nonce uniqueness is evaluated per key; reuse can break stream and AEAD constructions.

{% code title="Check nonce reuse in collected records" overflow="wrap" %}
```python
from collections import Counter
records = [("key-a", "nonce-1"), ("key-a", "nonce-1"), ("key-b", "nonce-1")]
print([pair for pair, count in Counter(records).items() if count > 1])
```
{% endcode %}

{% code title="Compare failure classes without guessing plaintext" overflow="wrap" %}
```text
Baseline valid ciphertext
Malformed encoding
Same-length ciphertext with one changed byte
Record status, error class, response size, and repeated timing
Check whether failures distinguish parsing, padding, and authentication
```
{% endcode %}

{% code title="Use authenticated encryption in a local example" overflow="wrap" %}
```python
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
key = get_random_bytes(32)
cipher = AES.new(key, AES.MODE_GCM)
ciphertext, tag = cipher.encrypt_and_digest(b"probe")
reader = AES.new(key, AES.MODE_GCM, nonce=cipher.nonce)
print(reader.decrypt_and_verify(ciphertext, tag))
```
{% endcode %}

</details>
