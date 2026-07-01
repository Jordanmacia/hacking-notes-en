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

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="attaque-union-extraire-des-donnees-dautres-tables.md">UNION Attack to Extract Data from Other Tables</a></td></tr><tr><td><a href="attaque-union-extraire-plusieurs-valeurs-dans-une-seule-colonne.md">UNION Attack to Extract Multiple Values in One Column</a></td></tr><tr><td><a href="attaque-union-trouver-la-colonne-compatible-texte.md">UNION Attack to Find a Text-Compatible Column</a></td></tr><tr><td><a href="contournement-des-filtres-avec-codage-xml-dans-les-injections-sql.md">SQL Injection Filter Bypass with XML Encoding</a></td></tr><tr><td><a href="bypass-de-login-par-injection-sql.md">SQL Injection Login Bypass</a></td></tr><tr><td><a href="determination-du-nombre-de-colonnes-attaque-union.md">UNION Attack Column Count Detection</a></td></tr><tr><td><a href="enumeration-de-bases-de-donnees-non-oracle.md">Enumeration of Non-oracle Databases</a></td></tr><tr><td><a href="enumeration-de-la-base-de-donnees-oracle.md">List of the Oracle Database</a></td></tr><tr><td><a href="exfiltration-de-donnees-via-canal-oob-en-injection-sql.md">SQL Injection Data Exfiltration via OOB Channel</a></td></tr><tr><td><a href="identification-du-sgbd-et-de-sa-version-mysql-mssql-postgresql.md">DBMS Version Detection (MySQL, MSSQL, PostgreSQL)</a></td></tr><tr><td><a href="identification-du-sgbd-et-de-sa-version-oracle.md">Oracle DBMS Version Detection</a></td></tr><tr><td><a href="injection-sql-basee-sur-des-erreurs-visibles.md">Error-Based SQL Injection</a></td></tr><tr><td><a href="injection-sql-aveugle-a-reponses-conditionnelles.md">Blind SQL Injection with Conditional Responses</a></td></tr><tr><td><a href="injection-sql-aveugle-par-delai-exfiltration.md">Time-Based Blind SQL Injection Data Exfiltration</a></td></tr><tr><td><a href="injection-sql-aveugle-par-delais-time-based.md">Time-Based Blind SQL Injection</a></td></tr><tr><td><a href="injection-sql-aveugle-par-erreurs-conditionnelles.md">Blind SQL Injection with Conditional Errors</a></td></tr><tr><td><a href="injection-sql-aveugle-interaction-out-of-band-oob.md">Blind SQL Injection with Out-of-Band Interaction</a></td></tr><tr><td><a href="injection-sql-dans-la-clause-where.md">SQL Injection in Clause Where</a></td></tr></tbody></table>
