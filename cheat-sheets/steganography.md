---
title: "Steganography Cheat Sheet: Hidden Files, Images and Audio"
description: >-
  Steganography commands for metadata, image and audio analysis, hidden files, appended archives, polyglots and passphrase recovery.
icon: image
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

<summary>Triage &amp; File Identification</summary>

{% code title="Always the first command on any unknown artifact." overflow="wrap" %}
```bash
file suspicious.jpg
```
{% endcode %}

{% code title="-a shows duplicates, -u shows unknown tags." overflow="wrap" %}
```bash
exiftool -a -u -g1 image.jpg
```
{% endcode %}

{% code title="Pipe to grep -i flag or grep -E &#x27;flag\{|CTF\{&#x27; to filter." overflow="wrap" %}
```bash
strings -n 8 -e l file.bin
```
{% endcode %}

{% code title="Detects polyglots and concatenated archives without extracting yet." overflow="wrap" %}
```bash
binwalk file.png
```
{% endcode %}

{% code title="Use &#x27;binwalk -Me&#x27; for recursive (matryoshka) extraction of nested layers." overflow="wrap" %}
```bash
binwalk -e --dd='.*' file.png
```
{% endcode %}

{% code title="Good fallback carver. scalpel and photorec are alternatives." overflow="wrap" %}
```text
foremost -i file.bin -o out_dir/
```
{% endcode %}

{% code title="Use &#x27;xxd file | tail&#x27; to check for data appended past the file&#x27;s end marker." overflow="wrap" %}
```bash
xxd file.bin | head -n 40
```
{% endcode %}

</details>

<details open>

<summary>Image Stego (LSB &amp; Embedded)</summary>

{% code title="zsteg only handles PNG and BMP, not JPEG. -a = run all checks." overflow="wrap" %}
```bash
zsteg -a image.png
```
{% endcode %}

{% code title="Copy the exact spec string from zsteg -a&#x27;s interesting hits." overflow="wrap" %}
```bash
zsteg -E 'b1,rgb,lsb,xy' image.png > out.bin
```
{% endcode %}

{% code title="steghide is JPEG-capable (unlike zsteg). -p &#x27;&#x27; = empty passphrase." overflow="wrap" %}
```bash
steghide extract -sf image.jpg -p ''
```
{% endcode %}

{% code title="Prompts for a passphrase; confirms steghide is the right tool." overflow="wrap" %}
```bash
steghide info image.jpg
```
{% endcode %}

{% code title="Best for visual LSB and plane-toggling that automated tools miss." overflow="wrap" %}
```bash
java -jar stegsolve.jar
```
{% endcode %}

{% code title="Useful when a flag is visible only in one channel or the alpha layer." overflow="wrap" %}
```text
convert image.png -separate channel_%d.png
```
{% endcode %}

{% code title="Good broad-sweep tool when you don&#x27;t yet know the technique." overflow="wrap" %}
```text
stegoveritas image.png
```
{% endcode %}

</details>

<details open>

<summary>Audio Stego</summary>

{% code title="Classic CTF trick: the flag is &#x27;painted&#x27; in the spectrogram." overflow="wrap" %}
```text
audacity hidden.wav
```
{% endcode %}

{% code title="sox is scriptable; great for batch-checking many audio files." overflow="wrap" %}
```text
sox input.wav -n spectrogram -o spectro.png
```
{% endcode %}

{% code title="Same workflow as image steghide, just a WAV/AU carrier." overflow="wrap" %}
```bash
steghide extract -sf audio.wav -p ''
```
{% endcode %}

{% code title="Reach for this when the spectrogram or audio sounds like beeps/tones." overflow="wrap" %}
```text
multimon-ng -t wav -a MORSE_CW -a DTMF audio.wav
```
{% endcode %}

</details>

<details open>

<summary>Appended Data, Archives &amp; Polyglots</summary>

{% code title="Works because Zip is parsed from the end of the file." overflow="wrap" %}
```bash
unzip image.jpg
```
{% endcode %}

{% code title="Reverse with binwalk/unzip; offset shown by binwalk." overflow="wrap" %}
```bash
cat cover.jpg secret.zip > polyglot.jpg
```
{% endcode %}

{% code title="$OFFSET = decimal offset from &#x27;binwalk file.jpg&#x27;." overflow="wrap" %}
```text
dd if=file.jpg of=hidden.zip bs=1 skip=$OFFSET
```
{% endcode %}

{% code title="7z is more tolerant of odd offsets and container types." overflow="wrap" %}
```text
7z l file.png && 7z x file.png
```
{% endcode %}

{% code title="Data after the IEND chunk is a common hiding spot." overflow="wrap" %}
```text
pngcheck -v image.png
```
{% endcode %}

</details>

<details open>

<summary>Brute Force &amp; Passphrase Recovery</summary>

{% code title="On authorized CTF artifacts only. rockyou.txt is the standard list." overflow="wrap" %}
```text
stegseek image.jpg /usr/share/wordlists/rockyou.txt
```
{% endcode %}

{% code title="Try when a wordlist run fails but you suspect steghide was used." overflow="wrap" %}
```text
stegseek --seed image.jpg
```
{% endcode %}

{% code title="Slower than stegseek but dependency-free." overflow="wrap" %}
```bash
for p in $(cat words.txt); do steghide extract -sf img.jpg -p "$p" -xf out_$p 2>/dev/null && echo "HIT: $p"; done
```
{% endcode %}

{% code title="stegseek is much faster; prefer it when both are available." overflow="wrap" %}
```text
stegcracker image.jpg /path/to/wordlist.txt
```
{% endcode %}

{% code title="Use zip2john + john/hashcat for stronger AES-encrypted Zips." overflow="wrap" %}
```text
fcrackzip -u -D -p rockyou.txt secret.zip
```
{% endcode %}

</details>
