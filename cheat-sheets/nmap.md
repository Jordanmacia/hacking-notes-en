---
title: "Nmap Cheat Sheet: Port Scanning, Service Detection and NSE"
description: >-
  Nmap commands for host discovery, port scans, service detection, NSE scripts, timing controls, packet variations and scan result exports.
icon: network-wired
layout:
  width: default
  title:
    visible: true
  description: { visible: true }
  tableOfContents: { visible: true }
  outline: { visible: true }
  pagination: { visible: true }
  metadata: { visible: true }
  tags: { visible: true }
  actions: { visible: true }
  anchors: { visible: true }
---

# Nmap

## Nmap Scanning — Cheat Sheet

{% hint style="info" %}
**What is Nmap?**

Nmap maps network exposure by finding reachable hosts, listening ports, and the services behind them. Scan type, timing, and scripts should match the question you need to answer.
{% endhint %}

<details open>

<summary>Host Discovery</summary>

{% code title="Ping sweep — discover live hosts without port scanning" overflow="wrap" %}
```bash
nmap -sn 192.168.1.0/24
```
{% endcode %}

{% code title="ICMP echo, timestamp, and netmask ping sweep" overflow="wrap" %}
```bash
nmap -sn -PE -PP -PM 192.168.1.0/24
```
{% endcode %}

{% code title="Skip host discovery — treat target as online (useful when ICMP is blocked)" overflow="wrap" %}
```bash
nmap -Pn 10.10.10.10
```
{% endcode %}

{% code title="TCP SYN ping on specific ports" overflow="wrap" %}
```bash
nmap -PS22,80,443 192.168.1.0/24
```
{% endcode %}

{% code title="TCP ACK ping — good for bypassing stateful firewalls" overflow="wrap" %}
```bash
nmap -PA80,443 192.168.1.0/24
```
{% endcode %}

{% code title="Ping sweep using specific DNS server" overflow="wrap" %}
```bash
nmap -sn --dns-servers 8.8.8.8 192.168.1.0/24
```
{% endcode %}

</details>

<details open>

<summary>Port Scanning</summary>

{% code title="SYN (stealth) scan — default when run as root, half-open connection" overflow="wrap" %}
```bash
nmap -sS 10.10.10.10
```
{% endcode %}

{% code title="TCP connect scan — full connection, no root required" overflow="wrap" %}
```bash
nmap -sT 10.10.10.10
```
{% endcode %}

{% code title="UDP scan on common ports (DNS, SNMP, IKE)" overflow="wrap" %}
```bash
nmap -sU -p 53,161,500 10.10.10.10
```
{% endcode %}

{% code title="ACK scan — map firewall rules, determine filtered vs unfiltered" overflow="wrap" %}
```bash
nmap -sA 10.10.10.10
```
{% endcode %}

{% code title="Scan all 65535 ports" overflow="wrap" %}
```bash
nmap -p- 10.10.10.10
```
{% endcode %}

{% code title="Scan specific ports" overflow="wrap" %}
```bash
nmap -p 22,80,443,8080,8443 10.10.10.10
```
{% endcode %}

{% code title="Scan top 100 most common ports" overflow="wrap" %}
```bash
nmap --top-ports 100 10.10.10.10
```
{% endcode %}

{% code title="Null scan — no flags set, may bypass some firewalls" overflow="wrap" %}
```bash
nmap -sN 10.10.10.10
```
{% endcode %}

{% code title="FIN scan — FIN flag only, may bypass stateless packet filters" overflow="wrap" %}
```bash
nmap -sF 10.10.10.10
```
{% endcode %}

{% code title="Xmas scan — FIN, PSH, URG flags set" overflow="wrap" %}
```bash
nmap -sX 10.10.10.10
```
{% endcode %}

</details>

<details open>

<summary>Service &amp; Version Detection</summary>

{% code title="Service/version detection on open ports" overflow="wrap" %}
```bash
nmap -sV 10.10.10.10
```
{% endcode %}

{% code title="Aggressive version detection (0-9 scale, higher = more probes)" overflow="wrap" %}
```bash
nmap -sV --version-intensity 9 10.10.10.10
```
{% endcode %}

{% code title="OS detection (requires root)" overflow="wrap" %}
```bash
nmap -O 10.10.10.10
```
{% endcode %}

{% code title="Aggressive scan: OS, version, scripts, traceroute (-O -sV -sC --traceroute)" overflow="wrap" %}
```bash
nmap -A 10.10.10.10
```
{% endcode %}

{% code title="Service version + default NSE scripts" overflow="wrap" %}
```bash
nmap -sV -sC 10.10.10.10
```
{% endcode %}

</details>

<details open>

<summary>NSE Scripts</summary>

{% code title="Run all vulnerability detection scripts" overflow="wrap" %}
```bash
nmap --script vuln 10.10.10.10
```
{% endcode %}

{% code title="Run default script set (same as -sC)" overflow="wrap" %}
```bash
nmap --script default 10.10.10.10
```
{% endcode %}

{% code title="Run safe scripts only — minimal impact on target" overflow="wrap" %}
```bash
nmap --script safe 10.10.10.10
```
{% endcode %}

{% code title="Check for default/weak credentials across services" overflow="wrap" %}
```bash
nmap --script auth 10.10.10.10
```
{% endcode %}

{% code title="Enumerate web server directories and files" overflow="wrap" %}
```bash
nmap --script http-enum 10.10.10.10
```
{% endcode %}

{% code title="Check for EternalBlue (MS17-010) — WannaCry vulnerability" overflow="wrap" %}
```bash
nmap --script smb-vuln-ms17-010 -p 445 10.10.10.10
```
{% endcode %}

{% code title="Check for Heartbleed vulnerability" overflow="wrap" %}
```bash
nmap --script ssl-heartbleed -p 443 10.10.10.10
```
{% endcode %}

{% code title="Grab HTTP page titles across subnet" overflow="wrap" %}
```bash
nmap --script=http-title -p 80,443,8080,8443 192.168.1.0/24
```
{% endcode %}

</details>

<details open>

<summary>Timing &amp; Performance</summary>

{% code title="Paranoid — very slow, IDS evasion" overflow="wrap" %}
```bash
nmap -T0 10.10.10.10
```
{% endcode %}

{% code title="Sneaky — slow, IDS evasion" overflow="wrap" %}
```bash
nmap -T1 10.10.10.10
```
{% endcode %}

{% code title="Normal — default timing" overflow="wrap" %}
```bash
nmap -T3 10.10.10.10
```
{% endcode %}

{% code title="Aggressive — fast, assumes reliable network" overflow="wrap" %}
```bash
nmap -T4 10.10.10.10
```
{% endcode %}

{% code title="Insane — very fast, may miss ports on unreliable networks" overflow="wrap" %}
```bash
nmap -T5 10.10.10.10
```
{% endcode %}

{% code title="Minimum 1000 packets/sec — fast full port scan" overflow="wrap" %}
```bash
nmap --min-rate 1000 -p- 10.10.10.10
```
{% endcode %}

</details>

<details open>

<summary>IDS Evasion</summary>

{% code title="Decoy scan — 10 random decoys mask the real scanner IP" overflow="wrap" %}
```bash
nmap -D RND:10 10.10.10.10
```
{% endcode %}

{% code title="Decoy scan with specific decoy IPs" overflow="wrap" %}
```bash
nmap -D 192.168.1.100,192.168.1.101,ME 10.10.10.10
```
{% endcode %}

{% code title="Fragment packets — may bypass simple packet filters" overflow="wrap" %}
```bash
nmap -f 10.10.10.10
```
{% endcode %}

{% code title="Spoof source port 53 (DNS) — may bypass firewalls allowing DNS traffic" overflow="wrap" %}
```bash
nmap --source-port 53 10.10.10.10
```
{% endcode %}

{% code title="Randomize host scanning order — reduces detection signatures" overflow="wrap" %}
```bash
nmap --randomize-hosts 192.168.1.0/24
```
{% endcode %}

{% code title="Idle/zombie scan — completely blind, uses zombie host IP" overflow="wrap" %}
```bash
nmap -sI zombie_host 10.10.10.10
```
{% endcode %}

</details>

<details open>

<summary>Output</summary>

{% code title="Normal output to file" overflow="wrap" %}
```bash
nmap -oN output.txt 10.10.10.10
```
{% endcode %}

{% code title="XML output (parseable by Metasploit, etc.)" overflow="wrap" %}
```bash
nmap -oX output.xml 10.10.10.10
```
{% endcode %}

{% code title="Grepable output" overflow="wrap" %}
```bash
nmap -oG output.gnmap 10.10.10.10
```
{% endcode %}

{% code title="All formats simultaneously (.nmap, .xml, .gnmap)" overflow="wrap" %}
```bash
nmap -oA output 10.10.10.10
```
{% endcode %}

{% code title="Verbose output — see progress in real time" overflow="wrap" %}
```bash
nmap -v 10.10.10.10
```
{% endcode %}

</details>
