---
description: >-
  Pentesting reconnaissance methodology for attack surface mapping, OSINT,
  subdomain enumeration, web fuzzing, Nmap scanning, and technology
  fingerprinting.
icon: magnifying-glass
tags:
  - reconnaissance
  - osint
  - attack-surface-mapping
  - nmap
  - port-scanning
  - service-enumeration
  - web-fuzzing
  - directory-brute-force
  - subdomain-enumeration
  - dns-records
  - google-dorking
  - web-profiling
  - technology-fingerprinting
  - metadata-analysis
  - credential-leaks
layout:
  tags:
    visible: false
---

# Reconnaissance

Reconnaissance is the first phase of a penetration test. The goal is to map the target attack surface, identify exposed services, discover subdomains, fingerprint web technologies, and collect public information through OSINT.

This section covers practical reconnaissance techniques used during penetration tests, CTF assessments, and external attack surface reviews.

## Reconnaissance Workflow

1. Identify live hosts and exposed services.
2. Enumerate open ports and service versions.
3. Discover directories, files, parameters, and hidden web resources.
4. Enumerate subdomains, DNS records, and public infrastructure.
5. Fingerprint web technologies, frameworks, CMS, servers, and versions.
6. Collect OSINT such as emails, metadata, leaks, passwords, and phone numbers.

## Reconnaissance Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-eye" style="color:$primary;">:eye:</i></h3></td><td><h4>Nmap</h4></td><td>Advanced network scanning, service detection, NSE scripts and open port scanning.</td><td><a href="nmap.md">nmap.md</a></td></tr><tr><td><h3><i class="fa-folder-open" style="color:$primary;">:folder-open:</i></h3></td><td><h4>Web Fuzzing</h4></td><td>Discovery of directories, hidden files and exposed resources on a web application.</td><td><a href="web-fuzzing.md">web-fuzzing.md</a></td></tr><tr><td><h3><i class="fa-earth-europe" style="color:$primary;">:earth-europe:</i></h3></td><td><h4>Subdomains</h4></td><td>Passive and active enumeration techniques to identify subdomains of a target.</td><td><a href="subdomains.md">subdomains.md</a></td></tr><tr><td><h3><i class="fa-fingerprint" style="color:$primary;">:fingerprint:</i></h3></td><td><h4>Web Profiling</h4></td><td>Identification of technologies, frameworks, CMS, servers and versions used by a web target.</td><td><a href="web-profiling.md">web-profiling.md</a></td></tr><tr><td><h3><i class="fa-google" style="color:$primary;">:google:</i></h3></td><td><h4>Google Dorking</h4></td><td>Advanced search for exposed information using Google operators and targeted queries.</td><td><a href="google-dorking.md">google-dorking.md</a></td></tr><tr><td><h3><i class="fa-radar" style="color:$primary;">:radar:</i></h3></td><td><h4>OSINT</h4></td><td>Reconnaissance methodology, public information collection and data correlation.</td><td><a href="osint">osint</a></td></tr></tbody></table>

## Recommended Tools

* [Nmap](nmap.md) for port scanning, service detection, NSE scripts, and firewall evasion.
* [Web fuzzing](web-fuzzing.md) tools such as Gobuster and Wfuzz for discovering directories, files, and parameters.
* [Subdomain enumeration](subdomains.md) with DNS queries, certificate transparency, Google Dorks, and public datasets.
* [Web profiling](web-profiling.md) with WhatWeb, Wappalyzer, and BuiltWith to identify the target technology stack.
* [Google Dorking](google-dorking.md) for finding indexed sensitive files, exposed panels, backups, and public information.
* [OSINT](osint/README.md) techniques for emails, leaks, metadata, phone numbers, and public identity correlation.
