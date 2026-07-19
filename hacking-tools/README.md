---
description: >-
  Offensive security tooling methodology for penetration testing, including Burp Suite, Metasploit, SQLMap, Nessus, Searchsploit, Git-Dumper, DNS enumeration, Windows enumeration, Linux privilege escalation tooling, exploit research, payload generation, and external operator references.
icon: toolbox
tags:
  - pentesting-tools
  - offensive-security
  - security-scanners
  - exploitation-frameworks
  - burp-suite
  - metasploit
  - sqlmap
  - nessus
  - searchsploit
  - exploit-db
  - git-dumper
  - dns-enumeration
  - web-vulnerability-scanning
  - windows-enumeration
  - linux-privilege-escalation
  - bloodhound
  - sharphound
  - winpeas
  - linpeas
  - gtfobins
  - reverse-shells
  - payload-generation
  - vulnerability-assessment
  - post-exploitation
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

Offensive security tools are useful only when they support a clear testing workflow: enumerate, validate, exploit, document, and keep evidence reproducible. This section groups scanners, exploitation frameworks, web testing tools, enumeration helpers, and external references used during penetration tests, CTF labs, and internal security assessments.

## Tooling Workflow

1. Map the target surface with service discovery, DNS enumeration, web profiling, and local context collection.
2. Select the smallest tool that validates the hypothesis: proxy, scanner, exploit search, framework module, or manual payload.
3. Confirm findings manually before relying on automated output, especially for scanners and exploit suggesters.
4. Convert validated findings into a controlled proof of concept: file read, credential discovery, shell, privilege escalation, or attack path.
5. Preserve exact commands, payloads, versions, screenshots, and tool output for reporting and retesting.

## Tool Categories

* **Web application testing:** Burp Suite, SQLMap, WMAP, WAFW00F, PayloadsAllTheThings, and reverse shell payload references.
* **Exploitation and post-exploitation:** Metasploit, Searchsploit, Exploit-DB, Rapid7 module references, and payload generation workflows.
* **Enumeration and discovery:** DNS enumeration tools, Git-Dumper, Nessus, Windows enumeration, BloodHound, SharpHound, and Linux local enumeration tools.
* **Privilege escalation support:** LinPEAS, WinPEAS, GTFOBins, Linux Exploit Suggester, PrivescCheck, LOLBAS, and Smart Enumeration.
* **OSINT and research:** maps, satellite imagery, reverse image search, metadata analysis, social media discovery, people lookup, breach intelligence, and website monitoring.

## Core Tools

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-rocket" style="color:$primary;">:rocket:</i></h3></td><td><h4>Metasploit</h4></td><td>Exploitation framework, modules, payloads, and post-exploitation.</td><td><a href="metasploit">metasploit</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>SQLMap</h4></td><td>Automated SQL injection detection and exploitation.</td><td><a href="sqlmap">sqlmap</a></td></tr><tr><td><h3><i class="fa-bug" style="color:$primary;">:bug:</i></h3></td><td><h4>Burp Suite</h4></td><td>Web proxy, Repeater, Intruder, and application testing workflow.</td><td><a href="burpsuite.md">burpsuite.md</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Searchsploit</h4></td><td>Local exploit and Exploit-DB reference searching.</td><td><a href="searchsploit.md">searchsploit.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$primary;">:code-branch:</i></h3></td><td><h4>Git-Dumper</h4></td><td>Recovery of exposed Git repositories on web targets.</td><td><a href="git-dumper.md">git-dumper.md</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Nessus</h4></td><td>Network and system vulnerability scanning.</td><td><a href="nessus-scan-network-and-system.md">nessus-scan-network-and-system.md</a></td></tr><tr><td><h3><i class="fa-globe" style="color:$primary;">:globe:</i></h3></td><td><h4>WMAP</h4></td><td>Web vulnerability scanning from Metasploit.</td><td><a href="wmap-scan-web-vulnerabilities.md">wmap-scan-web-vulnerabilities.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>DNS Enumeration</h4></td><td>Tools and methods to discover zones, hosts, and subdomains.</td><td><a href="dns-enumeration">dns-enumeration</a></td></tr><tr><td><h3><i class="fa-compass" style="color:$primary;">:compass:</i></h3></td><td><h4>OSINT and Research Tools</h4></td><td>Maps, imagery, social media, people lookup, breach research, websites, and infrastructure monitoring.</td><td><a href="osint-and-research-tools">osint-and-research-tools</a></td></tr></tbody></table>

## External References

<table data-view="cards" data-full-width="false" data-search="true"><thead><tr><th>Image</th><th>Name</th><th>Description</th><th>Official Link</th></tr></thead><tbody><tr><td><em>Image placeholder</em></td><td><strong>Crackstation</strong></td><td>Fast lookup and cracking of known hashes.</td><td><a href="https://crackstation.net/">https://crackstation.net/</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>Reverse Shell Generator</strong></td><td>Reverse shell generation for common environments.</td><td><a href="https://www.revshells.com/">https://www.revshells.com/</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>Exploit-DB</strong></td><td>Public exploits, proof-of-concept code, and CVE references.</td><td><a href="https://www.exploit-db.com/">https://www.exploit-db.com/</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>Rapid7</strong></td><td>Modules, security advisories, and exposure references.</td><td><a href="https://www.rapid7.com/db/">https://www.rapid7.com/db/</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>HackTricks</strong></td><td>Playbooks and attack paths for many environments.</td><td><a href="https://book.hacktricks.xyz/">https://book.hacktricks.xyz/</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>WAFW00F</strong></td><td>Fast web application firewall detection.</td><td><a href="https://github.com/EnableSecurity/wafw00f">https://github.com/EnableSecurity/wafw00f</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>PayloadsAllTheThings</strong></td><td>Payloads, bypasses, and vulnerability references.</td><td><a href="https://github.com/swisskyrepo/PayloadsAllTheThings">https://github.com/swisskyrepo/PayloadsAllTheThings</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>Aware Online OSINT</strong></td><td>Public information search and identity correlation resources.</td><td><a href="https://www.aware-online.com/en/osint-tools/people-search-tool/">https://www.aware-online.com/en/osint-tools/people-search-tool/</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>Default Passwords</strong></td><td>Default credential lookup for products and services.</td><td><a href="https://default-password.info/">https://default-password.info/</a></td></tr><tr><td><em>Image placeholder</em></td><td><strong>theHarvester</strong></td><td>Collection of emails, hosts, and public OSINT data.</td><td><a href="https://github.com/laramies/theHarvester">https://github.com/laramies/theHarvester</a></td></tr></tbody></table>

## Recommended Tooling Paths

* [Burp Suite](burpsuite.md) and [SQLMap](sqlmap/README.md) for web application testing and SQL injection validation.
* [Metasploit](metasploit/README.md), [Searchsploit](searchsploit.md), and Exploit-DB for exploit research and module-driven validation.
* [Nessus](nessus-scan-network-and-system.md), [DNS Enumeration](dns-enumeration/README.md), and [Git-Dumper](git-dumper.md) for exposure discovery.
* [Windows Tools](tools-windows/README.md), [BloodHound](tools-windows/bloodhound-tool/README.md), and [Linux Privilege Escalation Tools](tools-linux-privilege-escalation/README.md) for local enumeration and attack path analysis.
* [OSINT and Research Tools](osint-and-research-tools/README.md) for external research resources grouped by maps, imagery, social platforms, people lookup, breaches, and websites.
