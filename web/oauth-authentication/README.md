---
description: >-
  OAuth misconfiguration, implicit flow bypass, redirect_uri abuse, token theft, account hijacking, and OpenID SSRF.
icon: key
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
# OAuth Authentication

OAuth Authentication notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

OAuth misconfiguration, implicit flow bypass, redirect_uri abuse, token theft, account hijacking, and OpenID SSRF.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="contournement-de-login-via-le-flux-implicite-oauth.md">OAuth Login Bypass via Implicit Flow</a></td></tr><tr><td><a href="detournement-de-compte-oauth-via-redirect_uri.md">OAuth Account Hijacking via redirect_uri</a></td></tr><tr><td><a href="forcage-de-liaison-entre-profils-oauth.md">Forced OAuth Profile Linking</a></td></tr><tr><td><a href="ssrf-via-lenregistrement-dynamique-de-client-openid.md">SSRF via OpenID Dynamic Client Registration</a></td></tr><tr><td><a href="vol-de-jeton-dacces-oauth-via-une-page-proxy.md">OAuth Access Token Theft via Proxy Page</a></td></tr><tr><td><a href="vol-de-jeton-oauth-via-une-redirection-ouverte.md">OAuth Token Theft via Open Redirect</a></td></tr></tbody></table>
