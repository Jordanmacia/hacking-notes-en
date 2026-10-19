---
description: >-
  HTTP request smuggling, CL.TE, TE.CL, HTTP/2 desync, front-end bypass,
  tunneling, and cache poisoning.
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
    visible: false
  actions:
    visible: true
  anchors:
    visible: true
tags:
  - http-request-smuggling
  - cl-te
  - te-cl
  - http-2-desync
  - front-end-bypass
  - tunneling
  - and-cache-poisoning
---

# HTTP Request Smuggling

HTTP Request Smuggling notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="access-control-bypass-via-http2-tunneling.md">access-control-bypass-via-http2-tunneling.md</a></td></tr><tr><td><a href="basic-cl-te-request-smuggling.md">basic-cl-te-request-smuggling.md</a></td></tr><tr><td><a href="basic-vulnerability-cl-te.md">basic-vulnerability-cl-te.md</a></td></tr><tr><td><a href="bypass-access-controls-via-http-2-tunneling.md">bypass-access-controls-via-http-2-tunneling.md</a></td></tr><tr><td><a href="capture-queries-from-other-users.md">capture-queries-from-other-users.md</a></td></tr><tr><td><a href="capturing-other-users-requests.md">capturing-other-users-requests.md</a></td></tr><tr><td><a href="cl-0-request-smuggling.md">cl-0-request-smuggling.md</a></td></tr><tr><td><a href="cl-te-vulnerability-confirmation-via-differential-responses.md">cl-te-vulnerability-confirmation-via-differential-responses.md</a></td></tr><tr><td><a href="client-side-desync.md">client-side-desync.md</a></td></tr><tr><td><a href="confirmation-of-a-te-cl-vulnerability-by-differentialcls-responses.md">confirmation-of-a-te-cl-vulnerability-by-differentialcls-responses.md</a></td></tr><tr><td><a href="discovery-of-rewriting-by-the-front-end.md">discovery-of-rewriting-by-the-front-end.md</a></td></tr><tr><td><a href="discovery-of-rewriting-through-the-front-end.md">discovery-of-rewriting-through-the-front-end.md</a></td></tr><tr><td><a href="exploiting-http-smuggling-to-deliver-reflected-xss.md">exploiting-http-smuggling-to-deliver-reflected-xss.md</a></td></tr><tr><td><a href="front-end-security-bypass-via-cl-te.md">front-end-security-bypass-via-cl-te.md</a></td></tr><tr><td><a href="front-end-security-bypass-via-te-cl.md">front-end-security-bypass-via-te-cl.md</a></td></tr><tr><td><a href="h2-cl-request-smuggling.md">h2-cl-request-smuggling.md</a></td></tr><tr><td><a href="http-request-smuggling-by-hiding-the-te-header.md">http-request-smuggling-by-hiding-the-te-header.md</a></td></tr><tr><td><a href="http-request-smuggling-to-deliver-reflected-xss.md">http-request-smuggling-to-deliver-reflected-xss.md</a></td></tr><tr><td><a href="http-2-request-smuggling-via-crlf-injection.md">http-2-request-smuggling-via-crlf-injection.md</a></td></tr><tr><td><a href="http2-splitting-via-crlf-injection.md">http2-splitting-via-crlf-injection.md</a></td></tr><tr><td><a href="queue-poisoning-with-h2-te.md">queue-poisoning-with-h2-te.md</a></td></tr><tr><td><a href="server-side-pause-based-request-smuggling.md">server-side-pause-based-request-smuggling.md</a></td></tr><tr><td><a href="basic-te-cl-request-smuggling.md">basic-te-cl-request-smuggling.md</a></td></tr><tr><td><a href="te-cl-vulnerability-confirmation-via-differential-responses.md">te-cl-vulnerability-confirmation-via-differential-responses.md</a></td></tr><tr><td><a href="web-cache-deception-via-http-request-smuggling.md">web-cache-deception-via-http-request-smuggling.md</a></td></tr><tr><td><a href="web-cache-poisoning-via-http-request-smuggling.md">web-cache-poisoning-via-http-request-smuggling.md</a></td></tr><tr><td><a href="web-cache-poisoning-via-http-2-request-tunnelling.md">web-cache-poisoning-via-http-2-request-tunnelling.md</a></td></tr></tbody></table>
