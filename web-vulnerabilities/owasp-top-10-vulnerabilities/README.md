---
description: >-
  OWASP Top 10 Vulnerabilities notes for web application penetration testing, exploitation workflow, payload validation, impact review, and remediation context.
icon: shield-halved
hidden: false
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
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# OWASP Top 10 Vulnerabilities

Organized OWASP-style notes for injection, cross-site attacks, SSRF, file inclusion, template injection, and XML parser abuse.

## Injection

* [SQL Injection (SQLi)](vulnerability-sql-injection-sqli/README.md)
* [XML External Entity Injection (XXE)](vulnerability-xml-external-entity-injection-xxe/README.md)
* [Server-Side Template Injection (SSTI)](vulnerability-server-side-template-injection-ssti/README.md)
* [Client-Side Template Injection (CSTI)](vulnerability-client-side-template-injection-csti/README.md)

## Cross-Site Attacks

* [Cross-Site Scripting (XSS)](vulnerability-cross-site-scripting-xss.md)
* [XSS Techniques](xss-techniques-pentesting-web.md)
* [XSS Session Cookie Stealing](xss-session-cookie-stealing.md)
* [XSS Source Code Theft](xxs-source-code-theft.md)
* [Cross-Site Request Forgery (CSRF)](vulnerability-cross-site-request-forgery-csrf/README.md)

## Server-Side Request Forgery

* [Server-Side Request Forgery (SSRF)](vulnerability-server-side-request-forgery-ssrf.md)
* [SSRF API](ssrf-api-pentesting-web.md)
* [SSRF Curl](ssrf-curl-pentesting-web.md)
* [SSRF Email](ssrf-email-pentesting-web.md)
* [SSRF Wfuzz](ssrf-wfuzz-pentesting-web.md)

## File Inclusion

* [Local File Inclusion (LFI)](vulnerability-local-file-inclusion-lfi/README.md)
* [LFI to Remote Code Execution](vulnerability-local-file-inclusion-to-remote-code-execution-lfi-to-rce/README.md)
* [Remote File Inclusion (RFI)](vulnerability-remote-file-inclusion-rfi/README.md)
