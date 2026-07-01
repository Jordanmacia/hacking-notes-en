---
description: >-
  SQL injection, UNION attacks, blind SQLi, error-based SQLi, time-based SQLi, OOB exfiltration, and DBMS enumeration.
icon: database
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
# SQL Injection

SQL Injection notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

SQL injection, UNION attacks, blind SQLi, error-based SQLi, time-based SQLi, OOB exfiltration, and DBMS enumeration.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="blind-sql-injection-by-conditional-errors.md">Blind SQL Injection by Conditional Errors</a></td></tr><tr><td><a href="blind-sql-injection-by-delays-time-based.md">Blind SQL Injection by Delays Time Based</a></td></tr><tr><td><a href="blind-sql-injection-with-conditional-responses.md">Blind SQL Injection with Conditional Responses</a></td></tr><tr><td><a href="bypass-de-login-par-injection-sql.md">SQL Injection Login Bypass</a></td></tr><tr><td><a href="bypassing-filters-with-xml-encoding-in-sql-injections.md">Bypassing Filters with XML Encoding in SQL Injections</a></td></tr><tr><td><a href="data-exfiltration-via-oob-channel-in-sql-injection.md">Data Exfiltration via OOB String in SQL Injection</a></td></tr><tr><td><a href="database-enumeration-non-oracle.md">Database Enumeration Non Oracle</a></td></tr><tr><td><a href="database-enumeration-oracle.md">Database Enumeration Oracle</a></td></tr><tr><td><a href="delay-blind-sql-injection-exfiltration.md">Delay Blind SQL Injection Exfiltration</a></td></tr><tr><td><a href="determining-the-number-of-columns-union-attack.md">Determining the Number of Columns Union Attack</a></td></tr><tr><td><a href="identification-du-sgbd-et-de-sa-version-mysql-mssql-postgresql.md">DBMS Version Detection (MySQL, MSSQL, PostgreSQL)</a></td></tr><tr><td><a href="identification-of-the-dbms-and-its-version-oracle.md">Identification of the DBMS and Its Version Oracle</a></td></tr><tr><td><a href="sql-injection-based-on-visible-errors.md">SQL Injection Based on Visible Errors</a></td></tr><tr><td><a href="injection-sql-aveugle-interaction-out-of-band-oob.md">Blind SQL Injection with Out-of-Band Interaction</a></td></tr><tr><td><a href="injection-sql-dans-la-clause-where.md">SQL Injection in Clause Where</a></td></tr><tr><td><a href="union-attack-extract-data-from-other-tables.md">Union Attack Extract Data from Other Tables</a></td></tr><tr><td><a href="union-attack-extract-multiple-values-into-a-single-column.md">Union Attack Extract Multiple Values Into a Single Column</a></td></tr><tr><td><a href="union-attack-find-text-compatible-column.md">Union Attack Find Text Compatible Column</a></td></tr></tbody></table>
