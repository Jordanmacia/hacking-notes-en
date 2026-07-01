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

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="basic-vulnerability-cl.te.md">Basic Vulnerability CL.TE</a></td></tr><tr><td><a href="bypass-access-controls-via-HTTP-2-tunneling.md">Bypass Access Controls via HTTP 2 Tunneling</a></td></tr><tr><td><a href="capture-queries-from-other-users.md">Capture Queries from Other Users</a></td></tr><tr><td><a href="client-side-desync.md">Client Side Desync</a></td></tr><tr><td><a href="confirmation-of-a-cl.te-vulnerability-by-differential-responses.md">Confirmation of a CL.TE Vulnerability by Differential Responses</a></td></tr><tr><td><a href="confirmation-of-a-te.cl-vulnerability-by-differentialcls-responses.md">Confirmation of a TE.CL Vulnerability by Differentialcls Responses</a></td></tr><tr><td><a href="discovery-of-rewriting-through-the-front-end.md">Discovery of Rewriting Through the Front End</a></td></tr><tr><td><a href="exploiting-HTTP-smuggling-to-deliver-reflected-XSS.md">Exploiting HTTP Smuggling to Deliver Reflected XSS</a></td></tr><tr><td><a href="front-end-security-bypass-cl.te.md">Front End Security Bypass CL.TE</a></td></tr><tr><td><a href="front-end-security-bypass-te.cl.md">Front End Security Bypass TE.CL</a></td></tr><tr><td><a href="server-side-pause-based-smuggling.md">Server Side Pause Based Smuggling</a></td></tr><tr><td><a href="smuggling-by-hiding-the-te-header.md">Smuggling by Hiding the Te Header</a></td></tr><tr><td><a href="smuggling-h2.cl.md">H2.CL Request Smuggling</a></td></tr><tr><td><a href="smuggling-HTTP-2-par-injection-crlf.md">HTTP/2 Request Smuggling via CRLF Injection</a></td></tr><tr><td><a href="smuggling-via-cl.0.md">CL.0 Request Smuggling</a></td></tr><tr><td><a href="splitting-HTTP-2-par-injection-crlf.md">HTTP/2 Request Splitting via CRLF Injection</a></td></tr><tr><td><a href="tail-poisoning-poisoning-with-h2.te.md">Tail Poisoning Poisoning with H2.TE</a></td></tr><tr><td><a href="te.cl-vulnerability-smuggling-HTTP-request.md">TE.CL Vulnerability Smuggling HTTP Request</a></td></tr><tr><td><a href="web-cache-deception-via-HTTP-request-smuggling.md">Web Cache Deception via HTTP Request Smuggling</a></td></tr><tr><td><a href="web-cache-poisoning-via-HTTP-2-request-tunnelling.md">Web Cache Poisoning via HTTP/2 Request Tunnelling</a></td></tr><tr><td><a href="web-cache-poisoning-via-HTTP-HTTP-request-smuggling.md">Web Cache Poisoning via HTTP HTTP Request Smuggling</a></td></tr></tbody></table>
