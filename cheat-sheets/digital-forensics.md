---
title: Digital Forensics
description: >-
  Forensic triage for file identity, integrity, disk-image offsets, filesystem timelines, and memory artifacts.
icon: flask-vial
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

# Digital Forensics

## Digital Forensics — Cheat Sheet

{% hint style="info" %}
**What is Digital Forensics?**

Digital forensics reconstructs activity from preserved data and recorded observations. Work on copies, retain acquisition metadata, and distinguish original timestamps from those introduced by extraction or analysis.
{% endhint %}

<details open>

<summary>File &amp; Disk Triage</summary>

{% code title="type confusion" overflow="wrap" %}
```text
file suspicious.bin
```
{% endcode %}

{% code title="embedded data" overflow="wrap" %}
```text
binwalk -e firmware.bin
```
{% endcode %}

{% code title="deleted-file recovery" overflow="wrap" %}
```text
foremost -i image.dd -o carved/
```
{% endcode %}

{% code title="deep recovery" overflow="wrap" %}
```text
photorec image.dd
```
{% endcode %}

{% code title="hidden text" overflow="wrap" %}
```text
strings -e l -n 8 file.bin
```
{% endcode %}

</details>

<details open>

<summary>Memory Analysis (Volatility 3)</summary>

{% code title="Volatility 3 auto-detects profiles" overflow="wrap" %}
```text
vol -f mem.raw windows.info
```
{% endcode %}

{% code title="process triage" overflow="wrap" %}
```text
vol -f mem.raw windows.pslist
```
{% endcode %}

{% code title="network IOCs" overflow="wrap" %}
```text
vol -f mem.raw windows.netscan
```
{% endcode %}

{% code title="execution evidence" overflow="wrap" %}
```text
vol -f mem.raw windows.cmdline
```
{% endcode %}

{% code title="artifact extraction" overflow="wrap" %}
```text
vol -f mem.raw windows.dumpfiles --pid 1337
```
{% endcode %}

{% code title="Linux DFIR" overflow="wrap" %}
```text
vol -f mem.raw linux.bash.Bash
```
{% endcode %}

</details>

<details open>

<summary>Network &amp; PCAP Artifacts</summary>

{% code title="see the Wireshark cheat sheet for more" overflow="wrap" %}
```text
tshark -r capture.pcap -q -z conv,tcp
```
{% endcode %}

{% code title="payload recovery" overflow="wrap" %}
```text
tshark -r capture.pcap --export-objects http,out/
```
{% endcode %}

{% code title="large captures" overflow="wrap" %}
```text
zeek -r capture.pcap
```
{% endcode %}

</details>

<details open>

<summary>Windows Artifacts</summary>

{% code title="registry forensics" overflow="wrap" %}
```text
rip.pl -r NTUSER.DAT -f ntuser
```
{% endcode %}

{% code title="execution evidence" overflow="wrap" %}
```text
PECmd.exe -d C:\\Windows\\Prefetch
```
{% endcode %}

{% code title="file-system timeline" overflow="wrap" %}
```text
MFTECmd.exe -f $MFT --csv out
```
{% endcode %}

{% code title="event-log analysis" overflow="wrap" %}
```text
EvtxECmd.exe -d C:\\Windows\\System32\\winevt\\Logs --csv out
```
{% endcode %}

</details>

<details open>

<summary>Timeline &amp; Integrity</summary>

{% code title="full timeline" overflow="wrap" %}
```text
log2timeline.py timeline.plaso image.dd && psort.py -o l2tcsv timeline.plaso
```
{% endcode %}

{% code title="forensic soundness" overflow="wrap" %}
```text
sha256sum evidence.dd
```
{% endcode %}

</details>
