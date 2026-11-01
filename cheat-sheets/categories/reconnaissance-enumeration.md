---
title: Reconnaissance & Enumeration
description: >-
  Cybersecurity reconnaissance and enumeration cheat sheets for subdomains, DNS,
  web content, parameters, exposed Git repositories and network services.
icon: magnifying-glass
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

# Reconnaissance & Enumeration

Use these cybersecurity reconnaissance and enumeration cheat sheets to map an authorized target's attack surface. Find practical commands and workflows for subdomain discovery, DNS enumeration, web content discovery, parameter testing, OSINT and network-service enumeration.

<table data-view="cards" data-full-width="true" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-folder-magnifying-glass" style="color:blue;">:folder-magnifying-glass:</i></h3></td><td><h4>Content Discovery</h4></td><td>Web content discovery commands for directories, files, virtual hosts, backups and recursive crawling with ffuf, feroxbuster and response filters.</td><td><a href="../content-discovery.md">content-discovery.md</a></td></tr><tr><td><h3><i class="fa-sliders" style="color:blue;">:sliders:</i></h3></td><td><h4>Parameter Discovery</h4></td><td>Hidden parameter discovery with Arjun, Param Miner, ffuf and x8, covering query fields, request bodies, wordlists and mass assignment checks.</td><td><a href="../parameter-discovery.md">parameter-discovery.md</a></td></tr><tr><td><h3><i class="fa-server" style="color:blue;">:server:</i></h3></td><td><h4>Subdomain Enumeration</h4></td><td>Subdomain enumeration commands for passive sources, certificate logs, DNS brute force, permutations, live-host validation and takeover checks.</td><td><a href="../subdomain-enumeration.md">subdomain-enumeration.md</a></td></tr><tr><td><h3><i class="fa-globe" style="color:blue;">:globe:</i></h3></td><td><h4>53 - DNS</h4></td><td>DNS records, zone transfers, hostname discovery and Active Directory service discovery.</td><td><a href="../../ports-and-services/dns.md">dns.md</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:blue;">:magnifying-glass:</i></h3></td><td><h4>Git Recon</h4></td><td>Git reconnaissance commands for exposed repositories, source recovery, commit history, deleted files, code searches and automated secret detection.</td><td><a href="../git-recon.md">git-recon.md</a></td></tr><tr><td><h3><i class="fa-binoculars" style="color:blue;">:binoculars:</i></h3></td><td><h4>Google Dorks</h4></td><td>Google dorking queries for exposed files, backups, login panels, credentials and indexed assets, with GitHub, Shodan and Censys search equivalents.</td><td><a href="../google-dorking.md">google-dorking.md</a></td></tr><tr><td><h3><i class="fa-binoculars" style="color:blue;">:binoculars:</i></h3></td><td><h4>OSINT</h4></td><td>OSINT commands and queries for domains, DNS, ASNs, certificate logs, people, email, breach information, public code and document metadata.</td><td><a href="../osint-recon.md">osint-recon.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:violet;">:network-wired:</i></h3></td><td><h4>135/139/445 - SMB &amp; RPC</h4></td><td>SMB dialects, share permissions, RPC users and groups, credential access and remote execution.</td><td><a href="../../ports-and-services/smb-rpc.md">smb-rpc.md</a></td></tr><tr><td><h3><i class="fa-circle-nodes" style="color:cyan;">:circle-nodes:</i></h3></td><td><h4>161 - SNMP</h4></td><td>Community discovery, useful OIDs, process information, extend output and SNMPv3 queries.</td><td><a href="../../ports-and-services/snmp.md">snmp.md</a></td></tr><tr><td><h3><i class="fa-envelope" style="color:blue;">:envelope:</i></h3></td><td><h4>Email Spoofing</h4></td><td>Email spoofing assessment commands for SPF, DKIM, DMARC and MX records, sender alignment, SMTP tests with swaks and authentication header review.</td><td><a href="../email-spoofing.md">email-spoofing.md</a></td></tr></tbody></table>
