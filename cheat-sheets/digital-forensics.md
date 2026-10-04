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

<summary>Evidence Triage</summary>

{% code title="Hash an acquired image" overflow="wrap" %}
```bash
sha256sum disk.raw
```
{% endcode %}

{% code title="Identify a file without trusting its extension" overflow="wrap" %}
```bash
file suspect.bin
```
{% endcode %}

{% code title="Inspect a small byte range" overflow="wrap" %}
```bash
xxd -l 256 suspect.bin
```
{% endcode %}

{% code title="Read file timestamps from the analysis copy" overflow="wrap" %}
```bash
stat suspect.bin
```
{% endcode %}

{% code title="Inspect embedded metadata" overflow="wrap" %}
```bash
exiftool -a -G1 -s document.pdf
```
{% endcode %}

</details>

<details open>

<summary>Disk and Filesystem Inspection</summary>

{% code title="Inspect partition layout" overflow="wrap" %}
```bash
mmls disk.raw
```
{% endcode %}

Replace 2048 with the offset reported by mmls; offsets are sectors, not bytes.

{% code title="Inspect one filesystem at its sector offset" overflow="wrap" %}
```bash
fsstat -o 2048 disk.raw
```
{% endcode %}

{% code title="List filesystem entries recursively" overflow="wrap" %}
```bash
fls -r -p -o 2048 disk.raw
```
{% endcode %}

{% code title="Inspect one metadata entry" overflow="wrap" %}
```bash
istat -o 2048 disk.raw 42
```
{% endcode %}

The metadata address must come from the same filesystem.

{% code title="Extract a known file from the image" overflow="wrap" %}
```bash
icat -o 2048 disk.raw 42 > recovered.bin
```
{% endcode %}

</details>

<details open>

<summary>Timeline and Memory Leads</summary>

{% code title="Create a filesystem bodyfile" overflow="wrap" %}
```bash
fls -r -m / -o 2048 disk.raw > filesystem.body
```
{% endcode %}

{% code title="Convert the bodyfile to a UTC timeline" overflow="wrap" %}
```bash
mactime -b filesystem.body -z UTC -d > timeline.csv
```
{% endcode %}

Volatility 3 requires matching symbols; image support depends on OS/build.

{% code title="Inspect a Windows memory image" overflow="wrap" %}
```bash
python3 vol.py -f memory.raw windows.info
```
{% endcode %}

{% code title="List process records" overflow="wrap" %}
```bash
python3 vol.py -f memory.raw windows.pslist
```
{% endcode %}

{% code title="Inspect network-related memory artifacts" overflow="wrap" %}
```bash
python3 vol.py -f memory.raw windows.netscan
```
{% endcode %}

{% code title="Record artifact provenance" overflow="wrap" %}
```text
Source image hash
Tool and version
Plugin or command
Partition offset or process context
Output hash
Timestamp basis and timezone
Interpretation and uncertainty
```
{% endcode %}

</details>
