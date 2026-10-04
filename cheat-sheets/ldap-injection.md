---
title: LDAP Injection
description: >-
  LDAP filter-shape probes, wildcard matching, boolean filters, and RFC 4515 escaping for search-value injection contexts.
icon: address-book
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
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
  anchors:
    visible: true
---

# LDAP Injection

## LDAP Injection — Filters & Search Values

{% hint style="info" %}
**What is LDAP Injection?**

LDAP injection occurs when input changes an LDAP search filter's syntax. A filter is a parenthesized expression with its own boolean operators and escaping rules; distinguished names use a different grammar. Wildcards in a value can widen a search even when input cannot break out of its containing filter.
{% endhint %}

<details open>

<summary>Value-Level Wildcards</summary>

These inputs assume a search shaped as (uid=INPUT). A wildcard is an LDAP substring or presence operator, not a SQL wildcard.

{% code title="Exact account-name control" overflow="wrap" %}
```text
demo
```
{% endcode %}

{% code title="Presence wildcard" overflow="wrap" %}
```text
*
```
{% endcode %}

In (uid=*), this matches entries with a uid attribute.

{% code title="Prefix matching" overflow="wrap" %}
```text
demo*
```
{% endcode %}

{% code title="Suffix matching" overflow="wrap" %}
```text
*demo
```
{% endcode %}

{% code title="Contains matching" overflow="wrap" %}
```text
*demo*
```
{% endcode %}

{% code title="Known non-matching control" overflow="wrap" %}
```text
NO_SUCH_UID_MARKER_01
```
{% endcode %}

</details>

<details open>

<summary>Full Boolean Filters</summary>

These are complete filters for a filter-accepting endpoint or an LDAP client. They are not values to paste blindly into a single attribute equality.

{% code title="Intersect two conditions" overflow="wrap" %}
```ldap
(&(objectClass=person)(uid=demo))
```
{% endcode %}

{% code title="Select either of two accounts" overflow="wrap" %}
```ldap
(|(uid=demo)(uid=second-demo))
```
{% endcode %}

{% code title="Exclude one account from a class" overflow="wrap" %}
```ldap
(&(objectClass=person)(!(uid=demo)))
```
{% endcode %}

{% code title="Compare present and absent attributes" overflow="wrap" %}
```ldap
(mail=*)
(!(mail=*))
```
{% endcode %}

Submit as separate filters; results depend on directory schema and visibility.

{% code title="Illustrate a widened authentication filter" overflow="wrap" %}
```ldap
(&(uid=*)(userPassword=*))
```
{% endcode %}

Only relevant if the application uses direct password equality in LDAP filters. LDAP bind authentication is a different mechanism and is not bypassed by this filter.

</details>

<details open>

<summary>Syntax Errors & Escaping</summary>

[RFC 4515](https://datatracker.ietf.org/doc/html/rfc4515) uses hexadecimal backslash escapes for special filter-value bytes. This escaping does not substitute for DN escaping.

{% code title="Literal asterisk rather than wildcard" overflow="wrap" %}
```ldap
(uid=demo\2a)
```
{% endcode %}

{% code title="Literal parentheses in a value" overflow="wrap" %}
```ldap
(cn=demo\28test\29)
```
{% endcode %}

{% code title="Literal backslash in a value" overflow="wrap" %}
```ldap
(cn=demo\5ctest)
```
{% endcode %}

{% code title="NUL byte representation" overflow="wrap" %}
```ldap
(description=probe\00marker)
```
{% endcode %}

NUL handling and matching depend on the attribute syntax.

{% code title="Unbalanced filter control" overflow="wrap" %}
```ldap
(uid=demo
```
{% endcode %}

A parser error suggests filter parsing but does not prove input can alter the query.

</details>

<details open>

<summary>Client-Side Verification</summary>

Run queries against the intended directory with its actual base DN and bind requirements. This example prompts for the password instead of storing it in shell history.

{% code title="Execute a bounded directory search" overflow="wrap" %}
```bash
ldapsearch -x -H 'ldaps://directory.example' -D 'cn=reader,dc=example,dc=com' -W -b 'dc=example,dc=com' -s sub -z 10 '(uid=demo)' uid cn
```
{% endcode %}

</details>

