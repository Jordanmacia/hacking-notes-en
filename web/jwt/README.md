---
description: >-
  JWT authentication bypass, algorithm confusion, weak keys, JWK injection, JKU injection, kid path traversal, and signature validation flaws.
icon: id-card
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---
# JWT Attacks

JWT Attacks notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

JWT authentication bypass, algorithm confusion, weak keys, JWK injection, JKU injection, kid path traversal, and signature validation flaws.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="contournement-dauthentification-JWT-par-confusion-dalgorithme-cle-publique-non-exposee.md">JWT Authentication Bypass via Algorithm Confusion without Exposed Public Key</a></td></tr><tr><td><a href="bypass-dauthentification-JWT-via-path-traversal-dans-kid.md">JWT Authentication Bypass via kid Path Traversal</a></td></tr><tr><td><a href="bypass-dauthentification-JWT-via-une-signature-non-verifiee.md">JWT Authentication Bypass via Unverified Signature</a></td></tr><tr><td><a href="bypass-de-lauthentification-JWT-par-confusion-dalgorithme.md">JWT Authentication Bypass via Algorithm Confusion</a></td></tr><tr><td><a href="bypass-de-lauthentification-JWT-par-injection-de-jwk.md">JWT Authentication Bypass via JWK Injection</a></td></tr><tr><td><a href="bypass-de-lauthentification-JWT-par-injection-du-parametre-jku.md">JWT Authentication Bypass via JKU Parameter Injection</a></td></tr><tr><td><a href="bypass-de-lauthentification-JWT-par-verification-de-signature-defectueuse.md">JWT Authentication Bypass via Flawed Signature Verification</a></td></tr><tr><td><a href="bypass-de-lauthentification-JWT-avec-une-cle-faible.md">JWT Authentication Bypass with a Weak Key</a></td></tr></tbody></table>
