---
icon: globe
description: HTTP and HTTPS service notes for TLS inspection, certificate review, Heartbleed checks, and web-facing attack surface validation.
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
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# HTTP & HTTPS - 80/443

HTTP and HTTPS services should be checked for exposed applications, TLS weaknesses, virtual hosts, certificate metadata, known vulnerabilities, and web-accessible files that connect with other service findings.

## Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>TLS Certificates</strong></td><td>Inspect certificates and TLS exposure with common tooling.</td><td><a href="web-certificate-analysis-tools.md">web-certificate-analysis-tools.md</a></td></tr><tr><td><strong>Heartbleed</strong></td><td>Validate CVE-2014-0160 and filter useful output.</td><td><a href="http-https-heartbleed-vulnerability.md">http-https-heartbleed-vulnerability.md</a></td></tr></tbody></table>
