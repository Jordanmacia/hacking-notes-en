---
description: >-
  Discovery and enumeration tools for DNS, service assessment, vulnerability
  scanning, exposed Git repositories, subdomains, web profiling, wireless
  sensing, and attack surface mapping.
icon: magnifying-glass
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
  - discovery
  - enumeration
  - dns-enumeration
  - service-enumeration
  - nessus
  - git-dumper
  - subdomains
  - web-profiling
  - wireless
  - wifi-sensing
---

# Discovery and Enumeration Tools

Use this category to map target exposure: DNS records, subdomains, network services, vulnerability scan results, exposed Git repositories, wireless sensing research, and web technology signals.

## Tools and Resources

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Nessus</h4></td><td>Nessus vulnerability scanning notes for network, host, service, application, and operating system assessment.</td><td><a href="nessus-scan-network-and-system.md">nessus-scan-network-and-system.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>DNS Enumeration</h4></td><td>DNS enumeration tooling notes for passive DNS discovery, subdomain enumeration, DNS records, zone transfer checks, dnsrecon, dnsenum, DNSDumpster, brute forcing, host discovery, and reconnaissance workflows.</td><td><a href="dns-enumeration/">dns-enumeration</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>Network Service Assessment Tools</h4></td><td>Network service assessment tools for SMB, Kerberos, LDAP, SNMP, NFS, RPC, authentication testing, and Windows or Active Directory service enumeration.</td><td><a href="network-service-assessment-tools.md">network-service-assessment-tools.md</a></td></tr><tr><td><h3><i class="fa-wifi" style="color:$primary;">:wifi:</i></h3></td><td><h4>RuView WiFi Sensing</h4></td><td>RuView notes for WiFi CSI sensing, ESP32 setup, simulated demos, presence detection, movement research, and privacy-aware validation.</td><td><a href="ruview-wifi-sensing.md">ruview-wifi-sensing.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$primary;">:code-branch:</i></h3></td><td><h4>Git-Dumper</h4></td><td>Git-Dumper notes for recovering exposed .git directories and reviewing leaked repository history during web assessments.</td><td><a href="git-dumper.md">git-dumper.md</a></td></tr></tbody></table>

### Workflow

1. Start with passive discovery and DNS context.
2. Validate exposed services and technology signals with targeted enumeration.
3. Run scanners only where scope and authorization are clear.
4. Confirm high-impact findings manually before reporting.
5. Keep raw output, versions, timestamps, and evidence paths.
