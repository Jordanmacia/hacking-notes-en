---
title: Wireshark
description: >-
  Wireshark filters and command-line workflows for narrowing packet captures,
  reconstructing sessions, and extracting useful network evidence.
icon: microchip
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

# Wireshark

## Wireshark & PCAP Analysis — Cheat Sheet

{% hint style="info" %}
**What is Wireshark?**

Wireshark inspects captured network packets. Capture filters decide what is saved, while display filters let you investigate protocol fields and conversations afterwards.
{% endhint %}

<details open>
<summary>Capture & Display Filters</summary>

{% code title="Capture traffic for one host" overflow="wrap" %}
```text
host 10.0.0.5
```
{% endcode %}
{% code title="Capture web-service ports" overflow="wrap" %}
```text
port 80 or port 443
```
{% endcode %}
{% code title="Capture a subnet without ARP" overflow="wrap" %}
```text
net 192.168.1.0/24 and not arp
```
{% endcode %}
{% code title="Show HTTP requests for one address" overflow="wrap" %}
```text
http.request and ip.addr == 192.168.1.10
```
{% endcode %}
{% code title="Find initial TCP handshakes" overflow="wrap" %}
```text
tcp.flags.syn == 1 and tcp.flags.ack == 0
```
{% endcode %}
{% code title="Filter by host and TCP port" overflow="wrap" %}
```text
ip.addr == 10.0.0.5 && tcp.port == 443
```
{% endcode %}
</details>

<details open>
<summary>Protocol & Session Triage</summary>

{% code title="List HTTP POST requests" overflow="wrap" %}
```text
http.request.method == "POST"
```
{% endcode %}
{% code title="Find matching DNS lookups" overflow="wrap" %}
```text
dns.qry.name contains "example.com"
```
{% endcode %}
{% code title="Inspect TLS ClientHello packets" overflow="wrap" %}
```text
tls.handshake.type == 1
```
{% endcode %}
{% code title="Show one TCP conversation" overflow="wrap" %}
```text
tcp.stream eq 3
```
{% endcode %}
{% code title="Spot retransmissions and stalled windows" overflow="wrap" %}
```text
tcp.analysis.retransmission || tcp.analysis.zero_window
```
{% endcode %}
</details>

<details open>
<summary>Cleartext Credentials & Forms</summary>

{% code title="Find HTTP authorization headers" overflow="wrap" %}
```text
http.authorization
```
{% endcode %}
{% code title="Locate FTP login commands" overflow="wrap" %}
```text
ftp.request.command == "USER" || ftp.request.command == "PASS"
```
{% endcode %}
{% code title="Show Telnet traffic" overflow="wrap" %}
```text
telnet
```
{% endcode %}
{% code title="Hunt HTTP login paths" overflow="wrap" %}
```text
http.request and (http.request.uri contains "login" or http.request.uri contains "pass")
```
{% endcode %}
{% code title="Search packet bytes for a password string" overflow="wrap" %}
```text
frame contains "password"
```
{% endcode %}
{% code title="Show URL-encoded form submissions" overflow="wrap" %}
```text
http.request.method == "POST" and http.content_type contains "urlencoded"
```
{% endcode %}
</details>

<details open>
<summary>Files & Reassembled Data</summary>

{% code title="Export HTTP objects from the interface" overflow="wrap" %}
```text
File > Export Objects > HTTP
```
{% endcode %}
{% code title="Locate binary HTTP responses" overflow="wrap" %}
```text
http.response and http.content_type contains "application/octet-stream"
```
{% endcode %}
{% code title="Export HTTP objects with tshark" overflow="wrap" %}
```bash
tshark -r capture.pcap --export-objects http,./out/
```
{% endcode %}
Raw carving may recover contiguous file signatures, but it does not reassemble TCP streams. Prefer protocol-aware object export for transferred files.

{% code title="Try raw signature carving on capture bytes" overflow="wrap" %}
```bash
foremost -i capture.pcap -o carved/
```
{% endcode %}
{% code title="Print reassembled text lines" overflow="wrap" %}
```bash
tshark -r capture.pcap -Y "data-text-lines" -T fields -e data.text
```
{% endcode %}
</details>

<details open>
<summary>tshark Workflows</summary>

{% code title="Build an HTTP request log" overflow="wrap" %}
```bash
tshark -r capture.pcap -Y "http.request" -T fields -e ip.src -e http.host -e http.request.uri
```
{% endcode %}
{% code title="Summarize TCP conversations" overflow="wrap" %}
```bash
tshark -r capture.pcap -q -z conv,tcp
```
{% endcode %}
{% code title="List unique queried domains" overflow="wrap" %}
```bash
tshark -r capture.pcap -Y "dns" -T fields -e dns.qry.name | sort -u
```
{% endcode %}
{% code title="Stream live HTTP hostnames" overflow="wrap" %}
```bash
tshark -i en0 -f "tcp port 80" -Y "http.request" -T fields -e http.host
```
{% endcode %}
{% code title="Read one TCP stream as ASCII" overflow="wrap" %}
```bash
tshark -r capture.pcap -z follow,tcp,ascii,5
```
{% endcode %}
</details>

<details open>
<summary>tcpdump & ngrep</summary>

{% code title="Write a full-packet HTTP capture" overflow="wrap" %}
```bash
tcpdump -i eth0 -w capture.pcap -s 0 'tcp port 80'
```
{% endcode %}
{% code title="Read HTTP payloads as ASCII" overflow="wrap" %}
```bash
tcpdump -nn -r capture.pcap -A 'tcp port 80'
```
{% endcode %}
{% code title="Rotate long-running captures hourly" overflow="wrap" %}
```bash
tcpdump -i eth0 -G 3600 -w 'cap-%Y%m%d-%H%M%S.pcap'
```
{% endcode %}
{% code title="Search live HTTP packets with ngrep" overflow="wrap" %}
```bash
ngrep -q -W byline -d eth0 'POST|pass' 'tcp port 80'
```
{% endcode %}
{% code title="Search a PCAP for FTP login lines" overflow="wrap" %}
```bash
ngrep -q -I capture.pcap 'USER|PASS' 'tcp port 21'
```
{% endcode %}
</details>
