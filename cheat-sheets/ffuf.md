---
title: "ffuf Cheat Sheet: Directory, Parameter and Virtual Host Fuzzing"
description: >-
  ffuf commands for directory and file discovery, hidden parameters, virtual hosts, response filtering, authentication and structured result exports.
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

# ffuf

## ffuf — Cheat Sheet

{% hint style="info" %}
**What is ffuf?**

ffuf sends HTTP requests with wordlist values substituted at named insertion points. Matching and filtering separate interesting responses from redirects, wildcard pages, and other repeated noise.
{% endhint %}

<details open>

<summary>Directory &amp; File Fuzzing</summary>

{% code title="Basic directory fuzzing with SecLists common wordlist" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt
```
{% endcode %}

{% code title="Fuzz with file extensions" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -e .php,.html,.txt,.bak
```
{% endcode %}

{% code title="Recursive directory fuzzing (2 levels deep)" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -recursion -recursion-depth 2
```
{% endcode %}

{% code title="Large directory wordlist from SecLists" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/raft-large-directories.txt
```
{% endcode %}

{% code title="API endpoint discovery" overflow="wrap" %}
```bash
ffuf -u http://target.com/api/FUZZ -w /usr/share/seclists/Discovery/Web-Content/api/objects.txt
```
{% endcode %}

</details>

<details open>

<summary>Parameter Fuzzing</summary>

{% code title="Fuzz GET parameter names" overflow="wrap" %}
```bash
ffuf -u "http://target.com/page?FUZZ=value" -w params.txt
```
{% endcode %}

{% code title="Fuzz parameter value for LFI" overflow="wrap" %}
```bash
ffuf -u "http://target.com/page?id=FUZZ" -w /usr/share/seclists/Fuzzing/LFI/LFI-Jhaddix.txt
```
{% endcode %}

{% code title="Fuzz POST parameter names" overflow="wrap" %}
```bash
ffuf -u http://target.com/page -X POST -d "FUZZ=value" -w params.txt
```
{% endcode %}

{% code title="Fuzz POST parameter value (username enumeration)" overflow="wrap" %}
```bash
ffuf -u http://target.com/page -X POST -d "user=FUZZ" -w usernames.txt
```
{% endcode %}

{% code title="Match response containing &quot;admin&quot; string" overflow="wrap" %}
```bash
ffuf -u "http://target.com/page?id=FUZZ" -w numbers.txt -mr "admin"
```
{% endcode %}

</details>

<details open>

<summary>Virtual Host Discovery</summary>

{% code title="VHost fuzzing via Host header" overflow="wrap" %}
```bash
ffuf -u http://10.10.10.10 -H "Host: FUZZ.target.com" -w subdomains.txt
```
{% endcode %}

{% code title="VHost fuzzing — filter by response size" overflow="wrap" %}
```bash
ffuf -u http://10.10.10.10 -H "Host: FUZZ.target.com" -w subdomains.txt -fs 0,4242
```
{% endcode %}

{% code title="Subdomain fuzzing via URL (requires DNS wildcard handling)" overflow="wrap" %}
```bash
ffuf -u http://FUZZ.target.com -w subdomains.txt
```
{% endcode %}

</details>

<details open>

<summary>Filtering &amp; Matching</summary>

{% code title="-fc: filter by HTTP status code (hide 404s)" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -fc 404
```
{% endcode %}

{% code title="-fs: filter by response size (hide default error size)" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -fs 4242
```
{% endcode %}

{% code title="-fw: filter by word count" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -fw 10
```
{% endcode %}

{% code title="-fl: filter by line count" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -fl 0
```
{% endcode %}

{% code title="-fr: filter by regex match in response" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -fr "Not Found"
```
{% endcode %}

{% code title="-mc: match only specific status codes" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -mc 200,302,403
```
{% endcode %}

</details>

<details open>

<summary>Authentication &amp; Headers</summary>

{% code title="Add authentication cookie" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -H "Cookie: session=abc123"
```
{% endcode %}

{% code title="Add Bearer token" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -H "Authorization: Bearer eyJ..."
```
{% endcode %}

{% code title="Proxy through Burp Suite" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -x http://127.0.0.1:8080
```
{% endcode %}

{% code title="Custom User-Agent" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -H "User-Agent: Mozilla/5.0"
```
{% endcode %}

</details>

<details open>

<summary>Speed &amp; Output</summary>

{% code title="Use 100 concurrent threads (default: 40)" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -t 100
```
{% endcode %}

{% code title="Limit to 100 requests/second" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -rate 100
```
{% endcode %}

{% code title="Save results as JSON" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -o results.json -of json
```
{% endcode %}

{% code title="Colorized verbose output" overflow="wrap" %}
```bash
ffuf -u http://target.com/FUZZ -w wordlist.txt -c -v
```
{% endcode %}

</details>
