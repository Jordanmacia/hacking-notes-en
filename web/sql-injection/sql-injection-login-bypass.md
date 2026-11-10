---
title: "SQL Injection Login Bypass | PortSwigger"
description: >-
  SQL Injection Login Bypass notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# SQL Injection Login Bypass

### SQL Injection Vulnerability Allowing Login Bypass

{% embed URL="https://portswigger.net/web-security/SQL-injection/lab-login-bypass" %}

* **Context / Vulnerability:** Vulnerable connection function to SQL injection. Typical server-side query:/
`SELECT * FROM users WHERE username = 'administrator'--' AND password = ''`
* **Lab objective:** Login as a `administrator` user without knowing the password.
* **Vulnerable parameter:** `username` field (or `password` according to implementation).
* **Concept proof (payload provided):**

```sql
' or 1=1-- -
```

*   Short interpretation:  injects a still true condition (`1=1`) that neutralizes password verification, resulting in authentication as the first returned record (often `administrator`).
* **Example of usage:** send `username` = `' or 1=1-- -` (and leave/put any password) → the WHERE clause becomes true for all lines and the session is opened as a user (often administrator).
* **Expected result:** Successful login as an administrator without valid password.
* **Impact:** total compromise of a privilege account, escalation of access, exposure/ alteration of sensitive data and application control.
