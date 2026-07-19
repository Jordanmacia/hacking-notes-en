---
description: >-
  Central catalog of offensive security tools for web testing, network service
  assessment, exploitation, DNS enumeration, OSINT, credential research, payload
  references, bug bounty research, and operator workflows.
icon: toolbox
tags:
  - hacking-tools
  - pentesting-tools
  - offensive-security
  - web-testing
  - network-assessment
  - exploitation
  - osint
  - credential-research
  - bug-bounty
  - payloads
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

# Hacking Tools

This section is the main tool catalog for authorized security testing. It keeps tools, references, and external utilities grouped by workflow so each item has a clear purpose instead of becoming a mixed list of links.

Use it as a map: start from the type of task, open the matching category, and keep methodology or exploitation steps in the dedicated technical pages.

## Main Areas

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-bug" style="color:$primary;">:bug:</i></h3></td><td><h4>Web Testing</h4></td><td>Burp Suite, SQLMap, WMAP, fuzzing, profiling, payloads, WAF detection, and bypass references.</td><td><a href="web-recon-and-bypass-resources.md">web-recon-and-bypass-resources.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>Network Services</h4></td><td>SMB, Kerberos, LDAP, SNMP, NFS, RPC, Active Directory, and authentication testing tools.</td><td><a href="network-service-assessment-tools.md">network-service-assessment-tools.md</a></td></tr><tr><td><h3><i class="fa-rocket" style="color:$primary;">:rocket:</i></h3></td><td><h4>Exploitation</h4></td><td>Metasploit, Searchsploit, exploit research, vulnerability databases, and module-driven validation.</td><td><a href="metasploit">metasploit</a></td></tr><tr><td><h3><i class="fa-compass" style="color:$primary;">:compass:</i></h3></td><td><h4>OSINT and Research</h4></td><td>Maps, imagery, social platforms, people lookup, breach research, websites, and infrastructure monitoring.</td><td><a href="osint-and-research-tools">osint-and-research-tools</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Credentials</h4></td><td>Breach checks, password strength review, hash lookup, cracking, default credentials, and wordlists.</td><td><a href="credential-and-password-tools.md">credential-and-password-tools.md</a></td></tr><tr><td><h3><i class="fa-book-open" style="color:$primary;">:book-open:</i></h3></td><td><h4>Bug Bounty Research</h4></td><td>Public writeups, exploit references, vulnerability databases, methodology notes, and research sources.</td><td><a href="bug-bounty-and-research-resources.md">bug-bounty-and-research-resources.md</a></td></tr><tr><td><h3><i class="fa-desktop" style="color:$primary;">:desktop:</i></h3></td><td><h4>Windows Tools</h4></td><td>Windows enumeration, BloodHound, SharpHound, local privilege checks, and AD attack path support.</td><td><a href="tools-windows">tools-windows</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Tools</h4></td><td>Linux enumeration, GTFOBins, LinPEAS, LinEnum, Smart Enumeration, and exploit suggestion workflows.</td><td><a href="tools-linux-privilege-escalation">tools-linux-privilege-escalation</a></td></tr></tbody></table>

## Core Standalone Tools

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>SQLMap</h4></td><td>Automated SQL injection detection, DBMS fingerprinting, dumping, and validation support.</td><td><a href="sqlmap">sqlmap</a></td></tr><tr><td><h3><i class="fa-bug" style="color:$primary;">:bug:</i></h3></td><td><h4>Burp Suite</h4></td><td>Web proxy, Repeater, Intruder, Comparer, and manual application testing workflow.</td><td><a href="burpsuite.md">burpsuite.md</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Searchsploit</h4></td><td>Local exploit and Exploit-DB searching for vulnerability research.</td><td><a href="searchsploit.md">searchsploit.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$primary;">:code-branch:</i></h3></td><td><h4>Git-Dumper</h4></td><td>Recovery and review of exposed Git repositories on web targets.</td><td><a href="git-dumper.md">git-dumper.md</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Nessus</h4></td><td>Network and system vulnerability scanning with evidence-focused validation.</td><td><a href="nessus-scan-network-and-system.md">nessus-scan-network-and-system.md</a></td></tr><tr><td><h3><i class="fa-earth-americas" style="color:$primary;">:earth-americas:</i></h3></td><td><h4>DNS Enumeration</h4></td><td>Tools and methods to discover zones, hosts, records, and subdomains.</td><td><a href="dns-enumeration">dns-enumeration</a></td></tr><tr><td><h3><i class="fa-user-tag" style="color:$primary;">:user-tag:</i></h3></td><td><h4>Phishing and Username Tools</h4></td><td>Username generation and naming-pattern resources for authorized assessments.</td><td><a href="phishing-and-username-tools.md">phishing-and-username-tools.md</a></td></tr></tbody></table>

## Workflow

1. Start with discovery: DNS, web profiling, service enumeration, OSINT, and vulnerability scanning.
2. Move into validation: Burp Suite, SQLMap, protocol-specific tools, exploit research, and manual checks.
3. Use exploitation frameworks only when they match a verified issue and the expected impact is clear.
4. Keep credentials, payloads, privilege escalation helpers, and research references in their dedicated categories.
5. Record exact versions, commands, screenshots, payloads, and evidence so findings can be reproduced later.

## Navigation Guide

* Use [Web Recon and Bypass Resources](web-recon-and-bypass-resources.md) for fuzzing, profiling, payload references, WAF detection, and web bypass material.
* Use [Network Service Assessment Tools](network-service-assessment-tools.md) for SMB, Kerberos, LDAP, SNMP, NFS, RPC, and authentication testing utilities.
* Use [Credential and Password Tools](credential-and-password-tools.md) for breach checks, hash lookup, cracking support, default credentials, and wordlists.
* Use [OSINT and Research Tools](osint-and-research-tools/README.md) for public-source research, people lookup, breaches, infrastructure, maps, images, and social platforms.
* Use [Bug Bounty and Research Resources](bug-bounty-and-research-resources.md) for writeups, vulnerability databases, exploit references, and broad research sources.
* Use [Windows Tools](tools-windows/README.md) and [Linux Tools](tools-linux-privilege-escalation/README.md) for local enumeration and privilege escalation support.
