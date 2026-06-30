---
description: >-
  Cap HackTheBox Easy Linux machine writeup covering Insecure Directory Object Reference (IDOR), information leakage, and abusing Capabilities (Python3.8) [privilege escalation], with practical commands, foothold analysis, and privilege escalation notes.
icon: linux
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
    visible: true
  actions:
    visible: true
---
# Cap HackTheBox Writeup
{% embed url="https://app.hackthebox.com/machines/Cap" %}

{% hint style="warning" %}
Skills:

* Insecure Directory Object Reference (IDOR)
* Information Leakage
* Abusing Capabilities (Python3.8) \[Privilege Escalation]
{% endhint %}

## Reconnaissance

**Creation of the workspace:**

We will establish our workspace by creating three folders to store important content, exploits and reconnaissance results using Nmap.

<figure><img src="../../../.gitbook/assets/image (2635).png" alt="" width="563"><figcaption></figcaption></figure>

**VPN Connectivity Check**

Checking the VPN connection to ensure stable communication with the target machine.

<figure><img src="../../../.gitbook/assets/image (2636).png" alt="" width="563"><figcaption></figcaption></figure>

**Searching for open ports with Nmap:**

Exploring open ports and exporting to the "allPorts" file in the Nmap directory:

```bash
nmap -p- --open -sS -n -Pn -vvv --min-rate 5000 10.10.10.245 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/image (2638).png" alt=""><figcaption></figcaption></figure>

**Scanning open ports with extractPorts:**

Using the extractPorts function to synthetically display open ports and copy them to the clipboard (21,22,80)

<figure><img src="../../../.gitbook/assets/image (2639).png" alt=""><figcaption></figcaption></figure>

#### Port version scan with Nmap:

Using Nmap to scan the port version and extract the information into the "targeted" file:

```bash
nmap -sCV -p21,22,80 10.10.10.245 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (2640).png" alt=""><figcaption></figcaption></figure>

### Port 80 - HTTP

<figure><img src="../../../.gitbook/assets/image (2641).png" alt=""><figcaption></figcaption></figure>

We access the HTTP service and discover a section called **Security Snapshot**. This section allows you to create and download **pcap** files containing system logs.

<figure><img src="../../../.gitbook/assets/image (2642).png" alt=""><figcaption></figcaption></figure>

## Vulnerability IDOR

**Observation initiale**

After analyzing the **pcap** files with Wireshark, no directly usable content was found.

<figure><img src="../../../.gitbook/assets/image (2643).png" alt=""><figcaption></figcaption></figure>

However, we notice that each time a file is downloaded, a **snapshot** is created. The corresponding URL contains a parameter indicating the snapshot identifier, for example: `snapshot_data=2`.

<figure><img src="../../../.gitbook/assets/image (2644).png" alt=""><figcaption></figcaption></figure>

By manually changing the URL parameter to access snapshot 0, we obtain a file containing sensitive information.

### **Analysis with Wireshark**

By examining the frames in the **pcap** file, we identify a user's credentials:

* username: `nathan`
* password: `Buck3tH4TF0RM3!`

<figure><img src="../../../.gitbook/assets/image (2645).png" alt=""><figcaption></figcaption></figure>

#### Use of credentials

**FTP access**

We use credentials to connect to the FTP service:

Connection successful. We retrieve the **user.txt** file containing the first flag.

<figure><img src="../../../.gitbook/assets/image (2646).png" alt=""><figcaption></figcaption></figure>

**SSH access**

By testing the same credentials for an SSH connection, we obtain full access:

```bash
ssh nathan@10.10.10.245
Buck3tH4TF0RM3!
```

<figure><img src="../../../.gitbook/assets/image (2647).png" alt=""><figcaption></figcaption></figure>

## Privilege Escalation

### Vulnerability Capabilites Python3.8

#### Filtrage des **Capabilities**:

If we filter by capabilities, Python 3.8 appears:

```bash
getcap -r / 2>/dev/null
```

<figure><img src="../../../.gitbook/assets/image (890).png" alt="" width="554"><figcaption></figcaption></figure>

We use the [gtfobins](__KEEP_0__) website for help.

```bash
python3.8 -c 'import os; os.setuid(0); os.system("/bin/sh")'
```

<figure><img src="../../../.gitbook/assets/image (891).png" alt=""><figcaption></figcaption></figure>

### Flag root.txt :)

<figure><img src="../../../.gitbook/assets/image (892).png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (893).png" alt="" width="482"><figcaption></figcaption></figure>
