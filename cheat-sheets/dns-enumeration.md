---
title: "DNS Enumeration Cheat Sheet: dig, Zone Transfers and Records"
description: >-
  DNS enumeration commands for records, zone transfers, subdomains, reverse lookups, mail policies, DNSSEC and zone walking with dig and related tools.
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
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# DNS Enumeration Cheat Sheet: dig, Zone Transfers and Records

## DNS Enumeration — Cheat Sheet

{% hint style="info" %}
**What is DNS Enumeration?**

DNS enumeration maps a domain's records and the servers that answer for it. Record absence, resolver caching, delegation, and split-horizon DNS affect results; query types and resolver choice should be recorded with each observation.
{% endhint %}

<details open>

<summary>Record Queries with dig</summary>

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

{% code title="absence of CAA = any CA can issue" overflow="wrap" %}
```bash
dig example.com CAA +short
```
{% endcode %}

{% code title="RFC 8482: many resolvers now refuse/HINFO ANY" overflow="wrap" %}
```bash
dig example.com ANY @8.8.8.8
```
{% endcode %}

</details>

<details open>

<summary>host &amp; nslookup Quick Lookups</summary>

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

</details>

<details open>

<summary>Zone Transfers (AXFR / IXFR)</summary>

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

</details>

<details open>

<summary>Subdomain Brute Force</summary>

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

<summary>Reverse DNS &amp; Netblock Sweeps</summary>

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

{% code title="-sL = no probes, pure rDNS; very stealthy" overflow="wrap" %}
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

<summary>Mail, SPF, DMARC &amp; DKIM</summary>

{% code title="include: lines reveal mail vendors and infra" overflow="wrap" %}
```bash
dig +short TXT example.com | grep -i spf
```
{% endcode %}

{% code title="p=none = spoofable; rua= shows report mailbox" overflow="wrap" %}
```bash
dig +short TXT _dmarc.example.com
```
{% endcode %}

{% code title="guess selectors from headers of received mail" overflow="wrap" %}
```bash
dig +short TXT selector1._domainkey.example.com
```
{% endcode %}

{% code title="BIMI presence implies p=quarantine/reject" overflow="wrap" %}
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

<summary>DNSSEC, Caching &amp; Zone Walking</summary>

{% code title="no DNSKEY = unsigned zone, spoofable cache" overflow="wrap" %}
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
