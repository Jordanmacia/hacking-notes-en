---
title: "Hashcat Cheat Sheet: Hash Modes, Masks and Password Rules"
description: >-
  Hashcat commands for hash modes, dictionary and mask attacks, hybrid candidates, mutation rules, performance tuning and session recovery.
icon: lock-open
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

# Hashcat

## Hashcat — Cheat Sheet

{% hint style="info" %}
**What is Hashcat?**

Hashcat compares locally generated password candidates with stored hashes. The hash mode describes the algorithm and input format; the attack mode describes how candidates are produced.
{% endhint %}

<details open>

<summary>Common Hash Modes (-m)</summary>

{% code title="-m 0: MD5" overflow="wrap" %}
```bash
hashcat -m 0 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 100: SHA-1" overflow="wrap" %}
```bash
hashcat -m 100 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 1400: SHA-256" overflow="wrap" %}
```bash
hashcat -m 1400 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 1000: NTLM (Windows password hashes)" overflow="wrap" %}
```bash
hashcat -m 1000 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 5500: NetNTLMv1" overflow="wrap" %}
```bash
hashcat -m 5500 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 5600: NetNTLMv2 (Responder captures)" overflow="wrap" %}
```bash
hashcat -m 5600 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 13100: Kerberoast (TGS-REP)" overflow="wrap" %}
```bash
hashcat -m 13100 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 18200: AS-REP Roast" overflow="wrap" %}
```bash
hashcat -m 18200 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 3200: bcrypt ($2*$)" overflow="wrap" %}
```bash
hashcat -m 3200 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 1800: sha512crypt ($6$) — Linux /etc/shadow" overflow="wrap" %}
```bash
hashcat -m 1800 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 500: md5crypt ($1$) — old Linux/MD5 shadow" overflow="wrap" %}
```bash
hashcat -m 500 hash.txt wordlist.txt
```
{% endcode %}

{% code title="-m 16500: JWT (HS256) weak secret cracking" overflow="wrap" %}
```bash
hashcat -m 16500 jwt.txt wordlist.txt
```
{% endcode %}

</details>

<details open>

<summary>Attack Modes (-a)</summary>

{% code title="-a 0: Dictionary attack — wordlist only" overflow="wrap" %}
```bash
hashcat -m 0 -a 0 hash.txt /usr/share/wordlists/rockyou.txt
```
{% endcode %}

{% code title="-a 1: Combination attack — concatenate every word from both lists" overflow="wrap" %}
```bash
hashcat -m 0 -a 1 hash.txt wordlist1.txt wordlist2.txt
```
{% endcode %}

{% code title="-a 3: Brute force with mask (6 lowercase letters)" overflow="wrap" %}
```bash
hashcat -m 0 -a 3 hash.txt "?l?l?l?l?l?l"
```
{% endcode %}

{% code title="-a 6: Hybrid wordlist + mask (word + 3 digits)" overflow="wrap" %}
```bash
hashcat -m 0 -a 6 hash.txt wordlist.txt "?d?d?d"
```
{% endcode %}

{% code title="-a 7: Hybrid mask + wordlist (3 digits + word)" overflow="wrap" %}
```bash
hashcat -m 0 -a 7 hash.txt "?d?d?d" wordlist.txt
```
{% endcode %}

{% code title="-r rules: Rule-based attack (mutations, leetspeak, capitalization)" overflow="wrap" %}
```bash
hashcat -m 0 -a 0 hash.txt wordlist.txt -r rules/best64.rule
```
{% endcode %}

</details>

<details open>

<summary>Mask Characters</summary>

{% code title="Lowercase letters: abcdefghijklmnopqrstuvwxyz" overflow="wrap" %}
```text
?l
```
{% endcode %}

{% code title="Uppercase letters: ABCDEFGHIJKLMNOPQRSTUVWXYZ" overflow="wrap" %}
```text
?u
```
{% endcode %}

{% code title="Digits: 0123456789" overflow="wrap" %}
```text
?d
```
{% endcode %}

{% code title="Special characters: !&quot;#$%&amp;&#x27;()*+,-./:;&lt;=&gt;?@[\]^_`{|}~" overflow="wrap" %}
```text
?s
```
{% endcode %}

{% code title="All printable ASCII (?l + ?u + ?d + ?s)" overflow="wrap" %}
```text
?a
```
{% endcode %}

{% code title="All bytes (0x00-0xFF)" overflow="wrap" %}
```text
?b
```
{% endcode %}

{% code title="Example: uppercase + 3 lower + 2 digits + 1 special (7 chars)" overflow="wrap" %}
```bash
hashcat -m 0 -a 3 hash.txt "?u?l?l?l?d?d?s"
```
{% endcode %}

</details>

<details open>

<summary>Rules</summary>

{% code title="Best64 — 64 most effective mutation rules" overflow="wrap" %}
```bash
hashcat -m 0 -a 0 hash.txt wordlist.txt -r /usr/share/hashcat/rules/best64.rule
```
{% endcode %}

{% code title="Rockyou-30000 — 30000 rules from rockyou analysis" overflow="wrap" %}
```bash
hashcat -m 0 -a 0 hash.txt wordlist.txt -r /usr/share/hashcat/rules/rockyou-30000.rule
```
{% endcode %}

{% code title="d3ad0ne rule set — comprehensive mutations" overflow="wrap" %}
```bash
hashcat -m 0 -a 0 hash.txt wordlist.txt -r /usr/share/hashcat/rules/d3ad0ne.rule
```
{% endcode %}

{% code title="Password1 style rules — common corporate password patterns" overflow="wrap" %}
```bash
hashcat -m 0 -a 0 hash.txt wordlist.txt -r /usr/share/hashcat/rules/Passw0rd_1337.rule
```
{% endcode %}

</details>

<details open>

<summary>Performance &amp; Status</summary>

{% code title="-O: Optimized kernel — faster but limits max password length to ~32" overflow="wrap" %}
```bash
hashcat -m 0 hash.txt wordlist.txt -O
```
{% endcode %}

{% code title="-w 3: Workload profile (1-4, higher = more GPU usage)" overflow="wrap" %}
```bash
hashcat -m 0 hash.txt wordlist.txt -w 3
```
{% endcode %}

{% code title="Name the session for checkpointing" overflow="wrap" %}
```bash
hashcat -m 0 hash.txt wordlist.txt --session mysession
```
{% endcode %}

{% code title="Restore/resume a saved session" overflow="wrap" %}
```bash
hashcat --restore --session mysession
```
{% endcode %}

{% code title="--show: Display already-cracked hashes from potfile" overflow="wrap" %}
```bash
hashcat --show -m 0 hash.txt
```
{% endcode %}

{% code title="Show status every 10 seconds" overflow="wrap" %}
```bash
hashcat -m 0 hash.txt wordlist.txt --status --status-timer=10
```
{% endcode %}

</details>

<details open>

<summary>Preparing Hashes</summary>

{% code title="Extract sha512crypt hashes from /etc/shadow" overflow="wrap" %}
```bash
cat /etc/shadow | cut -d: -f2 | grep '$6$' > shadow_hashes.txt
```
{% endcode %}

{% code title="Extract NTLM hashes from SAM/SYSTEM (offline)" overflow="wrap" %}
```bash
impacket-secretsdump -sam SAM -system SYSTEM LOCAL
```
{% endcode %}

{% code title="DCSync NTLM hashes from domain controller" overflow="wrap" %}
```bash
impacket-secretsdump domain/user:pass@dc-ip
```
{% endcode %}

{% code title="Extract Kerberoast hashes via PowerShell" overflow="wrap" %}
```powershell
Invoke-Kerberoast -OutputFormat Hashcat | Select-Object -ExpandProperty Hash
```
{% endcode %}

</details>
