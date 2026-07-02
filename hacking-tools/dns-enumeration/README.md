---
description: >-
  DNS enumeration tooling notes for passive DNS discovery, subdomain enumeration, DNS records, zone transfer checks, dnsrecon, dnsenum, DNSDumpster, brute forcing, host discovery, and reconnaissance workflows.
icon: network-wired
tags:
  - dns-enumeration
  - subdomains
  - reconnaissance
  - passive-dns
  - zone-transfer
  - dns-records
  - dnsdumpster
  - dnsrecon
  - dnsenum
  - subdomain-bruteforce
  - host-discovery
  - attack-surface-mapping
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

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden></th></tr></thead><tbody><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>DNSDumpster</h4></td><td>Passive DNS record and subdomain discovery.</td><td><a href="https://dnsdumpster.com/">DNSDumpster</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>dnsrecon</h4></td><td>DNS enumeration, zone transfers, and subdomain brute forcing.</td><td><a href="https://github.com/darkoperator/dnsrecon">dnsrecon</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>dnsenum</h4></td><td>DNS brute forcing and domain information gathering.</td><td><a href="https://github.com/fwaeytens/dnsenum">dnsenum</a></td></tr></tbody></table>
