---
title: "DNS Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Query the target nameserver for hostnames, mail systems and domain controllers, then check whether it exposes an entire zone."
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
# DNS

**Default ports:** 53/UDP and TCP

Query the target nameserver for hostnames, mail systems and domain controllers, then check whether it exposes an entire zone.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
DOMAIN=lab.example
```
{% endcode %}


{% code title="Query the selected nameserver" overflow="wrap" %}
```bash
dig @"$TARGET" "$DOMAIN" SOA +noall +answer
dig @"$TARGET" "$DOMAIN" NS +noall +answer
```
{% endcode %}


<details open>

<summary>Useful records and reverse lookups</summary>

{% code title="Find addresses and mail routing" overflow="wrap" %}
```bash
dig @"$TARGET" "$DOMAIN" A +short
dig @"$TARGET" "$DOMAIN" MX +short
dig @"$TARGET" -x "$TARGET" +short
```
{% endcode %}


{% code title="Locate Active Directory services" overflow="wrap" %}
```bash
dig @"$TARGET" "_ldap._tcp.dc._msdcs.$DOMAIN" SRV +short
dig @"$TARGET" "_kerberos._tcp.$DOMAIN" SRV +short
```
{% endcode %}


Use the returned hostnames for TLS, LDAP and Kerberos. SRV answers can reveal service ports that differ from defaults.

</details>

<details open>

<summary>Zone transfers and targeted hostname discovery</summary>

{% code title="Attempt an AXFR zone transfer" overflow="wrap" %}
```bash
dig @"$TARGET" "$DOMAIN" AXFR
```
{% endcode %}


A successful transfer lists zone records. REFUSED or transfer failure does not mean that no subdomains exist. AXFR uses TCP; try each authoritative nameserver discovered above.

{% code title="Resolve a small list of relevant hostnames" overflow="wrap" %}
```bash
while IFS= read -r name; do
  dig @"$TARGET" "$name.$DOMAIN" A +noall +answer
done < names.txt
```
{% endcode %}


Compare several random names before trusting wordlist hits: wildcard records can make nonexistent names appear valid.

</details>

<details open>

<summary>TCP and result interpretation</summary>

{% code title="Repeat an important query over TCP" overflow="wrap" %}
```bash
dig +tcp @"$TARGET" "$DOMAIN" SOA
```
{% endcode %}


UDP timeout and `open|filtered` are inconclusive. Separate authoritative answers, recursive answers, NXDOMAIN, REFUSED and SERVFAIL. Do not assume that an A record proves the associated application is reachable.

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| No answer with +short | Repeat without `+short` to see status and authority sections. |
| AXFR fails | Check TCP/53, zone spelling, and each authoritative nameserver. |
| Every candidate resolves | Compare random names and inspect wildcard behavior. |

## References and next steps

- [BIND dig reference](https://bind9.readthedocs.io/en/latest/manpages.html#dig-dns-lookup-utility)
- [Nmap UDP interpretation](https://nmap.org/book/scan-methods-udp-scan.html)
- [DNS in an AD chain: Intelligence](../hackthebox/windows-medium/intelligence.md)
- [Extended DNS reference](../cheat-sheets/dns-enumeration.md)
