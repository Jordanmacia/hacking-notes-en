---
description: >-
  Google Dorking techniques for finding indexed sensitive files, exposed panels,
  backups, leaks, and public information during reconnaissance.
icon: google
---

# Google Dorking

Google Dorking uses advanced search operators to find indexed files, exposed admin panels, backups, credentials, logs, and other sensitive information.

{% hint style="info" %}
There are a wide variety of methods for discovering information exposed on websites via Google. Here is a series of examples and techniques useful for this type of research:
{% endhint %}

## Methodology

The maintained catalog of Google dorking and website research tools is available in [Websites and Infrastructure](../hacking-tools/osint/websites-and-infrastructure.md). Use this page for query patterns and investigation workflow.

Replace `target.com` with the authorized domain or scope. For subdomain-wide checks, keep the wildcard form `site:*.target.com`; for a single host, use `site:app.target.com`.

Core operators:

* `site:` limits results to the target domain or host.
* `intext:` searches for text inside indexed pages.
* `intitle:` searches inside page titles.
* `inurl:` searches inside indexed URLs.
* `ext:` or `filetype:` searches for indexed file extensions.

## Generic Queries

Use these to find indexed errors, debugging artifacts, admin paths, environment names, and common disclosure indicators.

```text
site:*.target.com intext:uncaught
site:*.target.com intext:error
site:*.target.com intext:parameter
site:*.target.com intext:missing
site:*.target.com intext:"stack trace"
site:*.target.com intext:php
site:*.target.com intext:jsp
site:*.target.com intext:asp
site:*.target.com intext:include_path
site:*.target.com intext:undefined
site:*.target.com intext:sql
site:*.target.com intext:invalid
site:*.target.com intext:exception
site:*.target.com intext:fatal
site:*.target.com intext:CONFIG
site:*.target.com intext:login
site:*.target.com intitle:"index of"
site:*.target.com inurl:prod
site:*.target.com inurl:&
site:*.target.com inurl:dev
site:*.target.com inurl:staging
site:*.target.com inurl:stg
site:*.target.com inurl:debug
site:*.target.com inurl:admin
site:*.target.com inurl:internal
```

## Apache Services

Use these to identify default pages, exposed status pages, Tomcat instances, Solr admin panels, and directory listings associated with Apache services.

```text
site:*.target.com intitle:"apache tomcat/"
site:*.target.com "Apache Tomcat examples"
site:*.target.com intext:"apache"
site:*.target.com intitle:"Solr Admin"
site:*.target.com intext:"This is the default welcome page used to test the correct operation of the Apache2 server"
site:*.target.com intitle:"index of" "powered by apache "
site:*.target.com intext:"Apache server status for"
site:*.target.com intitle:"Apache2 Ubuntu Default Page: It works"
site:*.target.com intitle:"WAMPSERVER homepage" "Server Configuration" "Apache Version"
site:*.target.com intitle:"Test Page for the Apache HTTP Server"
```

## Files

Use these to find indexed source files, backups, logs, configuration files, keys, exports, calendars, and structured data files. Prioritize manual validation and avoid downloading or using sensitive data outside the rules of engagement.

```text
site:*.target.com ext:txt
site:*.target.com ext:php
site:*.target.com ext:php5
site:*.target.com ext:phtml
site:*.target.com ext:xhtml
site:*.target.com ext:key
site:*.target.com ext:pem
site:*.target.com ext:ovpn
site:*.target.com ext:log
site:*.target.com ext:asp
site:*.target.com ext:aspx
site:*.target.com ext:jsp
site:*.target.com ext:dat
site:*.target.com ext:yml
site:*.target.com ext:bak
site:*.target.com ext:zip
site:*.target.com ext:yaml
site:*.target.com ext:json
site:*.target.com ext:xml
site:*.target.com ext:env
site:*.target.com ext:conf
site:*.target.com ext:ini
site:*.target.com ext:cfg
site:*.target.com ext:cgi
site:*.target.com ext:ccm
site:*.target.com ext:sql
site:*.target.com ext:cdx
site:*.target.com ext:ics
```

## GraphQL Queries

Use these to discover indexed GraphQL error responses, validation messages, and authorization-related API traces.

```text
site:*.target.com intext:"GRAPHQL_PARSE_FAILED"
site:*.target.com intext:"GRAPHQL_VALIDATION_FAILED"
site:*.target.com intext:"BAD_USER_INPUT"
site:*.target.com intext:"UNAUTHENTICATED"
site:*.target.com intext:"FORBIDDEN"
site:*.target.com intext:"PERSISTED_QUERY_NOT_FOUND"
site:*.target.com intext:"PERSISTED_QUERY_NOT_SUPPORTED"
site:*.target.com intext:"INTERNAL_SERVER_ERROR"
```

## Quick Workflow

1. Start broad with `site:*.target.com` and generic error queries.
2. Pivot into technology-specific checks such as Apache, Tomcat, Solr, PHP, ASP.NET, JSP, or GraphQL.
3. Search for indexed file types that commonly expose backups, logs, configuration, or keys.
4. Document the exact query, result URL, timestamp, and why the exposure matters.
5. Validate impact only within the authorized scope and rules of engagement.
