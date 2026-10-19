---
description: >-
  Cross-site request forgery, SameSite bypass, token validation flaws, Referer
  validation bypass, and exploit server payloads.
icon: repeat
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
  anchors:
    visible: true
tags:
  - cross-site-request-forgery
  - samesite-bypass
  - token-validation-flaws
  - referer-validation-bypass
  - and-exploit-server-payloads
---

# Cross-Site Request Forgery (CSRF)

CSRF notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="csrf-vulnerability-with-no-defenses.md">csrf-vulnerability-with-no-defenses.md</a></td></tr><tr><td><a href="csrf-with-broken-referer-validation.md">csrf-with-broken-referer-validation.md</a></td></tr><tr><td><a href="csrf-with-duplicated-token-in-a-double-submit-cookie.md">csrf-with-duplicated-token-in-a-double-submit-cookie.md</a></td></tr><tr><td><a href="csrf-referer-validation-depends-on-header-presence.md">csrf-referer-validation-depends-on-header-presence.md</a></td></tr><tr><td><a href="csrf-token-not-tied-to-session.md">csrf-token-not-tied-to-session.md</a></td></tr><tr><td><a href="csrf-token-tied-to-non-session-cookie.md">csrf-token-tied-to-non-session-cookie.md</a></td></tr><tr><td><a href="csrf-token-validation-depends-on-http-method.md">csrf-token-validation-depends-on-http-method.md</a></td></tr><tr><td><a href="samesite-lax-bypass-via-cookie-refresh.md">samesite-lax-bypass-via-cookie-refresh.md</a></td></tr><tr><td><a href="samesite-lax-bypass-via-method-override.md">samesite-lax-bypass-via-method-override.md</a></td></tr><tr><td><a href="samesite-strict-bypass-via-client-side-redirect.md">samesite-strict-bypass-via-client-side-redirect.md</a></td></tr><tr><td><a href="samesite-strict-bypass-via-sibling-domain.md">samesite-strict-bypass-via-sibling-domain.md</a></td></tr></tbody></table>
