---
description: >-
  WMAP notes for running web vulnerability scans through Metasploit and reviewing discovered application issues.
icon: globe
tags:
  - wmap
  - metasploit
  - web-vulnerability-scanning
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: false
  actions:
    visible: true
---

# WMAP Web Vulnerability Scanning

{% hint style="info" %}
WMAP is a Metasploit plugin designed to perform penetration testing on web applications, particularly to uncover website-specific vulnerabilities. It allows you to perform automated security scans on web targets.
{% endhint %}

**Connection to Metasploit:** Unlike other tools, WMAP does not require a specific connection to Metasploit, it integrates directly into the Metasploit framework to work.

#### Lancer un scan WMAP

1. **Load the WMAP module:** To begin, it is necessary to load the WMAP module in Metasploit with the following command:

```
load wmap
```

2. **Create a target site:** You must specify the IP address or domain of the site to test using the following command:

```
wmap_sites -a 10.10.10.10 
```

3. **Point to target:** To set the target site URL, use the following command, which configures the URL for scanning:

```bash
wmap_target -t http://10.10.10.10/
```

4. **Start scanning all modules:** To run a full scan with all WMAP modules enabled, use the command:

```bash
wmap_run -t
```

* This command starts the scan using all available modules to scan the target web application for vulnerabilities.

```bash
wmap_run -e
```

<figure><img src="../.gitbook/assets/image (621).png" alt=""><figcaption></figcaption></figure>
