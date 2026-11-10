---
title: "SQL Injection in the WHERE Clause | PortSwigger"
description: >-
  SQL Injection in the WHERE Clause notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# SQL Injection in the WHERE Clause

### SQL Injection Vulnerability in WHERE Clause Allowing Retrieval of Hidden Data

{% embed URL="https://portswigger.net/web-security/SQL-injection/lab-retrieve-hidden-data" %}

* **Background / Vulnerability:** Category filter vulnerable to SQL injection. The typical request executed on the server:/
`SELECT * FROM products WHERE category = 'Gifts' AND released = 1`
* **Objective of attack (lab):**force the display of one or more unpublished products (`released = 0`).
* **Vulnerable parameter:** `category` (product filter).
* **Concept proof (payload provided):**

```sql
test' or category='Lifestyle' and released=0-- -
```

*   Short interpretation:  the payload modifies the WHERE condition to include entries where `category='Lifestyle' AND released=0`, bypassing the `released = 1` constraint.
* **Expected result:** the page returns and displays products corresponding to `released = 0` (unpublished products).
* **Impact:** disclosure of masked elements, potential exfiltration of sensitive data, circumvention of business logic (not intended for the public).
