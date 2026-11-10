---
title: "Wireshark Cheat Sheet: Filters, PCAP Analysis and tshark"
description: >-
  Wireshark, tshark and tcpdump references for capture filters, protocol inspection, session analysis, credential clues and transferred file extraction.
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

# Wireshark

## Wireshark & PCAP Analysis — Cheat Sheet

{% hint style="info" %}
**What is Wireshark?**

Wireshark inspects captured network packets. Capture filters decide what is saved, while display filters let you investigate protocol fields and conversations afterwards.
{% endhint %}

<details open>

<summary>Capture vs Display Filters (BPF)</summary>

{% code title="Wireshark “Capture &gt; Options &gt; Capture filter” or tcpdump expression" overflow="wrap" %}
```bash
host 10.0.0.5
```
{% endcode %}

{% code title="BPF; combine with and/or/not" overflow="wrap" %}
```text
port 80 or port 443
```
{% endcode %}

{% code title="BPF" overflow="wrap" %}
```text
net 192.168.1.0/24 and not arp
```
{% endcode %}

{% code title="Wireshark display-filter bar (green = valid)" overflow="wrap" %}
```text
http.request and ip.addr == 192.168.1.10
```
{% endcode %}

{% code title="Wireshark display bar" overflow="wrap" %}
```text
tcp.flags.syn == 1 and tcp.flags.ack == 0
```
{% endcode %}

</details>

<details open>

<summary>Essential Display Filters</summary>

{% code title="&amp;&amp; / and are interchangeable" overflow="wrap" %}
```text
ip.addr == 10.0.0.5 && tcp.port == 443
```
{% endcode %}

{% code title="also http.response.code == 500 for errors" overflow="wrap" %}
```text
http.request.method == "POST"
```
{% endcode %}

{% code title="dns.flags.response == 0 for queries only" overflow="wrap" %}
```text
dns.qry.name contains "example.com"
```
{% endcode %}

{% code title="tls.handshake.extensions_server_name for the SNI value" overflow="wrap" %}
```text
tls.handshake.type == 1
```
{% endcode %}

{% code title="Follow stream reconstructs both directions" overflow="wrap" %}
```text
tcp.stream eq 3
```
{% endcode %}

{% code title="Wireshark expert analysis fields" overflow="wrap" %}
```text
tcp.analysis.retransmission || tcp.analysis.zero_window
```
{% endcode %}

</details>

<details open>

<summary>Credential &amp; Data Extraction</summary>

{% code title="echo dXNlcjpwYXNz | base64 -d" overflow="wrap" %}
```text
http.authorization
```
{% endcode %}

{% code title="ftp-data carries transferred files" overflow="wrap" %}
```text
ftp.request.command == "USER" || ftp.request.command == "PASS"
```
{% endcode %}

{% code title="port 23" overflow="wrap" %}
```bash
telnet
```
{% endcode %}

{% code title="plaintext HTTP only" overflow="wrap" %}
```text
http.request and (http.request.uri contains "login" or http.request.uri contains "pass")
```
{% endcode %}

{% code title="case-sensitive; use matches for regex" overflow="wrap" %}
```text
frame contains "password"
```
{% endcode %}

{% code title="plaintext HTTP" overflow="wrap" %}
```text
http.request.method == "POST" and http.content_type contains "urlencoded"
```
{% endcode %}

</details>

<details open>

<summary>File &amp; Object Extraction</summary>

{% code title="also available for SMB, FTP-DATA, TFTP, IMF, DICOM" overflow="wrap" %}
```text
File > Export Objects > HTTP
```
{% endcode %}

{% code title="pair with Export Objects" overflow="wrap" %}
```text
http.response and http.content_type contains "application/octet-stream"
```
{% endcode %}

{% code title="smb / tftp / imf also supported" overflow="wrap" %}
```bash
tshark -r capture.pcap --export-objects http,./out/
```
{% endcode %}

{% code title="binwalk -e also works for embedded files" overflow="wrap" %}
```text
foremost -i capture.pcap -o carved/
```
{% endcode %}

{% code title="adjust field to the dissected layer" overflow="wrap" %}
```bash
tshark -r capture.pcap -Y "data-text-lines" -T fields -e data.text
```
{% endcode %}

</details>

<details open>

<summary>tshark CLI One-Liners</summary>

{% code title="-Y = display filter, -T fields -e = columns" overflow="wrap" %}
```bash
tshark -r capture.pcap -Y "http.request" -T fields -e ip.src -e http.host -e http.request.uri
```
{% endcode %}

{% code title="-z io,phs for a protocol hierarchy" overflow="wrap" %}
```bash
tshark -r capture.pcap -q -z conv,tcp
```
{% endcode %}

{% code title="pipe to grep for filtering" overflow="wrap" %}
```bash
tshark -r capture.pcap -Y "dns" -T fields -e dns.qry.name | sort -u
```
{% endcode %}

{% code title="-i for interface; needs capture privileges" overflow="wrap" %}
```bash
tshark -i en0 -f "tcp port 80" -Y "http.request" -T fields -e http.host
```
{% endcode %}

{% code title="use ,raw, for hex/binary" overflow="wrap" %}
```bash
tshark -r capture.pcap -z follow,tcp,ascii,5
```
{% endcode %}

</details>

<details open>

<summary>tcpdump &amp; ngrep</summary>

{% code title="-s 0 = no snaplen truncation" overflow="wrap" %}
```bash
tcpdump -i eth0 -w capture.pcap -s 0 'tcp port 80'
```
{% endcode %}

{% code title="-X for hex+ASCII" overflow="wrap" %}
```bash
tcpdump -nn -r capture.pcap -A 'tcp port 80'
```
{% endcode %}

{% code title="-C rotates by size in MB" overflow="wrap" %}
```bash
tcpdump -i eth0 -G 3600 -w 'cap-%Y%m%d-%H%M%S.pcap'
```
{% endcode %}

{% code title="-I reads / -O writes a pcap" overflow="wrap" %}
```text
ngrep -q -W byline -d eth0 'POST|pass' 'tcp port 80'
```
{% endcode %}

{% code title="works on any saved pcap" overflow="wrap" %}
```text
ngrep -q -I capture.pcap 'USER|PASS' 'tcp port 21'
```
{% endcode %}

</details>
