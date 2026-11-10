---
title: Authentication & Sessions
description: >-
  Authentication and session security cheat sheets for testing JWT, OAuth, OIDC,
  SAML, cookies, MFA, account takeover, password spraying, and password
  recovery.
icon: key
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

# Authentication & Sessions

### Authentication and session security testing cheat sheets

Use these authentication and session security cheat sheets during authorized penetration tests. Find practical commands, payloads, and workflows for testing web application login flows, identity protocols, session management, multi-factor authentication, and credential attacks.

Select a topic below to identify common authentication and session vulnerabilities.

<table data-view="cards" data-full-width="true" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:yellow;">:key:</i></h3></td><td><h4>JWT Attacks</h4></td><td>JWT testing payloads for algorithm confusion, unsigned tokens, key injection, claim tampering and signature validation weaknesses.</td><td><a href="../jwt-attacks.md">jwt-attacks.md</a></td></tr><tr><td><h3><i class="fa-cookie-bite" style="color:yellow;">:cookie-bite:</i></h3></td><td><h4>Cookie Security</h4></td><td>Cookie security checks for Secure, HttpOnly, SameSite, prefixes, domain and path scope, session fixation, cookie tossing and storage limits.</td><td><a href="../cookie-security.md">cookie-security.md</a></td></tr><tr><td><h3><i class="fa-fingerprint" style="color:yellow;">:fingerprint:</i></h3></td><td><h4>Session Attacks</h4></td><td>Session security tests for fixation, predictable identifiers, cookie scope, token rotation, logout invalidation and session lifecycle flaws.</td><td><a href="../session-attacks.md">session-attacks.md</a></td></tr><tr><td><h3><i class="fa-user-shield" style="color:yellow;">:user-shield:</i></h3></td><td><h4>Account Takeover</h4></td><td>Account takeover tests for password reset poisoning, leaked tokens, email confusion, OAuth linking, MFA changes and chained workflow flaws.</td><td><a href="../account-takeover.md">account-takeover.md</a></td></tr><tr><td><h3><i class="fa-mobile-screen" style="color:yellow;">:mobile-screen:</i></h3></td><td><h4>MFA Bypass</h4></td><td>MFA testing examples for response tampering, OTP limits, race conditions, recovery codes, remembered devices and enrollment weaknesses.</td><td><a href="../mfa-bypass.md">mfa-bypass.md</a></td></tr><tr><td><h3><i class="fa-link" style="color:yellow;">:link:</i></h3></td><td><h4>OAuth / OIDC</h4></td><td>OAuth and OpenID Connect tests for state validation, redirect URIs, code interception, token scopes, PKCE and identity claim enforcement.</td><td><a href="../oauth-oidc.md">oauth-oidc.md</a></td></tr><tr><td><h3><i class="fa-id-card" style="color:yellow;">:id-card:</i></h3></td><td><h4>SAML Attacks</h4></td><td>SAML testing references for assertion decoding, signature validation, XML signature wrapping, claim tampering, replay and identity provider trust.</td><td><a href="../saml-attacks.md">saml-attacks.md</a></td></tr><tr><td><h3><i class="fa-spray-can" style="color:yellow;">:spray-can:</i></h3></td><td><h4>Password Spraying</h4></td><td>Password spraying commands for user discovery, account policy checks, AD and cloud authentication, attempt pacing and lockout-aware validation.</td><td><a href="../password-spraying.md">password-spraying.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:yellow;">:key:</i></h3></td><td><h4>Password Recovery</h4></td><td>Password recovery commands for hash identification, John the Ripper, SSH and GPG keys, KeePass databases, PFX certificates and PuTTY conversion.</td><td><a href="../password-recovery.md">password-recovery.md</a></td></tr></tbody></table>
