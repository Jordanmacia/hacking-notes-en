---
title: "Digital Forensics Cheat Sheet: Disk, Memory and Windows Artifacts"
description: >-
  Digital forensics commands for disk and memory triage, Windows artifacts, ADS, browser profiles, process dumps, timelines and file integrity.
icon: fingerprint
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
```bash
file suspicious.bin
```
{% endcode %}

{% code title="embedded data" overflow="wrap" %}
```bash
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
```bash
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
```bash
tshark -r capture.pcap -q -z conv,tcp
```
{% endcode %}

{% code title="payload recovery" overflow="wrap" %}
```bash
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

<details open>

<summary>PowerShell Saved History</summary>

With PSReadLine loaded, resolve the configured history file for the current user and host. Persisted history differs from the current-session output of `Get-History`.

{% code title="Read the configured PSReadLine history file" overflow="wrap" %}
```powershell
Get-Content -LiteralPath (Get-PSReadLineOption).HistorySavePath
```
{% endcode %}

Source: [PSReadLine history configuration](https://learn.microsoft.com/en-us/powershell/module/psreadline/set-psreadlineoption).

</details>

<details open>

<summary>NTFS Alternate Data Streams</summary>

Use a working copy on NTFS. The `note` stream is separate from the default content of `sample.txt`. These examples handle text; a stream is not automatically executable.

{% code title="List, read, and write a named stream in CMD" overflow="wrap" %}
```batch
dir /r sample.txt
echo evidence> sample.txt:note
more < sample.txt:note
```
{% endcode %}

{% code title="List, read, and write a named stream in PowerShell" overflow="wrap" %}
```powershell
Get-Item -LiteralPath .\sample.txt -Stream *
Set-Content -LiteralPath .\sample.txt -Stream note -Value 'evidence'
Get-Content -LiteralPath .\sample.txt -Stream note
```
{% endcode %}

{% code title="Store and recover binary ADS content in PowerShell 7" overflow="wrap" %}
```powershell
Set-Content -LiteralPath .\sample.txt -Stream payload -AsByteStream -Value ([IO.File]::ReadAllBytes((Resolve-Path .\file.bin)))
$bytes = Get-Content -LiteralPath .\sample.txt -Stream payload -AsByteStream -Raw
[IO.File]::WriteAllBytes('C:\Temp\recovered.bin', $bytes)
```
{% endcode %}

Sources: [Windows file streams](https://learn.microsoft.com/en-us/windows/win32/fileio/file-streams), [PowerShell stream parameters](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-content).

</details>

<details open>

<summary>Firefox Profile Credentials</summary>

Analyze a local copy of the profile directory with `firefox_decrypt.py` and Mozilla NSS libraries installed. Preserve `logins.json` and its matching `key4.db` together; older profiles may use `signons.sqlite` and `key3.db`. Supply the Primary Password when one was configured.

{% code title="Decrypt saved logins from a copied Firefox profile" overflow="wrap" %}
```bash
python3 firefox_decrypt.py PROFILE_DIRECTORY
```
{% endcode %}

Source: [Firefox Decrypt](https://github.com/unode/firefox_decrypt). File transport is covered in [Post Exploitation](post-exploitation.md).

</details>

<details open>

<summary>Process Memory Dumps</summary>

On Windows, identify the relevant Firefox or KeePass process and replace `PROCESS_ID` with its numeric PID. ProcDump needs permission to inspect that process. Transfer the dump using the existing file-transfer workflow before analyzing it on Linux.

{% code title="Identify a process and capture its full memory" overflow="wrap" %}
```powershell
Get-Process firefox,KeePass -ErrorAction SilentlyContinue | Select-Object Id,ProcessName
.\procdump64.exe -accepteula -ma PROCESS_ID process.dmp
```
{% endcode %}

{% code title="Review ASCII strings in the copied dump" overflow="wrap" %}
```bash
strings -a -n 8 process.dmp | grep -iE 'password|login|username'
```
{% endcode %}

For UTF-16LE text, reuse `strings -e l -n 8` from File & Disk Triage on the same dump. Hits are leads that require context, not proof that every credential is recoverable. Source: [Microsoft ProcDump](https://learn.microsoft.com/en-us/sysinternals/downloads/procdump).

</details>

<details open>

<summary>KeePass 2.x Memory Password Candidates</summary>

CVE-2023-32784 affects KeePass 2.x through 2.53.1; 2.54 fixes this issue. Analyze a copied dump containing password-entry remnants with the referenced proof of concept. The first character is not recovered and later characters can be ambiguous; a match is not guaranteed. This differs from cracking the KDBX file.

{% code title="Analyze a KeePass process dump with the referenced PoC" overflow="wrap" %}
```bash
python3 poc.py KEEPASS_DUMP.dmp
```
{% endcode %}

Sources: [KeePass dump analysis script](https://github.com/matro7sh/keepass-dump-masterkey), [original research and limitations](https://github.com/vdohney/keepass-password-dumper). See [Password Recovery](password-recovery.md) for KDBX conversion.

</details>
