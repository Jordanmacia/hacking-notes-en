---
description: >-
  DOM XSS, DOM clobbering, Web Messages, open redirects, cookie manipulation, sinks, and sources.
icon: code-branch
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
# DOM Vulnerabilities

DOM Vulnerabilities notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

DOM XSS, DOM clobbering, Web Messages, open redirects, cookie manipulation, sinks, and sources.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="bypass-des-filtres-HTML-par-clobbering-dom.md">HTML Filter Bypass via DOM Clobbering</a></td></tr><tr><td><a href="manipulation-des-cookies-via-dom.md">DOM-Based Cookie Manipulation</a></td></tr><tr><td><a href="redirection-ouverte-basee-sur-le-dom.md">DOM-Based Open Redirect</a></td></tr><tr><td><a href="XSS-par-clobbering-dom.md">DOM Clobbering XSS</a></td></tr><tr><td><a href="XSS-dom-via-web-messages.md">XSS DOM via Web Messages</a></td></tr><tr><td><a href="XSS-dom-via-web-messages-et-URL-JavaScript.md">XSS DOM via Web Messages Et URL JavaScript</a></td></tr><tr><td><a href="XSS-dom-avec-web-messages-et-json.parse.md">XSS DOM with Web Messages and json.parse</a></td></tr></tbody></table>
