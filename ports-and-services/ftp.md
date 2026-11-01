---
title: "FTP Cheat Sheet: Anonymous Access, Files and Uploads"
description: "FTP enumeration, anonymous access, file transfers, upload permissions and FTPS checks."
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

<p><i class="fa-folder-open" style="color:green;">:folder-open:</i> <strong>21/TCP</strong></p>

**Port details:** 21/TCP; explicit FTPS on 21, implicit FTPS commonly 990/TCP

## Quick start

{% code title="Identify FTP and check anonymous access" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=21
USER=analyst

nmap -sV -p "$PORT" --script ftp-anon,ftp-syst "$TARGET"
```
{% endcode %}

A successful anonymous login exposes only the permissions assigned to that session.

<details open>

<summary>List and retrieve files</summary>

Inspect readable backups and configuration files; check credential scope before reuse.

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

</details>

<details open>

<summary>Check upload permissions and web exposure</summary>

Replace `/uploads/` with a discovered writable directory. Request the marker over HTTP to confirm path mapping. Execution additionally requires an executable extension and matching handler. Delete the marker afterward.

{% code title="Upload a text marker" overflow="wrap" %}
```bash
printf 'service-check\n' > service-check.txt
curl --user "$USER" --upload-file service-check.txt "ftp://$TARGET:$PORT/uploads/service-check.txt"
```
{% endcode %}

</details>

<details open>

<summary>TLS and credential testing</summary>

For explicit FTPS transfers, add `--ssl-reqd --cacert lab-ca.pem` and use a certificate-matching hostname. SFTP uses SSH. Check the lockout policy and attempt budget before Hydra.

{% code title="Inspect explicit FTPS negotiation" overflow="wrap" %}
```bash
openssl s_client -starttls ftp -connect "$TARGET:$PORT" -servername ftp.lab.example </dev/null
```
{% endcode %}

{% code title="Test one account against a short, approved password list" overflow="wrap" %}
```bash
hydra -l "$USER" -P passwords.txt -s "$PORT" -t 2 -f "$TARGET" ftp
```
{% endcode %}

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
