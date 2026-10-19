---
title: "PortSwigger Prototype Pollution Labs: Client and Server Attacks"
description: >-
  Prototype pollution, client-side DOM XSS, server-side prototype pollution,
  filter bypass, privilege escalation, and RCE.
icon: code-branch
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
  anchors:
    visible: true
tags:
  - prototype-pollution
  - client-side-dom-xss
  - server-side-prototype-pollution
  - filter-bypass
  - privilege-escalation
  - and-rce
---

# PortSwigger Prototype Pollution Labs: Client and Server Attacks

Prototype Pollution notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Bypassing Filters for Server-Side Prototype Pollution</h4></td><td>Bypassing Filters for Server-Side Prototype Pollution notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="bypassing-filters-for-server-side-prototype-pollution.md">bypassing-filters-for-server-side-prototype-pollution.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Client-Side Prototype Pollution in Third-Party Libraries</h4></td><td>Client-Side Prototype Pollution in Third-Party Libraries notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation conte</td><td><a href="client-side-prototype-pollution-in-third-party-libraries.md">client-side-prototype-pollution-in-third-party-libraries.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Client-Side Prototype Pollution via Browser APIs</h4></td><td>Client-Side Prototype Pollution via Browser APIs notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="client-side-prototype-pollution-via-browser-apis.md">client-side-prototype-pollution-via-browser-apis.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Client-Side Prototype Pollution via Flawed Sanitization</h4></td><td>Client-Side Prototype Pollution via Flawed Sanitization notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation contex</td><td><a href="client-side-prototype-pollution-via-flawed-sanitization.md">client-side-prototype-pollution-via-flawed-sanitization.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Detection without Reflection of Modified Properties</h4></td><td>Detection without Reflection of Modified Properties notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="detection-without-reflection-of-modified-properties.md">detection-without-reflection-of-modified-properties.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>DOM XSS via an Alternative Prototype Pollution Vector</h4></td><td>DOM XSS via an Alternative Prototype Pollution Vector notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="dom-xss-via-alternative-prototype-pollution-vector.md">dom-xss-via-alternative-prototype-pollution-vector.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>DOM XSS via Client-Side Prototype Pollution</h4></td><td>DOM XSS via Client-Side Prototype Pollution notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="dom-xss-via-client-side-prototype-pollution.md">dom-xss-via-client-side-prototype-pollution.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Exfiltration of Sensitive Data via Server Side Prototype Pollution</h4></td><td>Exfiltration of Sensitive Data via Server Side Prototype Pollution notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remedia</td><td><a href="exfiltration-of-sensitive-data-via-server-side-prototype-pollution.md">exfiltration-of-sensitive-data-via-server-side-prototype-pollution.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Privilege Escalation via Server-Side Prototype Pollution</h4></td><td>Privilege Escalation via Server-Side Prototype Pollution notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation conte</td><td><a href="privilege-escalation-via-server-side-prototype-pollution.md">privilege-escalation-via-server-side-prototype-pollution.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Reflection-Free Detection of Changed Properties</h4></td><td>Reflection-Free Detection of Changed Properties notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="reflection-free-detection-of-changed-properties.md">reflection-free-detection-of-changed-properties.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Remote Code Execution via Server Side Prototype Pollution</h4></td><td>Remote Code Execution via Server Side Prototype Pollution notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation cont</td><td><a href="remote-code-execution-via-server-side-prototype-pollution.md">remote-code-execution-via-server-side-prototype-pollution.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$warning;">:code-branch:</i></h3></td><td><h4>Server-Side Prototype Pollution Filter Bypass</h4></td><td>Server-Side Prototype Pollution Filter Bypass notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="server-side-prototype-pollution-filter-bypass.md">server-side-prototype-pollution-filter-bypass.md</a></td></tr></tbody></table>
