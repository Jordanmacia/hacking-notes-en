---
description: >-
  Windows local enumeration commands for users, privileges, groups, services, processes, network state, and system context.
icon: windows
tags:
  - windows-enumeration
  - whoami
  - privilege-checks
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

# Windows Enumeration

### Metasploit Windows Enumeration

To find privilege escalation exploits based on kernel vulnerabilities, we can use **multi/recon/local/_exploit/_suggester** in Metasploit, a module that analyzes kernel version to identify potential exploits.

```bash
use multi/recon/local_exploit_suggester 
```

<figure><img src="../../.gitbook/assets/image (605).png" alt=""><figcaption></figcaption></figure>

### Manual Windows Enumeration

{% embed url="https://github.com/gr33nm0nk2802/Windows-Exploit-Suggester" %}

Start by listing the system information with the `systeminfo` command:

```bash
systeminfo
```

* Copy all the results to a file called **win.txt**.

<figure><img src="../../.gitbook/assets/image (606).png" alt=""><figcaption></figcaption></figure>

Use the **windows-exploit-suggester** script to find exploits matching the system version:

```bash
./windows-exploit-suggester.py --update 
```

```bash
./windows-exploit-suggester.py --database 2025-03-29-mssb.xls  --systeminfo win.txt 
```

<figure><img src="../../.gitbook/assets/image (607).png" alt=""><figcaption></figcaption></figure>

* This will generate a list of potential exploits for the target machine.

### PowerShell Script Enumeration

> JAWS is a PowerShell script designed to help penetration testers (and CTF participants) quickly identify potential privilege escalation vectors on Windows systems. It is written in PowerShell 2.0 and should therefore work on all versions of Windows since Windows 7.

{% embed url="https://github.com/411Hall/JAWS" %}

Order:

{% code overflow="wrap" %}
```
CMD C:/temp> powershell.exe -ExecutionPolicy Bypass -File ./jaws-enum.ps1 -OutputFilename JAWS-Enum.txt
```
{% endcode %}
