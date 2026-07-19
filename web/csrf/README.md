---
description: >-
  Cross-site request forgery, SameSite bypass, token validation flaws, Referer validation bypass, and exploit server payloads.
icon: repeat
tags:
  - cross-site-request-forgery
  - samesite-bypass
  - token-validation-flaws
  - referer-validation-bypass
  - and-exploit-server-payloads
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
# CSRF Vulnerabilities

CSRF notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="csrf-vulnerability-with-no-defenses.md">CSRF Vulnerability without Protection</a></td></tr><tr><td><a href="csrf-with-broken-referer-validation.md">CSRF with Broken Referer Validation</a></td></tr><tr><td><a href="csrf-with-duplicated-token-in-a-double-submit-cookie.md">CSRF with Duplicated Token in a Double-Submit Cookie</a></td></tr><tr><td><a href="csrf-referer-validation-depends-on-header-presence.md">CSRF with Referer Validation Only When Present</a></td></tr><tr><td><a href="csrf-token-not-tied-to-session.md">CSRF with Token not Tied to the Session</a></td></tr><tr><td><a href="csrf-token-tied-to-non-session-cookie.md">CSRF with Token Tied to a Cookie but not to the Session</a></td></tr><tr><td><a href="csrf-token-validation-depends-on-http-method.md">CSRF with Token Validation Based on HTTP Method</a></td></tr><tr><td><a href="samesite-lax-bypass-via-cookie-refresh.md">SameSite Lax Bypass via Cookie Refresh</a></td></tr><tr><td><a href="samesite-lax-bypass-via-method-override.md">SameSite Lax Bypass via Method Override</a></td></tr><tr><td><a href="samesite-strict-bypass-via-client-side-redirect.md">SameSite Strict Bypass via Client-Side Redirect</a></td></tr><tr><td><a href="samesite-strict-bypass-via-sibling-domain.md">SameSite Strict Bypass via Sibling Domain</a></td></tr></tbody></table>
