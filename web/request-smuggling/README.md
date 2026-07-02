---
description: >-
  HTTP request smuggling, CL.TE, TE.CL, HTTP/2 desync, front-end bypass, tunneling, and cache poisoning.
icon: arrow-right-arrow-left
tags:
  - http-request-smuggling
  - cl-te
  - te-cl
  - http-2-desync
  - front-end-bypass
  - tunneling
  - and-cache-poisoning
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
# HTTP Request Smuggling

HTTP Request Smuggling notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="access-control-bypass-via-http2-tunneling.md">Access Control Bypass via HTTP/2 Tunneling</a></td></tr><tr><td><a href="basic-cl-te-request-smuggling.md">Basic CL.TE Vulnerability</a></td></tr><tr><td><a href="basic-vulnerability-cl-te.md">Basic Vulnerability CL.TE</a></td></tr><tr><td><a href="bypass-access-controls-via-http-2-tunneling.md">Bypass Access Controls via HTTP 2 Tunneling</a></td></tr><tr><td><a href="capture-queries-from-other-users.md">Capture Queries from Other Users</a></td></tr><tr><td><a href="capturing-other-users-requests.md">Capture Requests from Other Users</a></td></tr><tr><td><a href="cl-0-request-smuggling.md">CL.0 Request Smuggling</a></td></tr><tr><td><a href="cl-te-vulnerability-confirmation-via-differential-responses.md">CL.TE Vulnerability Confirmation via Differential Responses</a></td></tr><tr><td><a href="client-side-desync.md">Client-Side Desync</a></td></tr><tr><td><a href="confirmation-of-a-te-cl-vulnerability-by-differentialcls-responses.md">Confirmation of a TE.CL Vulnerability by Differentialcls Responses</a></td></tr><tr><td><a href="discovery-of-rewriting-by-the-front-end.md">Discovery of Rewriting by the Front End</a></td></tr><tr><td><a href="discovery-of-rewriting-through-the-front-end.md">Discovery of Rewriting Through the Front End</a></td></tr><tr><td><a href="exploiting-http-smuggling-to-deliver-reflected-xss.md">Exploiting HTTP Smuggling to Deliver Reflected XSS</a></td></tr><tr><td><a href="front-end-security-bypass-via-cl-te.md">Front-End Security Bypass via CL.TE</a></td></tr><tr><td><a href="front-end-security-bypass-via-te-cl.md">Front-End Security Bypass via TE.CL</a></td></tr><tr><td><a href="h2-cl-request-smuggling.md">H2.CL Request Smuggling</a></td></tr><tr><td><a href="http-request-smuggling-by-hiding-the-te-header.md">HTTP Request Smuggling by Hiding the TE Header</a></td></tr><tr><td><a href="http-request-smuggling-to-deliver-reflected-xss.md">HTTP Request Smuggling to Deliver Reflected XSS</a></td></tr><tr><td><a href="http-2-request-smuggling-via-crlf-injection.md">HTTP/2 Request Smuggling via CRLF Injection</a></td></tr><tr><td><a href="http2-splitting-via-crlf-injection.md">HTTP/2 Request Splitting via CRLF Injection</a></td></tr><tr><td><a href="queue-poisoning-with-h2-te.md">Queue Poisoning with H2.TE</a></td></tr><tr><td><a href="server-side-pause-based-request-smuggling.md">Server-Side Pause-Based Request Smuggling</a></td></tr><tr><td><a href="basic-te-cl-request-smuggling.md">TE.CL HTTP Request Smuggling Vulnerability</a></td></tr><tr><td><a href="te-cl-vulnerability-confirmation-via-differential-responses.md">TE.CL Vulnerability Confirmation via Differential Responses</a></td></tr><tr><td><a href="web-cache-deception-via-http-request-smuggling.md">Web Cache Deception via HTTP Request Smuggling</a></td></tr><tr><td><a href="web-cache-poisoning-via-http-request-smuggling.md">Web Cache Poisoning via HTTP Request Smuggling</a></td></tr><tr><td><a href="web-cache-poisoning-via-http-2-request-tunnelling.md">Web Cache Poisoning via HTTP/2 Request Tunnelling</a></td></tr></tbody></table>
