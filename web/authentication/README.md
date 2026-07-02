---
description: >-
  Authentication bypass, user enumeration, password reset flaws, 2FA bypass, brute force, session cookies, and account takeover.
icon: key
tags:
  - authentication-bypass
  - user-enumeration
  - password-reset-flaws
  - 2fa-bypass
  - brute-force
  - session-cookies
  - and-account-takeover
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
    visible: false
  actions:
    visible: true
---
# Authentication

Authentication notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="2fa-bypass-via-brute-force.md">2FA Bypass via Brute Force</a></td></tr><tr><td><a href="broken-2fa-logic.md">Broken 2FA Logic</a></td></tr><tr><td><a href="broken-brute-force-protection-ip-block.md">Broken Brute-Force Protection with IP-Based Blocking</a></td></tr><tr><td><a href="broken-brute-force-protection-with-multiple-credentials-per-request.md">Broken Brute-Force Protection with Multiple Credentials per Request</a></td></tr><tr><td><a href="brute-forcing-a-stay-logged-in-cookie.md">Brute Forcing a Persistent Session Cookie</a></td></tr><tr><td><a href="flawed-password-reset-logic.md">Flawed Logic in Password Reset</a></td></tr><tr><td><a href="offline-password-cracking.md">Offline Password Cracking</a></td></tr><tr><td><a href="password-brute-force-via-password-change.md">Password Brute Force via Password Change Functionality</a></td></tr><tr><td><a href="password-reset-poisoning-via-middleware.md">Password Reset Poisoning via Middleware</a></td></tr><tr><td><a href="simple-2fa-bypass.md">Simple 2FA Bypass</a></td></tr><tr><td><a href="username-enumeration-via-account-lock.md">Username Enumeration via Account Lockout</a></td></tr><tr><td><a href="username-enumeration-via-different-responses.md">Username Enumeration via Different Responses</a></td></tr><tr><td><a href="username-enumeration-via-response-timing.md">Username Enumeration via Response Timing</a></td></tr><tr><td><a href="username-enumeration-via-subtly-different-responses.md">Username Enumeration via Subtly Different Responses</a></td></tr></tbody></table>
