---
title: Authentication & Sessions
description: >-
  Identity flows, session handling, account recovery, and authentication checks.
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

Select a cheat sheet for practical commands, payloads, and workflows.

<table data-view="cards" data-full-width="true" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:pink;">:key:</i></h3></td><td><h4>JWT Attacks</h4></td><td>JSON Web Token checks for signature validation, key selection, and claim enforcement weaknesses.</td><td><a href="../jwt-attacks.md">jwt-attacks.md</a></td></tr><tr><td><h3><i class="fa-cookie-bite" style="color:pink;">:cookie-bite:</i></h3></td><td><h4>Cookie Security</h4></td><td>Session cookie checks for transport, script access, SameSite behavior, domain scope, and name collisions.</td><td><a href="../cookie-security.md">cookie-security.md</a></td></tr><tr><td><h3><i class="fa-fingerprint" style="color:pink;">:fingerprint:</i></h3></td><td><h4>Session Attacks</h4></td><td>Session lifecycle checks for fixation, login rotation, logout revocation, expiry, and parallel devices.</td><td><a href="../session-attacks.md">session-attacks.md</a></td></tr><tr><td><h3><i class="fa-user-shield" style="color:pink;">:user-shield:</i></h3></td><td><h4>Account Takeover</h4></td><td>Account recovery and identity-binding checks for reset tokens, email changes, federated linking, and session recovery.</td><td><a href="../account-takeover.md">account-takeover.md</a></td></tr><tr><td><h3><i class="fa-mobile-screen" style="color:pink;">:mobile-screen:</i></h3></td><td><h4>MFA Bypass</h4></td><td>Second-factor workflow checks for challenge binding, alternate routes, recovery codes, remembered devices, and step-up enforcement.</td><td><a href="../mfa-bypass.md">mfa-bypass.md</a></td></tr><tr><td><h3><i class="fa-link" style="color:pink;">:link:</i></h3></td><td><h4>OAuth / OIDC</h4></td><td>OAuth and OpenID Connect flow checks for redirect binding, state, PKCE, issuer validation, and token audience.</td><td><a href="../oauth-oidc.md">oauth-oidc.md</a></td></tr><tr><td><h3><i class="fa-id-card" style="color:pink;">:id-card:</i></h3></td><td><h4>SAML Attacks</h4></td><td>SAML response inspection for signature references, assertion selection, audience, recipient, expiry, and replay.</td><td><a href="../saml-attacks.md">saml-attacks.md</a></td></tr><tr><td><h3><i class="fa-laptop-code" style="color:violet;">:laptop-code:</i></h3></td><td><h4>Password Spraying</h4></td><td>Account policy discovery, candidate preparation and authentication evidence for low-volume password checks.</td><td><a href="../password-spraying.md">password-spraying.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Password Recovery</h4></td><td>Hash identification, John the Ripper, protected SSH/GPG keys, KeePass databases, and PFX certificate recovery.</td><td><a href="../password-recovery.md">password-recovery.md</a></td></tr></tbody></table>
