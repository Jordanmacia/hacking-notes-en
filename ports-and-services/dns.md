---
title: "53 - DNS"
description: "DNS records, zone transfers, hostname discovery and Active Directory service discovery."
icon: globe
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
  tags:
    visible: false
---

# 53 - DNS

<p><i class="fa-globe" style="color:blue;">:globe:</i> <strong>53/TCP &amp; UDP</strong></p>

<details open>

<summary>Records and reverse lookups</summary>

{% code title="Query the target nameserver" overflow="wrap" %}
```bash
TARGET=192.0.2.10
DOMAIN=lab.example

dig @"$TARGET" "$DOMAIN" A +short
dig @"$TARGET" "$DOMAIN" AAAA +short
dig @"$TARGET" "$DOMAIN" NS +short
dig @"$TARGET" "$DOMAIN" SOA +noall +answer
```
{% endcode %}

{% code title="Inspect mail and text records" overflow="wrap" %}
```bash
dig @"$TARGET" "$DOMAIN" MX +short
dig @"$TARGET" "$DOMAIN" TXT +short
dig @"$TARGET" "_dmarc.$DOMAIN" TXT +short
```
{% endcode %}

{% code title="Resolve an address back to a hostname" overflow="wrap" %}
```bash
dig @"$TARGET" -x "$TARGET" +short
```
{% endcode %}

</details>

<details open>

<summary>Zone transfers and hostname discovery</summary>

{% code title="Attempt a zone transfer" overflow="wrap" %}
```bash
dig @"$TARGET" "$DOMAIN" AXFR
```
{% endcode %}

{% code title="Try every authoritative nameserver" overflow="wrap" %}
```bash
for ns in $(dig @"$TARGET" "$DOMAIN" NS +short); do
  dig @"$ns" "$DOMAIN" AXFR
done
```
{% endcode %}

{% code title="Resolve a focused list of names" overflow="wrap" %}
```bash
while IFS= read -r name; do
  dig @"$TARGET" "$name.$DOMAIN" A +noall +answer
done < names.txt
```
{% endcode %}

AXFR uses TCP. Compare candidates with random names to identify wildcard records.

</details>

<details open>

<summary>AD services and TCP queries</summary>

{% code title="Locate LDAP and Kerberos endpoints" overflow="wrap" %}
```bash
dig @"$TARGET" "_ldap._tcp.dc._msdcs.$DOMAIN" SRV +short
dig @"$TARGET" "_kerberos._tcp.$DOMAIN" SRV +short
```
{% endcode %}

{% code title="Repeat a query over TCP" overflow="wrap" %}
```bash
dig +tcp @"$TARGET" "$DOMAIN" SOA
```
{% endcode %}

</details>
