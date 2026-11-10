---
title: "Email Spoofing Cheat Sheet: SPF, DKIM, DMARC and SMTP Tests"
description: >-
  Email spoofing assessment commands for SPF, DKIM, DMARC and MX records, sender alignment, SMTP tests with swaks and authentication header review.
icon: envelope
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

# Email Spoofing

{% hint style="info" %}
**What is Email Spoofing?**

Email spoofing exploits differences between the visible sender, SMTP envelope sender and authenticated signing domains. SPF evaluates the sending host against the envelope domain, DKIM validates a signature and DMARC checks alignment with the visible From domain. Successful message delivery alone does not prove an authentication bypass.
{% endhint %}

Replace domains and mailboxes with your test configuration. DKIM selectors come from a message signature or known sending configuration.

<details open>

<summary>Enumerate DNS Records (SPF/DMARC/MX/DKIM)</summary>

{% code title="Apex domain — SPF must live at the organizational domain, not a subdomain" overflow="wrap" %}
```bash
dig +short TXT example.com
```
{% endcode %}

{% code title="Look for v=DMARC1; p=...; rua=..." overflow="wrap" %}
```bash
dig +short TXT _dmarc.example.com
```
{% endcode %}

{% code title="List mail exchangers to identify the mail provider (Google, Microsoft 365, Proofpoint, etc.) and inform DKIM selector guesses." overflow="wrap" %}
```bash
dig +short MX example.com
```
{% endcode %}

{% code title="selector1/selector2 = Microsoft 365; google = Workspace" overflow="wrap" %}
```bash
dig +short TXT selector1._domainkey.example.com
```
{% endcode %}

{% code title="DKIM selectors are not enumerable; harvest the real one from a received email&#x27;s DKIM-Signature s= tag" overflow="wrap" %}
```bash
for s in google selector1 selector2 default dkim k1 mail s1 s2 smtp; do echo "== $s =="; dig +short TXT ${s}._domainkey.example.com; done
```
{% endcode %}

{% code title="Query a specific public resolver to bypass stale local caches or split-horizon DNS and confirm what the world actually sees." overflow="wrap" %}
```bash
dig +short TXT example.com @8.8.8.8
```
{% endcode %}

</details>

<details open>

<summary>Interpret SPF Mechanisms &amp; Qualifiers</summary>

{% code title="~all = SoftFail, -all = HardFail (strict), ?all = Neutral (no opinion), +all = pass everything (broken)" overflow="wrap" %}
```text
v=spf1 include:_spf.google.com ~all
```
{% endcode %}

{% code title="Report as high severity — anyone passes SPF" overflow="wrap" %}
```text
v=spf1 +all
```
{% endcode %}

{% code title="Extract every include: mechanism to map the full set of authorized third-party senders (CRM, marketing, ticketing platforms)." overflow="wrap" %}
```bash
dig +short TXT example.com | grep -o 'include:[^ "]*'
```
{% endcode %}

{% code title="RFC 7208 hard limit = 10 DNS-querying mechanisms; &gt;10 = permerror = SPF fails open" overflow="wrap" %}
```text
v=spf1 ... include:a include:b include:c include:d include:e include:f include:g ~all
```
{% endcode %}

{% code title="Recursively resolve nested SPF includes to enumerate the actual authorized IP ranges behind an include macro." overflow="wrap" %}
```bash
dig +short TXT _netblocks.google.com
```
{% endcode %}

</details>

<details open>

<summary>Interpret DMARC Policy &amp; Alignment</summary>

{% code title="p=none = report-only; spoofing largely succeeds at the receiver" overflow="wrap" %}
```text
v=DMARC1; p=none; rua=mailto:dmarc@example.com
```
{% endcode %}

{% code title="sp= overrides policy for subdomains; sp=none is a frequent oversight" overflow="wrap" %}
```text
v=DMARC1; p=reject; sp=none
```
{% endcode %}

{% code title="pct applies the policy probabilistically — pct=100 is full enforcement" overflow="wrap" %}
```text
v=DMARC1; p=quarantine; pct=10
```
{% endcode %}

{% code title="Alignment ties the visible From: domain to the SPF/DKIM authenticated domain" overflow="wrap" %}
```text
v=DMARC1; p=reject; adkim=r; aspf=r
```
{% endcode %}

</details>

<details open>

<summary>Authorized Spoof Testing (swaks)</summary>

{% code title="ONLY against domains/recipients in your signed scope — coordinate with the blue team to avoid incident escalation" overflow="wrap" %}
```bash
swaks --to victim@target.com --from ceo@target.com --server mail.target.com --header "Subject: SPF/DMARC test" --body "Authorized spoof test"
```
{% endcode %}

{% code title="Deliver to a mailbox you own so you can read Authentication-Results" overflow="wrap" %}
```bash
swaks --to you@external.com --from spoofed@target.com --server <target-mx> --ehlo attacker.test
```
{% endcode %}

{% code title="Header From (RFC 5322) is what DMARC checks, not the envelope MAIL FROM" overflow="wrap" %}
```bash
swaks --to you@gmail.com --from "CEO <ceo@target.com>" --header "From: CEO <ceo@target.com>" --server <relay>
```
{% endcode %}

{% code title="Tests whether unaligned envelope+header is correctly rejected" overflow="wrap" %}
```bash
swaks --to you@gmail.com --from bounce@attacker.test --header "From: ceo@target.com" --server <relay>
```
{% endcode %}

{% code title="--quit-after RCPT probes acceptance without delivering a body" overflow="wrap" %}
```bash
swaks --to victim@target.com --from spoof@target.com --server mail.target.com --tls --quit-after RCPT
```
{% endcode %}

</details>

<details open>

<summary>Header Analysis (Received / Authentication-Results)</summary>

{% code title="e.g. spf=fail dkim=none dmarc=fail action=oreject" overflow="wrap" %}
```bash
grep -i "Authentication-Results" received-email.eml
```
{% endcode %}

{% code title="Trace the full hop-by-hop delivery path (bottom = origin) to identify the true sending IP versus the claimed From: domain." overflow="wrap" %}
```bash
grep -iE "^(Received|Received-SPF):" received-email.eml
```
{% endcode %}

{% code title="Then: dig TXT &lt;selector&gt;._domainkey.&lt;d= domain&gt;" overflow="wrap" %}
```bash
grep -i "DKIM-Signature" received-email.eml | grep -o 's=[^;]*'
```
{% endcode %}

{% code title="Compare envelope sender (Return-Path / MAIL FROM) against header From: — a mismatch is the core of From-spoofing and DMARC alignment checks." overflow="wrap" %}
```bash
grep -i "Return-Path\|^From:" received-email.eml
```
{% endcode %}

</details>

<details open>

<summary>Common Misconfigs &amp; Quick Audit</summary>

{% code title="RFC 7208: exactly one SPF record per domain" overflow="wrap" %}
```bash
dig +short TXT example.com | grep -ci spf1
```
{% endcode %}

{% code title="Flag weak SPF enforcement: ~all/?all let unauthorized senders pass soft, and dangling includes to decommissioned vendors enable subdomain takeover spoofing." overflow="wrap" %}
```bash
dig +short TXT example.com; echo 'check for: ?all / +all / ~all without -all'
```
{% endcode %}

{% code title="No DMARC record = highest-impact, easiest finding" overflow="wrap" %}
```bash
dig +short TXT _dmarc.example.com || echo 'NO DMARC — domain fully spoofable'
```
{% endcode %}

{% code title="Subdomains inherit DMARC via sp= only if a parent DMARC exists" overflow="wrap" %}
```bash
nslookup -type=txt _dmarc.subdomain.example.com
```
{% endcode %}

</details>
