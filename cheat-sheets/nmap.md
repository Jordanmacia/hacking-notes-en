---
title: Nmap
description: >-
  Nmap commands for discovering systems, mapping exposed ports, identifying
  services, and recording network-scan results.
icon: syringe
layout:
  width: default
  title: { visible: true }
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
```text
nmap -sn 192.168.1.0/24
```
{% endcode %}

{% code title="ICMP echo, timestamp, and netmask ping sweep" overflow="wrap" %}
```text
nmap -sn -PE -PP -PM 192.168.1.0/24
```
{% endcode %}

{% code title="Skip host discovery — treat target as online (useful when ICMP is blocked)" overflow="wrap" %}
```text
nmap -Pn 10.10.10.10
```
{% endcode %}

{% code title="TCP SYN ping on specific ports" overflow="wrap" %}
```text
nmap -PS22,80,443 192.168.1.0/24
```
{% endcode %}

{% code title="TCP ACK ping — good for bypassing stateful firewalls" overflow="wrap" %}
```text
nmap -PA80,443 192.168.1.0/24
```
{% endcode %}

{% code title="Ping sweep using specific DNS server" overflow="wrap" %}
```text
nmap -sn --dns-servers 8.8.8.8 192.168.1.0/24
```
{% endcode %}

</details>

<details open>

<summary>Port Scanning</summary>

{% code title="SYN (stealth) scan — default when run as root, half-open connection" overflow="wrap" %}
```text
nmap -sS 10.10.10.10
```
{% endcode %}

{% code title="TCP connect scan — full connection, no root required" overflow="wrap" %}
```text
nmap -sT 10.10.10.10
```
{% endcode %}

{% code title="UDP scan on common ports (DNS, SNMP, IKE)" overflow="wrap" %}
```text
nmap -sU -p 53,161,500 10.10.10.10
```
{% endcode %}

{% code title="ACK scan — map firewall rules, determine filtered vs unfiltered" overflow="wrap" %}
```text
nmap -sA 10.10.10.10
```
{% endcode %}

{% code title="Scan all 65535 ports" overflow="wrap" %}
```text
nmap -p- 10.10.10.10
```
{% endcode %}

{% code title="Scan specific ports" overflow="wrap" %}
```text
nmap -p 22,80,443,8080,8443 10.10.10.10
```
{% endcode %}

{% code title="Scan top 100 most common ports" overflow="wrap" %}
```text
nmap --top-ports 100 10.10.10.10
```
{% endcode %}

{% code title="Null scan — no flags set, may bypass some firewalls" overflow="wrap" %}
```text
nmap -sN 10.10.10.10
```
{% endcode %}

{% code title="FIN scan — FIN flag only, may bypass stateless packet filters" overflow="wrap" %}
```text
nmap -sF 10.10.10.10
```
{% endcode %}

{% code title="Xmas scan — FIN, PSH, URG flags set" overflow="wrap" %}
```text
nmap -sX 10.10.10.10
```
{% endcode %}

</details>

<details open>

<summary>Service &amp; Version Detection</summary>

{% code title="Service/version detection on open ports" overflow="wrap" %}
```text
nmap -sV 10.10.10.10
```
{% endcode %}

{% code title="Aggressive version detection (0-9 scale, higher = more probes)" overflow="wrap" %}
```text
nmap -sV --version-intensity 9 10.10.10.10
```
{% endcode %}

{% code title="OS detection (requires root)" overflow="wrap" %}
```text
nmap -O 10.10.10.10
```
{% endcode %}

{% code title="Aggressive scan: OS, version, scripts, traceroute (-O -sV -sC --traceroute)" overflow="wrap" %}
```text
nmap -A 10.10.10.10
```
{% endcode %}

{% code title="Service version + default NSE scripts" overflow="wrap" %}
```text
nmap -sV -sC 10.10.10.10
```
{% endcode %}

</details>

<details open>

<summary>NSE Scripts</summary>

{% code title="Run all vulnerability detection scripts" overflow="wrap" %}
```text
nmap --script vuln 10.10.10.10
```
{% endcode %}

{% code title="Run default script set (same as -sC)" overflow="wrap" %}
```text
nmap --script default 10.10.10.10
```
{% endcode %}

{% code title="Run safe scripts only — minimal impact on target" overflow="wrap" %}
```text
nmap --script safe 10.10.10.10
```
{% endcode %}

{% code title="Check for default/weak credentials across services" overflow="wrap" %}
```text
nmap --script auth 10.10.10.10
```
{% endcode %}

{% code title="Enumerate web server directories and files" overflow="wrap" %}
```text
nmap --script http-enum 10.10.10.10
```
{% endcode %}

{% code title="Check for EternalBlue (MS17-010) — WannaCry vulnerability" overflow="wrap" %}
```text
nmap --script smb-vuln-ms17-010 -p 445 10.10.10.10
```
{% endcode %}

{% code title="Check for Heartbleed vulnerability" overflow="wrap" %}
```text
nmap --script ssl-heartbleed -p 443 10.10.10.10
```
{% endcode %}

{% code title="Grab HTTP page titles across subnet" overflow="wrap" %}
```text
nmap --script=http-title -p 80,443,8080,8443 192.168.1.0/24
```
{% endcode %}

</details>

<details open>

<summary>Timing &amp; Performance</summary>

{% code title="Paranoid — very slow, IDS evasion" overflow="wrap" %}
```text
nmap -T0 10.10.10.10
```
{% endcode %}

{% code title="Sneaky — slow, IDS evasion" overflow="wrap" %}
```text
nmap -T1 10.10.10.10
```
{% endcode %}

{% code title="Normal — default timing" overflow="wrap" %}
```text
nmap -T3 10.10.10.10
```
{% endcode %}

{% code title="Aggressive — fast, assumes reliable network" overflow="wrap" %}
```text
nmap -T4 10.10.10.10
```
{% endcode %}

{% code title="Insane — very fast, may miss ports on unreliable networks" overflow="wrap" %}
```text
nmap -T5 10.10.10.10
```
{% endcode %}

{% code title="Minimum 1000 packets/sec — fast full port scan" overflow="wrap" %}
```text
nmap --min-rate 1000 -p- 10.10.10.10
```
{% endcode %}

</details>

<details open>

<summary>IDS Evasion</summary>

{% code title="Decoy scan — 10 random decoys mask the real scanner IP" overflow="wrap" %}
```text
nmap -D RND:10 10.10.10.10
```
{% endcode %}

{% code title="Decoy scan with specific decoy IPs" overflow="wrap" %}
```text
nmap -D 192.168.1.100,192.168.1.101,ME 10.10.10.10
```
{% endcode %}

{% code title="Fragment packets — may bypass simple packet filters" overflow="wrap" %}
```text
nmap -f 10.10.10.10
```
{% endcode %}

{% code title="Spoof source port 53 (DNS) — may bypass firewalls allowing DNS traffic" overflow="wrap" %}
```text
nmap --source-port 53 10.10.10.10
```
{% endcode %}

{% code title="Randomize host scanning order — reduces detection signatures" overflow="wrap" %}
```text
nmap --randomize-hosts 192.168.1.0/24
```
{% endcode %}

{% code title="Idle/zombie scan — completely blind, uses zombie host IP" overflow="wrap" %}
```text
nmap -sI zombie_host 10.10.10.10
```
{% endcode %}

</details>

<details open>

<summary>Output</summary>

{% code title="Normal output to file" overflow="wrap" %}
```text
nmap -oN output.txt 10.10.10.10
```
{% endcode %}

{% code title="XML output (parseable by Metasploit, etc.)" overflow="wrap" %}
```text
nmap -oX output.xml 10.10.10.10
```
{% endcode %}

{% code title="Grepable output" overflow="wrap" %}
```text
nmap -oG output.gnmap 10.10.10.10
```
{% endcode %}

{% code title="All formats simultaneously (.nmap, .xml, .gnmap)" overflow="wrap" %}
```text
nmap -oA output 10.10.10.10
```
{% endcode %}

{% code title="Verbose output — see progress in real time" overflow="wrap" %}
```text
nmap -v 10.10.10.10
```
{% endcode %}

</details>
