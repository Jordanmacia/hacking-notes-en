---
title: Steganography
description: >-
  Hidden-data triage for image metadata, appended files, PNG bit planes, and password-protected steganographic containers.
icon: command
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

# Steganography

## Steganography — Cheat Sheet

{% hint style="info" %}
**What is Steganography?**

Steganography conceals a message inside another carrier, such as an image or audio file. Hidden data can live in metadata, unused structure, appended bytes, or signal changes; choose tools that support the carrier format.
{% endhint %}

<details open>

<summary>Carrier Triage</summary>

{% code title="Identify the actual carrier format" overflow="wrap" %}
```bash
file carrier.bin
```
{% endcode %}

{% code title="Inspect the header bytes" overflow="wrap" %}
```bash
xxd -l 64 carrier.bin
```
{% endcode %}

{% code title="Inspect metadata and duplicate tags" overflow="wrap" %}
```bash
exiftool -a -G1 -s carrier.jpg
```
{% endcode %}

{% code title="Search printable embedded text" overflow="wrap" %}
```bash
strings -a -n 8 carrier.bin
```
{% endcode %}

Signature matches are candidates, not proof of a valid embedded object.

{% code title="Inspect archive-shaped appended content" overflow="wrap" %}
```bash
binwalk carrier.bin
```
{% endcode %}

</details>

<details open>

<summary>Image and Container Inspection</summary>

{% code title="Inspect PNG chunk structure" overflow="wrap" %}
```bash
pngcheck -v carrier.png
```
{% endcode %}

zsteg targets PNG/BMP data patterns; it is not a general JPEG extractor.

{% code title="Run format-supported bit-plane checks" overflow="wrap" %}
```bash
zsteg -a carrier.png
```
{% endcode %}

{% code title="Inspect steghide carrier information" overflow="wrap" %}
```bash
steghide info carrier.jpg
```
{% endcode %}

The tool prompts for the passphrase; successful extraction writes the selected output file.

{% code title="Extract a steghide message interactively" overflow="wrap" %}
```bash
steghide extract -sf carrier.jpg -xf extracted.bin
```
{% endcode %}

{% code title="Inspect an extracted object" overflow="wrap" %}
```bash
file extracted.bin
sha256sum extracted.bin
```
{% endcode %}

</details>

<details open>

<summary>Known Offsets and Validation</summary>

Replace offset and length with verified values from structure analysis.

{% code title="Extract an identified byte range" overflow="wrap" %}
```bash
dd if=carrier.bin of=embedded.bin bs=1 skip=4096 count=1024 status=none
```
{% endcode %}

Bytes after an image terminator can indicate appended content, but parsers may tolerate benign extras.

{% code title="Compare the end of a carrier with its expected terminator" overflow="wrap" %}
```bash
tail -c 128 carrier.jpg | xxd
```
{% endcode %}

{% code title="Validate a suspected archive without extraction" overflow="wrap" %}
```bash
unzip -l embedded.zip
```
{% endcode %}

{% code title="Record a supported extraction path" overflow="wrap" %}
```text
Carrier format and hash
Tool and version
Detection offset or bit-plane settings
Passphrase provenance if applicable
Extracted file hash and type
Evidence that output is meaningful data
```
{% endcode %}

</details>
