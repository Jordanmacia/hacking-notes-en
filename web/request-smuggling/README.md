---
description: >-
  HTTP request smuggling, CL.TE, TE.CL, HTTP/2 desync, front-end bypass, tunneling, and cache poisoning.
icon: arrow-right-arrow-left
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
# HTTP Request Smuggling

HTTP Request Smuggling notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

HTTP request smuggling, CL.TE, TE.CL, HTTP/2 desync, front-end bypass, tunneling, and cache poisoning.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypass-des-controles-dacces-via-le-tunneling-http-2.md">Access Control Bypass via HTTP/2 Tunneling</a></td></tr><tr><td><a href="bypass-de-la-securite-du-front-end-te.cl.md">Front-End Security Bypass via TE.CL</a></td></tr><tr><td><a href="contournement-de-securite-front-end-cl.te.md">Front-End Security Bypass via CL.TE</a></td></tr><tr><td><a href="capturer-les-requetes-dautres-utilisateurs.md">Capture Requests from Other Users</a></td></tr><tr><td><a href="confirmation-dune-vulnerabilite-cl.te-par-reponses-differentielles.md">CL.TE Vulnerability Confirmation via Differential Responses</a></td></tr><tr><td><a href="confirmation-dune-vulnerabilite-te.cl-par-reponses-differentiellescls.md">TE.CL Vulnerability Confirmation via Differential Responses</a></td></tr><tr><td><a href="deception-du-cache-web-via-request-smuggling.md">Web Cache Deception via HTTP Request Smuggling</a></td></tr><tr><td><a href="decouverte-de-la-reecriture-par-le-front-end.md">Discovery of Rewriting by the Front End</a></td></tr><tr><td><a href="desynchronisation-cote-client-client-side-desync.md">Client-Side Desync</a></td></tr><tr><td><a href="exploiter-un-smuggling-http-pour-livrer-un-xss-reflechi.md">HTTP Request Smuggling to Deliver Reflected XSS</a></td></tr><tr><td><a href="empoisonnement-du-cache-web-via-http-request-smuggling.md">Web Cache Poisoning via HTTP Request Smuggling</a></td></tr><tr><td><a href="empoisonnement-queue-poisoning-avec-h2.te.md">Queue Poisoning with H2.TE</a></td></tr><tr><td><a href="smuggling-base-sur-les-pauses-cote-serveur.md">Server-Side Pause-Based Request Smuggling</a></td></tr><tr><td><a href="smuggling-en-masquant-len-tete-te.md">HTTP Request Smuggling by Hiding the TE Header</a></td></tr><tr><td><a href="smuggling-h2.cl.md">H2.CL Request Smuggling</a></td></tr><tr><td><a href="smuggling-http-2-par-injection-crlf.md">HTTP/2 Request Smuggling via CRLF Injection</a></td></tr><tr><td><a href="smuggling-via-cl.0.md">CL.0 Request Smuggling</a></td></tr><tr><td><a href="splitting-http-2-par-injection-crlf.md">HTTP/2 Request Splitting via CRLF Injection</a></td></tr><tr><td><a href="vulnerabilite-basique-cl.te.md">Basic CL.TE Vulnerability</a></td></tr><tr><td><a href="vulnerabilite-te.cl-smuggling-http-request.md">TE.CL HTTP Request Smuggling Vulnerability</a></td></tr><tr><td><a href="web-cache-poisoning-via-http-2-request-tunnelling.md">Web Cache Poisoning via HTTP/2 Request Tunnelling</a></td></tr></tbody></table>
