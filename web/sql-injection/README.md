---
description: >-
  SQL injection, UNION attacks, blind SQLi, error-based SQLi, time-based SQLi, OOB exfiltration, and DBMS enumeration.
icon: database
tags:
  - sql-injection
  - union-attacks
  - blind-sqli
  - error-based-sqli
  - time-based-sqli
  - oob-exfiltration
  - and-dbms-enumeration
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
# SQL Injection

SQL Injection notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="blind-sql-injection-with-conditional-errors.md">Blind SQL Injection with Conditional Errors</a></td></tr><tr><td><a href="blind-sql-injection-with-conditional-responses.md">Blind SQL Injection with Conditional Responses</a></td></tr><tr><td><a href="blind-sql-injection-with-oob-interaction.md">Blind SQL Injection with Out-of-Band Interaction</a></td></tr><tr><td><a href="identifying-dbms-version-mysql-mssql-postgresql.md">DBMS Version Detection (MySQL, MSSQL, PostgreSQL)</a></td></tr><tr><td><a href="error-based-sql-injection.md">Error-Based SQL Injection</a></td></tr><tr><td><a href="non-oracle-database-enumeration.md">Non-Oracle Database Enumeration</a></td></tr><tr><td><a href="database-enumeration-on-oracle.md">Oracle Database Enumeration</a></td></tr><tr><td><a href="oracle-dbms-version-detection.md">Oracle DBMS Version Detection</a></td></tr><tr><td><a href="sql-injection-data-exfiltration-via-oob-channel.md">SQL Injection Data Exfiltration via OOB String</a></td></tr><tr><td><a href="sql-injection-filter-bypass-via-xml-encoding.md">SQL Injection Filter Bypass with XML Encoding</a></td></tr><tr><td><a href="sql-injection-in-where-clause.md">SQL Injection in the WHERE Clause</a></td></tr><tr><td><a href="sql-injection-login-bypass.md">SQL Injection Login Bypass</a></td></tr><tr><td><a href="time-based-blind-sql-injection.md">Time-Based Blind SQL Injection</a></td></tr><tr><td><a href="blind-sql-injection-with-time-delay-and-exfiltration.md">Time-Based Blind SQL Injection Data Exfiltration</a></td></tr><tr><td><a href="union-attack-determining-number-of-columns.md">UNION Attack Column Count Detection</a></td></tr><tr><td><a href="union-attack-retrieving-data-from-other-tables.md">UNION Attack to Extract Data from Other Tables</a></td></tr><tr><td><a href="union-attack-to-extract-multiple-values-in-one-column.md">UNION Attack to Extract Multiple Values in One Column</a></td></tr><tr><td><a href="union-attack-to-find-a-text-compatible-column.md">UNION Attack to Find a Text-Compatible Column</a></td></tr></tbody></table>
