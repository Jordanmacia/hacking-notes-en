---
description: >-
  Web cache poisoning, cache key injection, unkeyed headers, unkeyed cookies, parameter cloaking, and cache-based XSS.
icon: face-woozy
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
# Web Cache Poisoning

Web Cache Poisoning notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Web cache poisoning, cache key injection, unkeyed headers, unkeyed cookies, parameter cloaking, and cache-based XSS.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="cache-poisoning-to-exploit-an-xss-dom-with-strict-cache.md">Cache Poisoning to Exploit an XSS DOM with Strict Cache</a></td></tr><tr><td><a href="cache-poisoning-via-abnormal-get-request.md">Cache Poisoning via Abnormal Get Request</a></td></tr><tr><td><a href="cache-poisoning-via-an-unindexed-query-string.md">Cache Poisoning via an Unindexed Query String</a></td></tr><tr><td><a href="cache-poisoning-via-unindexed-query-parameter.md">Cache Poisoning via Unindexed Query Parameter</a></td></tr><tr><td><a href="cache-poisoning-with-an-unindexed-header.md">Cache Poisoning with an Unindexed Header</a></td></tr><tr><td><a href="cache-poisoning-with-multiple-headers.md">Cache Poisoning with Multiple Headers</a></td></tr><tr><td><a href="combinaison-de-vulnerabilites-de-web-cache-poisoning.md">Combination of Web Vulnerabilities Cache Poisoning</a></td></tr><tr><td><a href="combination-of-web-cache-poisoning-vulnerabilities.md">Combination of Web Cache Poisoning Vulnerabilities</a></td></tr><tr><td><a href="injection-dans-la-cle-de-cache.md">Injection Into the Cache Key</a></td></tr><tr><td><a href="injection-into-cache-key.md">Injection Into Cache Key</a></td></tr><tr><td><a href="internal-cache-poisoning.md">Internal Cache Poisoning</a></td></tr><tr><td><a href="normalisation-durl.md">Normalisation Durl</a></td></tr><tr><td><a href="parameter-cloaking.md">Parameter Cloaking</a></td></tr><tr><td><a href="empoisonnement-de-cache-cible-via-un-header-inconnu.md">Empoisonnement De Cache Cible via Un Header Inconnu</a></td></tr><tr><td><a href="empoisonnement-du-cache-interne.md">Empoisonnement Du Cache Interne</a></td></tr><tr><td><a href="empoisonnement-du-cache-pour-exploiter-une-xss-dom-avec-cache-strict.md">Poisoning of the Cache to Exploit a XSS DOM with Strict Cache</a></td></tr><tr><td><a href="empoisonnement-du-cache-via-un-parametre-de-requete-non-indexe.md">Empoisonnement Du Cache via Un Parametre De Requete Non Indexe</a></td></tr><tr><td><a href="empoisonnement-du-cache-via-une-query-string-non-indexee.md">Empoisonnement Du Cache via Une Query String Non Indexee</a></td></tr><tr><td><a href="empoisonnement-du-cache-via-une-requete-get-anormale.md">Empoisonnement Du Cache via Une Requete Get Anormale</a></td></tr><tr><td><a href="empoisonnement-du-cache-avec-plusieurs-en-tetes.md">Poisoning of the Cache with Several Heads</a></td></tr><tr><td><a href="empoisonnement-du-cache-avec-un-en-tete-non-indexe.md">Poisoning of the Cache with an Unindexed Head</a></td></tr><tr><td><a href="poisoning-avec-cookie-non-indexe.md">Poisoning with Cookie Non Index</a></td></tr><tr><td><a href="poisoning-with-non-indexed-cookie.md">Poisoning with Non Indexed Cookie</a></td></tr><tr><td><a href="targeted-cache-poisoning-via-an-unknown-header.md">Targeted Cache Poisoning via an Unknown Header</a></td></tr></tbody></table>
