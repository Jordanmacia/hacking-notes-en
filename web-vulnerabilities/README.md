---
description: >-
  Web Vulnerabilities notes for web application penetration testing, exploitation workflow, payload validation, impact review, and remediation context.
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

# Web Vulnerabilities

Structured web vulnerability notes for penetration testing, payload validation, exploitation workflows, impact review, and remediation context.

## Testing Workflow

1. Identify the affected input, parser, trust boundary, or state transition.
2. Reproduce the behavior with the smallest controlled payload.
3. Validate impact with a clear proof path and keep lab-specific values explicit.
4. Record remediation context so the note is useful for exploitation and reporting.

## Vulnerability Categories

* [OWASP Top 10 Vulnerabilities](owasp-top-10-vulnerabilities/README.md)
* [API Abuse](api-attack/README.md)
* [AXFR Zone Transfer](axfr-full-zone-transfer-attack/README.md)
* [CORS Origin Misconfiguration](cors-origin-pentesting-web.md)
* [Cross-Origin Resource Sharing (CORS)](cross-origin-resource-sharing-cors-attack.md)
* [CSS Injection (CSSI)](css-injection-cssi/README.md)
* [Deserialization Attacks](deserialization-attack/README.md)
* [Pickle Deserialization](deserialization-pickle-attack/README.md)
* [YAML Deserialization](deserialization-yaml-attack/README.md)
* [Execution After Redirect (EAR)](execution-after-redirect-ear-attack/README.md)
* [File Upload Attacks](file-upload-attack/README.md)
* [GraphQL Attacks](graphql-attack/README.md)
* [HTTP Header Command Injection](http-header-command-injection/README.md)
* [Insecure Direct Object Reference (IDOR)](insecure-direct-object-reference-idor-attack/README.md)
* [JSON Web Token (JWT) Attacks](json-web-token-jwt-attack/README.md)
* [LaTeX Injection](latex-injection-attack/README.md)
* [LDAP Injection](lightweight-directory-access-protocol-ldap-attack/README.md)
* [Mass Assignment](mass-assignment-attack/README.md)
* [NoSQL Injection](nosql-attack/README.md)
* [Open Redirect Attacks](open-redirect-attack/README.md)
* [Padding Oracle](padding-oracle-attack/README.md)
* [Prototype Pollution](prototype-pollution-attack/README.md)
* [Squid Proxy Attacks](proxys-squid-attack/README.md)
* [Race Condition Attacks](race-condition-attack/README.md)
* [Session Puzzling](session-puzzling-attack/README.md)
* [ShellShock](shellshock-attack/README.md)
* [SQL Truncation](sql-truncation-attack/README.md)
* [Type Juggling](type-juggling-attack/README.md)
* [WebDAV Attacks](webdav-attack/README.md)
* [XPath Injection](xpath-injection-attack/README.md)
