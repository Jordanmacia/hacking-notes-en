---
description: >-
  Website and infrastructure research resources for internet-exposed services,
  archived pages, site monitoring, and content-replication analysis.
icon: globe
layout:
  width: wide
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
  - websites
  - infrastructure
  - shodan
  - wayback-machine
  - waybackurls
  - website-monitoring
  - osint
---

# Websites and Infrastructure

Use these resources to research web infrastructure, internet-exposed services, historical website states, page changes, and suspicious content replication.

## Tools

<table data-card-size="large" data-column-title-hidden data-view="cards" data-full-width="false" data-search="false"><thead><tr><th>Name</th><th>Description</th><th>Official Link</th><th data-hidden data-card-cover data-type="image">Cover image</th></tr></thead><tbody><tr><td><strong>Shodan</strong></td><td>Search engine for internet-connected devices, services, databases, cameras, and exposed infrastructure.</td><td><a href="https://www.shodan.io/">https://www.shodan.io/</a></td><td><a href="../../.gitbook/assets/image (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png">image (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png</a></td></tr><tr><td><strong>The Information Laundromat</strong></td><td>Analyze content replication and site architecture patterns to investigate information laundering.</td><td><a href="https://informationlaundromat.com/">https://informationlaundromat.com/</a></td><td><a href="../../.gitbook/assets/image (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png">image (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png</a></td></tr><tr><td><strong>Wayback Machine</strong></td><td>View and archive historical versions of web pages through the Internet Archive.</td><td><a href="https://web.archive.org/">https://web.archive.org/</a></td><td><a href="../../.gitbook/assets/image (2) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png">image (2) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png</a></td></tr><tr><td><strong>Distill.io</strong></td><td>Monitor web pages and receive alerts when content changes.</td><td><a href="https://distill.io/">https://distill.io/</a></td><td><a href="../../.gitbook/assets/image (3) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png">image (3) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png</a></td></tr><tr><td><strong>Pentest-Tools Google Hacking</strong></td><td>Google dorking helper for discovering indexed sensitive files, exposed panels, and public information.</td><td><a href="https://pentest-tools.com/information-gathering/google-hacking">https://pentest-tools.com/information-gathering/google-hacking</a></td><td><a href="../../.gitbook/assets/image (4) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png">image (4) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png</a></td></tr><tr><td><strong>Exploit-DB Google Hacking Database</strong></td><td>Curated database of Google dorks for finding exposed files, panels, backups, and other indexed artifacts.</td><td><a href="https://www.exploit-db.com/google-hacking-database">https://www.exploit-db.com/google-hacking-database</a></td><td><a href="../../.gitbook/assets/image (5) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png">image (5) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png</a></td></tr><tr><td><strong>DorkSearch</strong></td><td>Google dork builder for quickly composing advanced search queries.</td><td><a href="https://dorksearch.com/">https://dorksearch.com/</a></td><td><a href="../../.gitbook/assets/image (6) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png">image (6) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png</a></td></tr></tbody></table>

## Archived URLs

Use `waybackurls` to collect historical URLs from the Wayback Machine and keep their capture dates for later parameter, endpoint, and file review.

```bash
export TARGET="target.com"
waybackurls -dates "https://${TARGET}" > waybackurls.txt
```
