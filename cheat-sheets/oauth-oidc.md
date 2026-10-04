---
title: OAuth / OIDC
description: >-
  OAuth and OpenID Connect flow checks for redirect binding, state, PKCE, issuer validation, and token audience.
icon: link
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

# OAuth / OIDC

## OAuth / OIDC — Cheat Sheet

{% hint style="info" %}
**What is OAuth / OIDC?**

OAuth delegates access through tokens, while OpenID Connect adds authenticated identity claims. Security depends on binding each authorization response to the correct browser flow, client, redirect URI, issuer, and token purpose.
{% endhint %}

<details open>

<summary>Authorization Request Binding</summary>

{% code title="Inspect a code-flow authorization request" overflow="wrap" %}
```text
/authorize?response_type=code&client_id=CLIENT_ID&redirect_uri=https%3A%2F%2Fapp.example%2Fcallback&scope=openid&state=STATE&nonce=NONCE&code_challenge=CHALLENGE&code_challenge_method=S256
```
{% endcode %}

Use actual registered values. State, nonce, and PKCE address related but distinct binding properties.

{% code title="Compare redirect URI candidates" overflow="wrap" %}
```text
https://app.example/callback
https://app.example.other.example/callback
https://app.example/callback/extra
```
{% endcode %}

Check exact registration rules and reject unregistered destinations.

{% code title="Check missing or mismatched state" overflow="wrap" %}
```text
Start login flow A -> return authorization response with flow B's state
```
{% endcode %}

Check whether the client rejects a response not bound to its initiating flow.

{% code title="Generate a PKCE pair locally" overflow="wrap" %}
```python
import secrets, hashlib, base64
verifier = secrets.token_urlsafe(64)
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
print(verifier, challenge)
```
{% endcode %}

S256 encodes the SHA-256 digest of the ASCII verifier without Base64 padding.

</details>

<details open>

<summary>Code and Token Boundaries</summary>

{% code title="Compare a mismatched PKCE verifier" overflow="wrap" %}
```bash
curl -i 'https://idp.example/token' --data-urlencode 'grant_type=authorization_code' --data-urlencode 'client_id=CLIENT_ID' --data-urlencode 'code=TEST_CODE' --data-urlencode 'redirect_uri=https://app.example/callback' --data-urlencode 'code_verifier=WRONG_VERIFIER'
```
{% endcode %}

A code issued with PKCE should not redeem with an unrelated verifier.

{% code title="Replay a redeemed authorization code" overflow="wrap" %}
```text
Redeem test code -> repeat redemption with identical parameters
```
{% endcode %}

Codes should be single-use and bound to the original client and redirect URI.

{% code title="Review ID token claim checks" overflow="wrap" %}
```json
{"iss":"https://idp.example","aud":"CLIENT_ID","exp":EXPIRY_TIMESTAMP,"nonce":"FLOW_NONCE"}
```
{% endcode %}

Validate signature and claims, including issuer, audience, lifetime, and nonce when used. Decoding is not verification.

{% code title="Separate access tokens from ID tokens" overflow="wrap" %}
```text
Access token -> resource server
ID token -> relying party identity validation
```
{% endcode %}

An API should not accept an ID token simply because it is signed by a trusted issuer.

</details>
