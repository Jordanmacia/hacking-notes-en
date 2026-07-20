---
description: >-
  Central catalog of offensive security tools organized by category: web
  application testing, discovery and enumeration, exploitation and research,
  OSINT, credentials, Windows tooling, and Linux tooling.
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

This section is the main tool catalog for authorized security testing. Everything is organized by category so the sidebar stays clean and tools do not appear as loose, duplicated links.

Use it as a map: start from the type of task, open the matching category, and keep methodology or exploitation steps in the dedicated technical pages.

## Main Areas



## Workflow

1. Start with discovery: DNS, web profiling, service enumeration, OSINT, and vulnerability scanning.
2. Move into validation: Burp Suite, SQLMap, protocol-specific tools, exploit research, and manual checks.
3. Use exploitation frameworks only when they match a verified issue and the expected impact is clear.
4. Keep credentials, payloads, privilege escalation helpers, and research references in their dedicated categories.
5. Record exact versions, commands, screenshots, payloads, and evidence so findings can be reproduced later.

## Navigation Guide

* Use [Web Application Testing Tools](web/README.md) for Burp Suite, SQLMap, WMAP, fuzzing, profiling, payload references, and WAF material.
* Use [Discovery and Enumeration Tools](enumeration/README.md) for Nessus, DNS, Git-Dumper, network services, subdomains, and attack surface mapping.
* Use [Exploitation and Research Tools](exploitation/README.md) for Metasploit, Searchsploit, exploit references, vulnerability databases, and research workflows.
* Use [Credential and Identity Tools](credentials/README.md) for breach checks, hash lookup, cracking support, default credentials, wordlists, and username resources.
* Use [OSINT and Research Tools](osint/README.md) for public-source research, people lookup, breaches, infrastructure, maps, images, social platforms, and moved OSINT methodology.
* Use [Windows Tools](windows/README.md) and [Linux Tools](linux/README.md) for local enumeration and privilege escalation support.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-bug" style="color:$primary;">:bug:</i></h3></td><td><h4>Web Application Testing Tools</h4></td><td>Burp Suite, SQLMap, WMAP, fuzzing, profiling, payloads, WAF detection, and bypass references.</td><td><a href="web">web</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Discovery and Enumeration Tools</h4></td><td>Nessus, DNS enumeration, Git-Dumper, network services, subdomains, and attack surface mapping.</td><td><a href="enumeration">enumeration</a></td></tr><tr><td><h3><i class="fa-rocket" style="color:$primary;">:rocket:</i></h3></td><td><h4>Exploitation and Research Tools</h4></td><td>Metasploit, Searchsploit, exploit references, vulnerability databases, and research workflows.</td><td><a href="exploitation">exploitation</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Credential and Identity Tools</h4></td><td>Breach checks, hash lookup, password cracking, default credentials, wordlists, and username resources.</td><td><a href="credentials">credentials</a></td></tr><tr><td><h3><i class="fa-compass" style="color:$primary;">:compass:</i></h3></td><td><h4>OSINT and Research Tools</h4></td><td>OSINT methodology, maps, imagery, social platforms, people lookup, breaches, websites, and infrastructure.</td><td><a href="osint">osint</a></td></tr><tr><td><h3><i class="fa-desktop" style="color:$primary;">:desktop:</i></h3></td><td><h4>Windows Tools</h4></td><td>Windows enumeration, BloodHound, SharpHound, local privilege checks, and AD attack path support.</td><td><a href="windows">windows</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Tools</h4></td><td>Linux enumeration, GTFOBins, LinPEAS, LinEnum, Smart Enumeration, and exploit suggestion workflows.</td><td><a href="linux">linux</a></td></tr></tbody></table>


<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-bug" style="color:$primary;">:bug:</i></h3></td><td><h4>Web Application Testing Tools</h4></td><td>Burp Suite, SQLMap, WMAP, fuzzing, profiling, payloads, WAF detection, and bypass references.</td><td><a href="web">web</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Discovery and Enumeration Tools</h4></td><td>Nessus, DNS enumeration, Git-Dumper, network services, subdomains, and attack surface mapping.</td><td><a href="enumeration">enumeration</a></td></tr><tr><td><h3><i class="fa-rocket" style="color:$primary;">:rocket:</i></h3></td><td><h4>Exploitation and Research Tools</h4></td><td>Metasploit, Searchsploit, exploit references, vulnerability databases, and research workflows.</td><td><a href="exploitation">exploitation</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Credential and Identity Tools</h4></td><td>Breach checks, hash lookup, password cracking, default credentials, wordlists, and username resources.</td><td><a href="credentials">credentials</a></td></tr><tr><td><h3><i class="fa-compass" style="color:$primary;">:compass:</i></h3></td><td><h4>OSINT and Research Tools</h4></td><td>OSINT methodology, maps, imagery, social platforms, people lookup, breaches, websites, and infrastructure.</td><td><a href="osint">osint</a></td></tr><tr><td><h3><i class="fa-desktop" style="color:$primary;">:desktop:</i></h3></td><td><h4>Windows Tools</h4></td><td>Windows enumeration, BloodHound, SharpHound, local privilege checks, and AD attack path support.</td><td><a href="windows">windows</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Linux Tools</h4></td><td>Linux enumeration, GTFOBins, LinPEAS, LinEnum, Smart Enumeration, and exploit suggestion workflows.</td><td><a href="linux">linux</a></td></tr></tbody></table>
