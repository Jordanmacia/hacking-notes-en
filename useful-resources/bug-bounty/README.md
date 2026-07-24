---
description: >-
  Bug bounty case studies, responsible disclosure notes, real-world PoCs,
  impact analysis, remediation guidance, and reporting workflows.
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
tags:
  - bug-bounty
  - responsible-disclosure
  - vulnerability-research
  - proof-of-concept
---

# Bug Bounty

Real-world vulnerability research notes and responsible disclosure case studies. This section is for findings that are not CTF writeups and not generic methodology pages: actual reports, PoCs, impact explanations, remediation notes, and lessons learned.

{% hint style="info" %}
Use this section for authorized research only. Keep sensitive tokens, private URLs, customer data, and unreleased vendor details out of public notes.
{% endhint %}

## Case Studies

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-robot" style="color:$primary;">:robot:</i></h3></td><td><h4>GitBook AI Assistant Replay PoC</h4></td><td>Responsible disclosure case study for a fixed GitBook AI Assistant server action replay issue involving entitlement, scope, preview-mode, and session enforcement.</td><td><a href="gitbook-ai-assistant-replay-poc.md">gitbook-ai-assistant-replay-poc.md</a></td></tr></tbody></table>

## How To Use This Section

1. Start with the short impact and status.
2. Explain the vulnerable flow without leaking sensitive live data.
3. Separate what was observed from what was inferred.
4. Add a small reproduction summary only when the issue is fixed or safely scoped.
5. Finish with remediation and lessons for future testing.
