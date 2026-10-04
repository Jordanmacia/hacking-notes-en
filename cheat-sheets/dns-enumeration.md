---
title: DNS Enumeration
description: >-
  DNS record inspection, authoritative queries, zone-transfer checks, reverse lookups, and split-horizon comparisons.
icon: code-branch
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

# DNS Enumeration

## DNS Enumeration — Cheat Sheet

{% hint style="info" %}
**What is DNS Enumeration?**

DNS enumeration maps a domain's records and the servers that answer for it. Record absence, resolver caching, delegation, and split-horizon DNS affect results; query types and resolver choice should be recorded with each observation.
{% endhint %}

<details open>

<summary>Record Inventory</summary>

{% code title="Inspect IPv4 and IPv6 addresses" overflow="wrap" %}
```bash
dig example.test A +noall +answer
dig example.test AAAA +noall +answer
```
{% endcode %}

{% code title="Identify authoritative nameservers" overflow="wrap" %}
```bash
dig example.test NS +noall +answer
```
{% endcode %}

{% code title="Inspect mail exchangers" overflow="wrap" %}
```bash
dig example.test MX +noall +answer
```
{% endcode %}

{% code title="Read TXT policy records" overflow="wrap" %}
```bash
dig example.test TXT +noall +answer
dig _dmarc.example.test TXT +noall +answer
```
{% endcode %}

{% code title="Inspect the zone SOA" overflow="wrap" %}
```bash
dig example.test SOA +noall +answer
```
{% endcode %}

</details>

<details open>

<summary>Delegation and Resolver Behavior</summary>

{% code title="Query an explicit DNS server" overflow="wrap" %}
```bash
dig @192.0.2.53 portal.example.test A
```
{% endcode %}

{% code title="Request a TCP response" overflow="wrap" %}
```bash
dig +tcp @192.0.2.53 example.test TXT
```
{% endcode %}

Tracing contacts the delegation chain; it does not use an internal resolver's private zone.

{% code title="Trace a public delegation" overflow="wrap" %}
```bash
dig +trace example.com NS
```
{% endcode %}

{% code title="Compare internal and public views" overflow="wrap" %}
```bash
dig @192.0.2.53 portal.example.test A
dig @198.51.100.53 portal.example.test A
```
{% endcode %}

{% code title="Look up a reverse pointer" overflow="wrap" %}
```bash
dig -x 192.0.2.20 +noall +answer
```
{% endcode %}

</details>

<details open>

<summary>Service Records and Zone Checks</summary>

{% code title="Locate directory service records" overflow="wrap" %}
```bash
dig _ldap._tcp.dc._msdcs.example.test SRV +noall +answer
```
{% endcode %}

{% code title="Locate Kerberos service records" overflow="wrap" %}
```bash
dig _kerberos._tcp.example.test SRV +noall +answer
```
{% endcode %}

A successful transfer discloses zone contents; a refusal is the usual restricted behavior.

{% code title="Request a zone transfer from an authoritative server" overflow="wrap" %}
```bash
dig @192.0.2.53 example.test AXFR
```
{% endcode %}

{% code title="Check wildcard names explicitly" overflow="wrap" %}
```bash
dig probe-7f53.example.test A
dig probe-9b21.example.test A
```
{% endcode %}

Inspect status and authority data; NXDOMAIN and a successful empty answer mean different things.

{% code title="Observe a full negative response" overflow="wrap" %}
```bash
dig missing-7f53.example.test A
```
{% endcode %}

</details>
