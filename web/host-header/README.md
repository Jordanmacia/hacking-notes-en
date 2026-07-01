---
description: >-
  Host header attacks, password reset poisoning, routing-based SSRF, cache poisoning, and ambiguous request handling.
icon: globe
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
# Host Header Attacks

Host Header Attacks notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Host header attacks, password reset poisoning, routing-based SSRF, cache poisoning, and ambiguous request handling.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="authentication-bypass-via-host-header.md">Authentication Bypass via Host Header</a></td></tr><tr><td><a href="basic-poisoning-of-the-password-reset-mechanism.md">Basic Poisoning of the Password Reset Mechanism</a></td></tr><tr><td><a href="contournement-dauthentification-via-len-tete-host.md">Authentication Bypass via Host Header</a></td></tr><tr><td><a href="contournement-de-la-validation-par-etat-de-connexion.md">Bypass of Connection State Validation</a></td></tr><tr><td><a href="bypassing-validation-by-connection-state.md">Bypassing Validation by Connection State</a></td></tr><tr><td><a href="password-reset-poisoning-via-dangling-markup.md">Password Reset Poisoning via Dangling Markup</a></td></tr><tr><td><a href="empoisonnement-basique-du-mecanisme-de-reinitialisation-de-mot-de-passe.md">Basic Poisoning of the Password Reset Mechanism</a></td></tr><tr><td><a href="empoisonnement-de-la-reinitialisation-de-mot-de-passe-via-dangling-markup.md">Poisoning of Password Reset via Dangling Markup</a></td></tr><tr><td><a href="empoisonnement-du-cache-web-via-requetes-ambigues.md">Poisoning of Web Cache via Ambigues Requests</a></td></tr><tr><td><a href="routing-based-ssrf.md">Routing Based SSRF</a></td></tr><tr><td><a href="ssrf-base-sur-le-routage.md">SSRF Based on Routing</a></td></tr><tr><td><a href="ssrf-via-incorrect-query-parsing.md">SSRF via Incorrect Query Parsing</a></td></tr><tr><td><a href="ssrf-via-parsing-incorrect-de-la-requete.md">SSRF via Incorrect Parsing of Request</a></td></tr><tr><td><a href="web-cache-poisoning-via-ambiguous-requests.md">Web Cache Poisoning via Ambiguous Requests</a></td></tr></tbody></table>
