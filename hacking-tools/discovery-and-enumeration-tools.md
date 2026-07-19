---
description: >-
  Discovery and enumeration tools for DNS, service assessment, vulnerability
  scanning, exposed Git repositories, subdomains, web profiling, and attack
  surface mapping.
icon: magnifying-glass
tags:
  - discovery
  - enumeration
  - dns-enumeration
  - service-enumeration
  - nessus
  - git-dumper
  - subdomains
  - web-profiling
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

# Discovery and Enumeration Tools

Use this category to map target exposure: DNS records, subdomains, network services, vulnerability scan results, exposed Git repositories, and web technology signals.

## Tools and Resources

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Nessus</h4></td><td>Network and system vulnerability scanning with evidence-focused validation.</td><td><a href="nessus-scan-network-and-system.md">nessus-scan-network-and-system.md</a></td></tr><tr><td><h3><i class="fa-earth-americas" style="color:$primary;">:earth-americas:</i></h3></td><td><h4>DNS Enumeration</h4></td><td>DNS records, zones, hosts, subdomains, and public infrastructure discovery.</td><td><a href="dns-enumeration">dns-enumeration</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>Network Service Assessment Tools</h4></td><td>SMB, Kerberos, LDAP, SNMP, NFS, RPC, and authentication testing utilities.</td><td><a href="network-service-assessment-tools.md">network-service-assessment-tools.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$primary;">:code-branch:</i></h3></td><td><h4>Git-Dumper</h4></td><td>Recovery and review of exposed Git repositories on web targets.</td><td><a href="git-dumper.md">git-dumper.md</a></td></tr></tbody></table>

## Workflow

1. Start with passive discovery and DNS context.
2. Validate exposed services and technology signals with targeted enumeration.
3. Run scanners only where scope and authorization are clear.
4. Confirm high-impact findings manually before reporting.
5. Keep raw output, versions, timestamps, and evidence paths.
