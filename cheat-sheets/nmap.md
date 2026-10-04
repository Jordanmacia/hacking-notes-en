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

{% code title="Discover live hosts on a subnet" overflow="wrap" %}
```bash
nmap -sn 192.168.1.0/24
```
{% endcode %}
{% code title="Probe with several ICMP packet types" overflow="wrap" %}
```bash
nmap -sn -PE -PP -PM 192.168.1.0/24
```
{% endcode %}
{% code title="Skip discovery for a known target" overflow="wrap" %}
```bash
nmap -Pn 10.10.10.10
```
{% endcode %}
{% code title="Use TCP SYN probes" overflow="wrap" %}
```bash
nmap -sn -PS22,80,443 192.168.1.0/24
```
{% endcode %}
{% code title="Use TCP ACK probes" overflow="wrap" %}
```bash
nmap -sn -PA80,443 192.168.1.0/24
```
{% endcode %}
{% code title="Resolve through a chosen DNS server" overflow="wrap" %}
```bash
nmap -sn --dns-servers 8.8.8.8 192.168.1.0/24
```
{% endcode %}
</details>

<details open>
<summary>Port Scanning</summary>

{% code title="TCP SYN scan" overflow="wrap" %}
```bash
nmap -sS 10.10.10.10
```
{% endcode %}
{% code title="TCP connect scan" overflow="wrap" %}
```bash
nmap -sT 10.10.10.10
```
{% endcode %}
{% code title="Check selected UDP ports" overflow="wrap" %}
```bash
nmap -sU -p 53,161,500 10.10.10.10
```
{% endcode %}
{% code title="Map packet-filter behaviour with ACK" overflow="wrap" %}
```bash
nmap -sA 10.10.10.10
```
{% endcode %}
{% code title="Scan every TCP port" overflow="wrap" %}
```bash
nmap -p- 10.10.10.10
```
{% endcode %}
{% code title="Check an explicit port set" overflow="wrap" %}
```bash
nmap -p 22,80,443,8080,8443 10.10.10.10
```
{% endcode %}
{% code title="Scan the 100 most common ports" overflow="wrap" %}
```bash
nmap --top-ports 100 10.10.10.10
```
{% endcode %}
{% code title="TCP null scan" overflow="wrap" %}
```bash
nmap -sN 10.10.10.10
```
{% endcode %}
{% code title="TCP FIN scan" overflow="wrap" %}
```bash
nmap -sF 10.10.10.10
```
{% endcode %}
{% code title="TCP Xmas scan" overflow="wrap" %}
```bash
nmap -sX 10.10.10.10
```
{% endcode %}
</details>

<details open>
<summary>Service Identification</summary>

{% code title="Identify service versions" overflow="wrap" %}
```bash
nmap -sV 10.10.10.10
```
{% endcode %}
{% code title="Increase version-probe intensity" overflow="wrap" %}
```bash
nmap -sV --version-intensity 9 10.10.10.10
```
{% endcode %}
{% code title="Attempt operating-system detection" overflow="wrap" %}
```bash
nmap -O 10.10.10.10
```
{% endcode %}
{% code title="Run the aggressive profile" overflow="wrap" %}
```bash
nmap -A 10.10.10.10
```
{% endcode %}
{% code title="Combine versions with default scripts" overflow="wrap" %}
```bash
nmap -sV -sC 10.10.10.10
```
{% endcode %}
</details>

<details open>
<summary>NSE Scripts</summary>

{% code title="Run the vulnerability script category" overflow="wrap" %}
```bash
nmap --script vuln 10.10.10.10
```
{% endcode %}
{% code title="Run Nmap's default scripts" overflow="wrap" %}
```bash
nmap --script default 10.10.10.10
```
{% endcode %}
{% code title="Run the safe script category" overflow="wrap" %}
```bash
nmap --script safe 10.10.10.10
```
{% endcode %}
{% code title="Check authentication-related scripts" overflow="wrap" %}
```bash
nmap --script auth 10.10.10.10
```
{% endcode %}
{% code title="Enumerate HTTP content" overflow="wrap" %}
```bash
nmap --script http-enum 10.10.10.10
```
{% endcode %}
{% code title="Check SMB for MS17-010" overflow="wrap" %}
```bash
nmap --script smb-vuln-ms17-010 -p 445 10.10.10.10
```
{% endcode %}
{% code title="Check TLS for Heartbleed" overflow="wrap" %}
```bash
nmap --script ssl-heartbleed -p 443 10.10.10.10
```
{% endcode %}
{% code title="Collect HTTP titles across a range" overflow="wrap" %}
```bash
nmap --script=http-title -p 80,443,8080,8443 192.168.1.0/24
```
{% endcode %}
</details>

<details open>
<summary>Timing & Performance</summary>

{% code title="Use the most conservative timing template" overflow="wrap" %}
```bash
nmap -T0 10.10.10.10
```
{% endcode %}
{% code title="Use a slow timing template" overflow="wrap" %}
```bash
nmap -T1 10.10.10.10
```
{% endcode %}
{% code title="Use normal timing" overflow="wrap" %}
```bash
nmap -T3 10.10.10.10
```
{% endcode %}
{% code title="Use aggressive timing on reliable networks" overflow="wrap" %}
```bash
nmap -T4 10.10.10.10
```
{% endcode %}
{% code title="Use the fastest timing template" overflow="wrap" %}
```bash
nmap -T5 10.10.10.10
```
{% endcode %}
{% code title="Set a minimum packet rate" overflow="wrap" %}
```bash
nmap --min-rate 1000 -p- 10.10.10.10
```
{% endcode %}
</details>

<details open>
<summary>Packet Evasion Options</summary>

{% code title="Add random decoy hosts" overflow="wrap" %}
```bash
nmap -D RND:10 10.10.10.10
```
{% endcode %}
{% code title="Specify decoy addresses" overflow="wrap" %}
```bash
nmap -D 192.168.1.100,192.168.1.101,ME 10.10.10.10
```
{% endcode %}
{% code title="Fragment probe packets" overflow="wrap" %}
```bash
nmap -f 10.10.10.10
```
{% endcode %}
{% code title="Set a source port" overflow="wrap" %}
```bash
nmap --source-port 53 10.10.10.10
```
{% endcode %}
{% code title="Randomize the host order" overflow="wrap" %}
```bash
nmap --randomize-hosts 192.168.1.0/24
```
{% endcode %}
{% code title="Perform an idle scan" overflow="wrap" %}
```bash
nmap -sI zombie_host 10.10.10.10
```
{% endcode %}
</details>

<details open>
<summary>Output & Logging</summary>

{% code title="Write normal output" overflow="wrap" %}
```bash
nmap -oN output.txt 10.10.10.10
```
{% endcode %}
{% code title="Write XML output" overflow="wrap" %}
```bash
nmap -oX output.xml 10.10.10.10
```
{% endcode %}
{% code title="Write grepable output" overflow="wrap" %}
```bash
nmap -oG output.gnmap 10.10.10.10
```
{% endcode %}
{% code title="Save every output format" overflow="wrap" %}
```bash
nmap -oA output 10.10.10.10
```
{% endcode %}
{% code title="Increase console verbosity" overflow="wrap" %}
```bash
nmap -v 10.10.10.10
```
{% endcode %}
</details>
