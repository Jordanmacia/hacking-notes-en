---
description: >-
  Cross-site request forgery, SameSite bypass, token validation flaws, Referer validation bypass, and exploit server payloads.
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
    visible: true
  actions:
    visible: true
---
# CSRF

CSRF notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Cross-site request forgery, SameSite bypass, token validation flaws, Referer validation bypass, and exploit server payloads.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypass-de-samesite-lax-via-rafraichissement-de-cookie.md">SameSite Lax Bypass via Cookie Refresh</a></td></tr><tr><td><a href="contournement-samesite-lax-via-override-de-methode.md">SameSite Lax Bypass via Method Override</a></td></tr><tr><td><a href="bypass-samesite-strict-via-domaine-frere-sibling-domain.md">SameSite Strict Bypass via Sibling Domain</a></td></tr><tr><td><a href="CSRF-avrc-jeton-duplique-dans-un-cookie-double-submit.md">CSRF with Duplicated Token in a Double-Submit Cookie</a></td></tr><tr><td><a href="CSRF-validation-du-header-referer-si-present.md">CSRF with Referer Validation Only When Present</a></td></tr><tr><td><a href="CSRF-validation-referer-vulnerable.md">CSRF with Broken Referer Validation</a></td></tr><tr><td><a href="CSRF-vulnerabilite-sans-protection.md">CSRF Vulnerability without Protection</a></td></tr><tr><td><a href="CSRF-avec-jeton-lie-a-un-cookie-non-lie-a-la-session.md">CSRF with Token Tied to a Cookie but not to the Session</a></td></tr><tr><td><a href="CSRF-avec-jeton-non-lie-a-la-session.md">CSRF with Token not Tied to the Session</a></td></tr><tr><td><a href="CSRF-avec-validation-du-jeton-selon-la-methode-HTTP.md">CSRF with Token Validation Based on HTTP Method</a></td></tr><tr><td><a href="samesite-strict-contournement-via-redirection-cote-client.md">SameSite Strict Bypass via Client-Side Redirect</a></td></tr></tbody></table>
