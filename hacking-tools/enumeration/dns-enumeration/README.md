---
description: >-
  DNS enumeration tooling notes for passive DNS discovery, subdomain
  enumeration, DNS records, zone transfer checks, dnsrecon, dnsenum,
  DNSDumpster, brute forcing, host discovery, and reconnaissance wor
icon: network-wired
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
    visible: false
  actions:
    visible: true
tags:
  - dns-enumeration
  - subdomains
  - reconnaissance
  - passive-dns
  - certificate-transparency
  - project-sonar
  - zone-transfer
  - dns-records
  - crtsh
  - censys
  - virustotal
  - dnsdumpster
  - dnsrecon
  - dnsenum
  - subdomain-bruteforce
  - host-discovery
  - attack-surface-mapping
---

# DNS Enumeration

DNS enumeration identifies domains, subdomains, records, name servers, exposed zones, and infrastructure hints before deeper scanning. Use passive sources first, then validate findings with active DNS queries and controlled brute force when the test scope allows it.

## DNS Enumeration Workflow

1. Collect passive DNS data from public sources and certificate transparency datasets.
2. Query common records such as A, AAAA, CNAME, MX, TXT, NS, SOA, and SRV.
3. Check for zone transfer exposure with authorized name servers.
4. Brute force subdomains only when the rules of engagement allow active discovery.
5. Resolve discovered hosts and feed confirmed targets into port scanning and web profiling.

## DNS Tools

<table data-card-size="large" data-column-title-hidden data-view="cards" data-full-width="false" data-search="false"><thead><tr><th>Name</th><th>Description</th><th>Official Link</th><th data-hidden data-card-cover data-type="image">Cover image</th></tr></thead><tbody><tr><td><strong>DNSDumpster</strong></td><td>Passive DNS record and subdomain discovery.</td><td><a href="https://dnsdumpster.com/">https://dnsdumpster.com/</a></td><td><a href="../../../.gitbook/assets/image (428).png">image (428).png</a></td></tr><tr><td><strong>dnsrecon</strong></td><td>DNS enumeration, zone transfers, and subdomain brute forcing.</td><td><a href="https://github.com/darkoperator/dnsrecon">https://github.com/darkoperator/dnsrecon</a></td><td><a href="../../../.gitbook/assets/image (429).png">image (429).png</a></td></tr><tr><td><strong>dnsenum</strong></td><td>DNS brute forcing and domain information gathering.</td><td><a href="https://github.com/fwaeytens/dnsenum">https://github.com/fwaeytens/dnsenum</a></td><td><a href="../../../.gitbook/assets/image (430).png">image (430).png</a></td></tr></tbody></table>

## Passive Sources

| Resource | Description |
| --- | --- |
| [VirusTotal](https://www.virustotal.com/) | URL, domain, passive DNS, and infrastructure relationship analysis. |
| [Censys](https://search.censys.io/) | Search engine for internet-connected hosts, certificates, and exposed services. |
| [crt.sh](https://crt.sh/) | Certificate Transparency search for discovering names present in public TLS certificates. |
| [Project Sonar](https://sonar.omnisint.io/) | Public subdomain, TLD, and reverse DNS lookup endpoints. |
| [Netcraft SearchDNS](https://searchdns.netcraft.com/) | Public hostname and DNS intelligence search. |
