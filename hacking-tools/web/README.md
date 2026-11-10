---
description: >-
  Web application testing tools and resources for proxy workflows, SQL injection
  automation, web vulnerability scanning, fuzzing, profiling, payload research,
  and WAF bypass support.
icon: bug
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
  - web-testing
  - burp-suite
  - sqlmap
  - wmap
  - web-fuzzing
  - web-profiling
  - waf-bypass
  - payloads
---

# Web Application Testing Tools

Use this category for web application testing workflows: proxying traffic, validating injection points, scanning web modules, discovering hidden content, profiling technologies, researching payloads, and reviewing WAF behavior.

## Tools and Resources

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>PHP Security Scanner</h4></td><td>Subscriber-only PHP static analysis workflow for dangerous functions, source-to-sink review, unsafe configuration, upload risk, deserialization, SSRF, and privilege escalation indicators.</td><td><a href="php-security-scanner.md">php-security-scanner.md</a></td></tr><tr><td><h3><i class="fa-globe" style="color:$primary;">:globe:</i></h3></td><td><h4>Web Recon and Bypass Resources</h4></td><td>Web reconnaissance and bypass resources for fuzzing, profiling, payload references, WAF detection, WAF bypass, and HackTricks web utilities.</td><td><a href="web-recon-and-bypass-resources.md">web-recon-and-bypass-resources.md</a></td></tr></tbody></table>

### Workflow

1. Profile the application and discover hidden content before running heavier checks.
2. Capture representative requests in Burp Suite and confirm parameter behavior manually.
3. Use SQLMap or WMAP only when the target behavior supports that testing path.
4. Research payloads, bypasses, and WAF behavior in the dedicated resources page.
5. Keep exact requests, payloads, responses, screenshots, and tool versions for reporting.
