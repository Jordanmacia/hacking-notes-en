---
title: "PortSwigger CSRF Labs: Tokens, SameSite and Request Forgery"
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

# PortSwigger CSRF Labs: Tokens, SameSite and Request Forgery

CSRF notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>CSRF Vulnerability without Protection</h4></td><td>CSRF Vulnerability without Protection notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="csrf-vulnerability-with-no-defenses.md">csrf-vulnerability-with-no-defenses.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>CSRF with Broken Referer Validation</h4></td><td>CSRF with Broken Referer Validation notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="csrf-with-broken-referer-validation.md">csrf-with-broken-referer-validation.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>CSRF with Duplicated Token in a Double-Submit Cookie</h4></td><td>CSRF with Duplicated Token in a Double-Submit Cookie notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="csrf-with-duplicated-token-in-a-double-submit-cookie.md">csrf-with-duplicated-token-in-a-double-submit-cookie.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>CSRF with Referer Validation Only When Present</h4></td><td>CSRF with Referer Validation Only When Present notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="csrf-referer-validation-depends-on-header-presence.md">csrf-referer-validation-depends-on-header-presence.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>CSRF with Token not Tied to the Session</h4></td><td>CSRF with Token not Tied to the Session notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="csrf-token-not-tied-to-session.md">csrf-token-not-tied-to-session.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>CSRF with Token Tied to a Cookie but not to the Session</h4></td><td>CSRF with Token Tied to a Cookie but not to the Session notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation contex</td><td><a href="csrf-token-tied-to-non-session-cookie.md">csrf-token-tied-to-non-session-cookie.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>CSRF with Token Validation Based on HTTP Method</h4></td><td>CSRF with Token Validation Based on HTTP Method notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="csrf-token-validation-depends-on-http-method.md">csrf-token-validation-depends-on-http-method.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>SameSite Lax Bypass via Cookie Refresh</h4></td><td>SameSite Lax Bypass via Cookie Refresh notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="samesite-lax-bypass-via-cookie-refresh.md">samesite-lax-bypass-via-cookie-refresh.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>SameSite Lax Bypass via Method Override</h4></td><td>SameSite Lax Bypass via Method Override notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="samesite-lax-bypass-via-method-override.md">samesite-lax-bypass-via-method-override.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>SameSite Strict Bypass via Client-Side Redirect</h4></td><td>SameSite Strict Bypass via Client-Side Redirect notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="samesite-strict-bypass-via-client-side-redirect.md">samesite-strict-bypass-via-client-side-redirect.md</a></td></tr><tr><td><h3><i class="fa-repeat" style="color:$warning;">:repeat:</i></h3></td><td><h4>SameSite Strict Bypass via Sibling Domain</h4></td><td>SameSite Strict Bypass via Sibling Domain notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="samesite-strict-bypass-via-sibling-domain.md">samesite-strict-bypass-via-sibling-domain.md</a></td></tr></tbody></table>
