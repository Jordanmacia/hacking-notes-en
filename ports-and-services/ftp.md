---
title: "FTP Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Identify FTP access, inspect exposed files, and distinguish writable storage from a web-executable directory."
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
# FTP

**Default ports:** 21/TCP; explicit FTPS on 21, implicit FTPS commonly 990/TCP

Identify FTP access, inspect exposed files, and distinguish writable storage from a web-executable directory.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=21
USER=analyst
```
{% endcode %}


{% code title="Identify FTP and check anonymous access" overflow="wrap" %}
```bash
nmap -sV -p "$PORT" --script ftp-anon,ftp-syst "$TARGET"
```
{% endcode %}

A successful anonymous login exposes only the permissions assigned to that session.

<details open>

<summary>List and retrieve files</summary>

{% code title="List anonymous files" overflow="wrap" %}
```bash
curl --user "anonymous:anonymous@" "ftp://$TARGET:$PORT/"
```
{% endcode %}


{% code title="Retrieve one file with a known account; curl prompts for its password" overflow="wrap" %}
```bash
curl --user "$USER" "ftp://$TARGET:$PORT/backup.zip" --output backup.zip
```
{% endcode %}


Inspect backups and configuration files locally. FTP credentials may also be useful on another service, but verify the account scope.

</details>

<details open>

<summary>Check upload permissions and web exposure</summary>

Use a uniquely named marker in an approved writable directory. Replace `/uploads/` with the directory actually discovered.

{% code title="Upload a text marker" overflow="wrap" %}
```bash
printf 'service-check\n' > service-check.txt
curl --user "$USER" --upload-file service-check.txt "ftp://$TARGET:$PORT/uploads/service-check.txt"
```
{% endcode %}


If the same directory is served over HTTP, request the marker there. A visible text file confirms path mapping; server-side code execution additionally requires a supported executable extension and handler. Remove the marker with the FTP client after the check.

</details>

<details open>

<summary>TLS and credential testing</summary>

{% code title="Inspect explicit FTPS negotiation" overflow="wrap" %}
```bash
openssl s_client -starttls ftp -connect "$TARGET:$PORT" -servername ftp.lab.example </dev/null
```
{% endcode %}


Use `curl --ssl-reqd --cacert lab-ca.pem` for explicit FTPS transfers. SFTP is an SSH subsystem and belongs to the SSH workflow.

{% code title="Test one account against a short, approved password list" overflow="wrap" %}
```bash
hydra -l "$USER" -P passwords.txt -s "$PORT" -t 2 -f "$TARGET" ftp
```
{% endcode %}


Run credential-list tests only with a known attempt budget and stop at the first valid credential. Confirm the lockout policy beforehand.

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| Login works, listing hangs | Check passive data connections and firewall rules; FTP control and data use different connections. |
| Upload succeeds, HTTP returns 404 | FTP storage may not map to the web root. |
| TLS negotiation fails | Distinguish explicit FTPS, implicit FTPS, and SFTP. |

## References and next steps

- [Nmap ftp-anon](https://nmap.org/nsedoc/scripts/ftp-anon.html)
- [curl protocol and upload options](https://curl.se/docs/manpage.html)
- [Hydra upstream usage](https://github.com/vanhauser-thc/thc-hydra)
- [FTP-to-web example: Devel](../hackthebox/windows-easy/devel-hackthebox-writeup.md)
