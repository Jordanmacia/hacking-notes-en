---
title: "21 - FTP"
description: "Anonymous access, file transfers, upload permissions and FTP authentication."
icon: folder-open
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
  tags:
    visible: false
---

# 21 - FTP

<p><i class="fa-folder-open" style="color:green;">:folder-open:</i> <strong>21/TCP</strong></p>

<details open>

<summary>Enumeration</summary>

{% code title="Identify FTP and anonymous access" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=21

nmap -sV -p "$PORT" --script ftp-anon,ftp-syst "$TARGET"
```
{% endcode %}

</details>

<details open>

<summary>Browse and download</summary>

{% code title="List files anonymously" overflow="wrap" %}
```bash
curl --user "anonymous:anonymous@" "ftp://$TARGET:$PORT/"
```
{% endcode %}

{% code title="Download a selected file; password is prompted" overflow="wrap" %}
```bash
curl --user analyst "ftp://$TARGET:$PORT/backup.zip" -o backup.zip
```
{% endcode %}

</details>

<details open>

<summary>Uploads and web exposure</summary>

{% code title="Test a discovered writable directory" overflow="wrap" %}
```bash
printf 'ftp-check\n' > ftp-check.txt
curl --user analyst -T ftp-check.txt "ftp://$TARGET:$PORT/uploads/ftp-check.txt"
```
{% endcode %}

Replace `/uploads/` with the discovered path. If HTTP serves it, request the marker there. Code execution additionally needs a supported file handler. Remove the marker afterward.

</details>

<details open>

<summary>TLS and credentials</summary>

{% code title="Inspect explicit FTPS" overflow="wrap" %}
```bash
openssl s_client -starttls ftp -connect "$TARGET:$PORT" -servername ftp.lab.example </dev/null
```
{% endcode %}

{% code title="Test one account against a short password list" overflow="wrap" %}
```bash
hydra -l analyst -P passwords.txt -s "$PORT" -t 2 -f "$TARGET" ftp
```
{% endcode %}

Check the lockout policy before credential-list tests. SFTP belongs to SSH; explicit FTPS uses FTP with TLS.

</details>
