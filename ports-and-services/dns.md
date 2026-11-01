---
title: "DNS Cheat Sheet: Records, Zone Transfers and AD Discovery"
description: "DNS records, reverse lookups, zone transfers, hostname discovery and Active Directory SRV queries."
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

<p><i class="fa-globe" style="color:blue;">:globe:</i> <strong>53/TCP &amp; UDP</strong></p>

**Port details:** 53/UDP and TCP

## Quick start

{% code title="Query the selected nameserver" overflow="wrap" %}
```bash
TARGET=192.0.2.10
DOMAIN=lab.example

dig @"$TARGET" "$DOMAIN" SOA +noall +answer
dig @"$TARGET" "$DOMAIN" NS +noall +answer
```
{% endcode %}


Examples below also include Windows tools, client-console instructions and optional alternatives. Replace illustrative addresses, domains and credentials before use. Blocks labeled **Reference template** need completion; they are not ready-to-run shell commands.

<details open>

<summary>Useful records and reverse lookups</summary>

Use discovered hostnames for TLS and Kerberos. SRV records also reveal the actual service port.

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

{% code title="+short is the fastest way to grab just the IP" overflow="wrap" %}
```bash
dig example.com A +short
```
{% endcode %}

{% code title="always check v6; firewall rules often differ" overflow="wrap" %}
```bash
dig example.com AAAA +short
```
{% endcode %}

{% code title="reveals Google/O365/Proofpoint and on-prem MTAs" overflow="wrap" %}
```bash
dig example.com MX +short
```
{% endcode %}

{% code title="enumerate NS before attempting AXFR" overflow="wrap" %}
```bash
dig example.com NS +short
```
{% endcode %}

{% code title="SaaS verification strings fingerprint the stack" overflow="wrap" %}
```bash
dig example.com TXT +short
```
{% endcode %}

{% code title="serial tells you when the zone last changed" overflow="wrap" %}
```bash
dig example.com SOA +multiline
```
{% endcode %}

{% code title="Inspect CAA certificate-authority restrictions" overflow="wrap" %}
```bash
dig example.com CAA +short
```
{% endcode %}

{% code title="RFC 8482: many resolvers now refuse/HINFO ANY" overflow="wrap" %}
```bash
dig example.com ANY @8.8.8.8
```
{% endcode %}

{% code title="concise alternative to dig for a fast overview" overflow="wrap" %}
```bash
host -a example.com
```
{% endcode %}

{% code title="trailing arg overrides /etc/resolv.conf" overflow="wrap" %}
```bash
host -t mx example.com 1.1.1.1
```
{% endcode %}

{% code title="quick PTR check without crafting in-addr.arpa" overflow="wrap" %}
```bash
host 93.184.216.34
```
{% endcode %}

{% code title="use when dig/host aren&#x27;t installed on the box" overflow="wrap" %}
```bash
nslookup -type=any example.com
```
{% endcode %}

{% code title="Windows pivot recon often relies on nslookup" overflow="wrap" %}
```bash
nslookup -type=mx example.com 8.8.8.8
```
{% endcode %}

{% code title="debug surfaces CNAME chains and authority NS" overflow="wrap" %}
```bash
nslookup -debug example.com
```
{% endcode %}

{% code title="one-liner AXFR; lists every record if allowed" overflow="wrap" %}
```bash
host -l example.com ns1.example.com
```
{% endcode %}

{% code title="PTR names often leak naming conventions" overflow="wrap" %}
```bash
dig -x 93.184.216.34 +short
```
{% endcode %}

{% code title="useful when scripting reverse sweeps by hand" overflow="wrap" %}
```bash
dig +short PTR 34.216.184.93.in-addr.arpa
```
{% endcode %}

{% code title="maps live hosts and naming across a netblock" overflow="wrap" %}
```bash
for ip in 93.184.216.{1..254}; do echo "$ip $(dig +short -x $ip)"; done | grep -v '^.* $'
```
{% endcode %}

{% code title="accepts CIDR or start-end IP ranges" overflow="wrap" %}
```bash
dnsrecon -r 93.184.216.0/24
```
{% endcode %}

{% code title="List addresses and request reverse DNS names" overflow="wrap" %}
```bash
nmap -sL 93.184.216.0/24
```
{% endcode %}

{% code title="fast bulk PTR resolution for large ranges" overflow="wrap" %}
```text
prips 93.184.216.0/24 | hakrevdns -t 50
```
{% endcode %}

</details>

<details open>

<summary>Zone transfers and targeted hostname discovery</summary>

AXFR uses TCP: try each authoritative nameserver. Failed transfers do not rule out subdomains. Compare wordlist hits with random names to detect wildcard records.

{% code title="Attempt an AXFR zone transfer" overflow="wrap" %}
```bash
dig @"$TARGET" "$DOMAIN" AXFR
```
{% endcode %}

{% code title="Resolve a small list of relevant hostnames" overflow="wrap" %}
```bash
while IFS= read -r name; do
  dig @"$TARGET" "$name.$DOMAIN" A +noall +answer
done < names.txt
```
{% endcode %}

{% code title="the classic misconfig; try every NS, not just ns1" overflow="wrap" %}
```bash
dig AXFR example.com @ns1.example.com
```
{% endcode %}

{% code title="secondaries frequently lag the primary&#x27;s ACLs" overflow="wrap" %}
```bash
for ns in $(dig +short NS example.com); do dig AXFR example.com @$ns; done
```
{% endcode %}

{% code title="use a serial below the current SOA to force diff" overflow="wrap" %}
```bash
dig IXFR=2024010101 example.com @ns1.example.com
```
{% endcode %}

{% code title="tries every NS and parses results for you" overflow="wrap" %}
```bash
dnsrecon -d example.com -t axfr
```
{% endcode %}

{% code title="good first-pass tool; AXFR then wordlist" overflow="wrap" %}
```text
fierce --domain example.com
```
{% endcode %}

{% code title="internal resolvers far more often allow AXFR" overflow="wrap" %}
```bash
dig AXFR internal.example.com @10.0.0.53
```
{% endcode %}

{% code title="-t brt = brute; --threads tunes concurrency" overflow="wrap" %}
```bash
dnsrecon -d example.com -D /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -t brt
```
{% endcode %}

{% code title="fast, single-binary; -r sets a custom resolver" overflow="wrap" %}
```bash
gobuster dns -d example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -t 50 -i
```
{% endcode %}

{% code title="supply a fresh public-resolvers list for accuracy" overflow="wrap" %}
```bash
dnsx -d example.com -w wordlist.txt -r resolvers.txt -a -resp -o resolved.txt
```
{% endcode %}

{% code title="best for huge wordlists; trusted pass kills wildcards" overflow="wrap" %}
```bash
puredns bruteforce all.txt example.com -r resolvers.txt --resolvers-trusted trusted.txt
```
{% endcode %}

{% code title="zero-dependency check from any *nix shell" overflow="wrap" %}
```bash
for sub in www mail dev api vpn staging admin git jenkins; do dig +short $sub.example.com; done
```
{% endcode %}

{% code title="if this resolves, all brute hits need validation" overflow="wrap" %}
```bash
dig +short '*.example.com'
```
{% endcode %}

</details>

<details open>

<summary>TCP and result interpretation</summary>

A UDP timeout or `open|filtered` is inconclusive. Inspect the DNS status; resolving a name does not prove its application is reachable.

{% code title="Repeat an important query over TCP" overflow="wrap" %}
```bash
dig +tcp @"$TARGET" "$DOMAIN" SOA
```
{% endcode %}

</details>

<details open>

<summary>Mail records and domain policies</summary>

DMARC p=none requests monitoring; spoofing outcome also depends on SPF/DKIM alignment and receiver policy. Missing CAA alone does not let anyone obtain a certificate. BIMI and MTA-STS records need their associated policies to assess their effect.

{% code title="include: lines reveal mail vendors and infra" overflow="wrap" %}
```bash
dig +short TXT example.com | grep -i spf
```
{% endcode %}

{% code title="Inspect DMARC monitoring and reporting policy" overflow="wrap" %}
```bash
dig +short TXT _dmarc.example.com
```
{% endcode %}

{% code title="guess selectors from headers of received mail" overflow="wrap" %}
```bash
dig +short TXT selector1._domainkey.example.com
```
{% endcode %}

{% code title="Inspect BIMI records alongside DMARC policy" overflow="wrap" %}
```bash
dig +short TXT default._bimi.example.com
```
{% endcode %}

{% code title="also try _sip, _ldap, _kerberos for AD/VoIP" overflow="wrap" %}
```bash
dig +short SRV _autodiscover._tcp.example.com
```
{% endcode %}

{% code title="missing MTA-STS allows downgrade interception" overflow="wrap" %}
```bash
dig +short TXT _mta-sts.example.com && dig +short TXT _smtp._tls.example.com
```
{% endcode %}

</details>

<details open>

<summary>DNSSEC, caching and zone walking</summary>

Use DNSSEC-aware tools and a trusted validating resolver. A missing DNSKEY answer may reflect the queried zone or server; a DNS response alone does not establish cache poisoning. NSEC and NSEC3 walking depend on the published denial-of-existence mechanism.

{% code title="Query the zone DNSSEC key records" overflow="wrap" %}
```bash
dig example.com DNSKEY +short
```
{% endcode %}

{% code title="ad flag in the header = validated by resolver" overflow="wrap" %}
```bash
dig example.com +dnssec
```
{% endcode %}

{% code title="NSEC chains enable full zone walking" overflow="wrap" %}
```bash
dig nonexistent.example.com NSEC +short
```
{% endcode %}

{% code title="or use ldns-walk / nsec3map for NSEC3 hashes" overflow="wrap" %}
```text
nsec3walker example.com
```
{% endcode %}

{% code title="distinguishes authoritative answers from cache" overflow="wrap" %}
```bash
dig example.com A @ns1.example.com +norecurse
```
{% endcode %}

{% code title="also try hostname.bind / id.server CHAOS TXT" overflow="wrap" %}
```bash
dig version.bind CHAOS TXT @ns1.example.com
```
{% endcode %}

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
