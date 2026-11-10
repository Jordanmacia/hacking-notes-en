---
title: "Gobuster Cheat Sheet: Directory, DNS and Vhost Enumeration"
description: >-
  Gobuster commands for directory, DNS, virtual-host and fuzz discovery, with wordlists, authentication options and wildcard response handling.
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
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Gobuster

## Gobuster — Cheat Sheet

{% hint style="info" %}
**What is Gobuster?**

Gobuster checks candidate resource names against HTTP or DNS responses. Choose its mode for the object being discovered and establish how the target handles nonexistent names before interpreting hits.
{% endhint %}

<details open>

<summary>Directory Mode (dir)</summary>

{% code title="Basic directory scan" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w /usr/share/seclists/Discovery/Web-Content/common.txt
```
{% endcode %}

{% code title="Scan with file extensions" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -x php,html,txt,bak,zip
```
{% endcode %}

{% code title="Show specific status codes only" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -s 200,204,301,302,307,403
```
{% endcode %}

{% code title="Blacklist (hide) specific status codes" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -b 404,500
```
{% endcode %}

{% code title="Use 50 threads" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -t 50
```
{% endcode %}

{% code title="Save output to file" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -o results.txt
```
{% endcode %}

</details>

<details open>

<summary>DNS Subdomain Mode (dns)</summary>

{% code title="Subdomain enumeration" overflow="wrap" %}
```bash
gobuster dns -d target.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt
```
{% endcode %}

{% code title="Show CNAME records (useful for subdomain takeover)" overflow="wrap" %}
```bash
gobuster dns -d target.com -w subdomains.txt --show-cname
```
{% endcode %}

{% code title="Use specific DNS resolver (Google DNS)" overflow="wrap" %}
```bash
gobuster dns -d target.com -w subdomains.txt -r 8.8.8.8
```
{% endcode %}

{% code title="Use 100 threads for faster enumeration" overflow="wrap" %}
```bash
gobuster dns -d target.com -w subdomains.txt -t 100
```
{% endcode %}

</details>

<details open>

<summary>VHost Mode (vhost)</summary>

{% code title="Virtual host discovery via Host header" overflow="wrap" %}
```bash
gobuster vhost -u http://target.com -w subdomains.txt
```
{% endcode %}

{% code title="Append base domain to each word (word.target.com)" overflow="wrap" %}
```bash
gobuster vhost -u http://target.com -w subdomains.txt --append-domain
```
{% endcode %}

{% code title="VHost fuzzing against IP address" overflow="wrap" %}
```bash
gobuster vhost -u http://10.10.10.10 -w subdomains.txt -H "Host: FUZZ.target.com"
```
{% endcode %}

</details>

<details open>

<summary>Fuzz Mode (fuzz)</summary>

{% code title="Fuzz URL parameter value" overflow="wrap" %}
```bash
gobuster fuzz -u "http://target.com/page?id=FUZZ" -w ids.txt
```
{% endcode %}

{% code title="Fuzz path segment" overflow="wrap" %}
```bash
gobuster fuzz -u "http://target.com/FUZZ/page" -w wordlist.txt
```
{% endcode %}

{% code title="Fuzz custom header value" overflow="wrap" %}
```bash
gobuster fuzz -u http://target.com -H "X-FUZZ: test" -w headers.txt
```
{% endcode %}

</details>

<details open>

<summary>Authentication &amp; Options</summary>

{% code title="Add cookie for authentication" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -c "session=abc123"
```
{% endcode %}

{% code title="Add Authorization header" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -H "Authorization: Bearer eyJ..."
```
{% endcode %}

{% code title="HTTP Basic authentication" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -U admin -P password
```
{% endcode %}

{% code title="Skip TLS certificate verification" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -k
```
{% endcode %}

{% code title="Use proxy (Burp Suite)" overflow="wrap" %}
```bash
gobuster dir -u http://target.com -w wordlist.txt -p http://127.0.0.1:8080
```
{% endcode %}

</details>

<details open>

<summary>Common Wordlists</summary>

{% code title="Common files and directories (~4k entries)" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/common.txt
```
{% endcode %}

{% code title="Large directory list (~62k entries)" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/raft-large-directories.txt
```
{% endcode %}

{% code title="Top 5000 subdomains" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt
```
{% endcode %}

{% code title="DirBuster medium list (~220k entries)" overflow="wrap" %}
```text
/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
```
{% endcode %}

{% code title="API endpoint wordlist" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/api/objects.txt
```
{% endcode %}

</details>
