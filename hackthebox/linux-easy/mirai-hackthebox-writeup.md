---
title: "Mirai HackTheBox Writeup: IoT Enumeration and Forensic File Recovery"
description: >-
  Mirai HackTheBox Easy Linux machine writeup covering Identifying an IoT device, Forensic
  file recovery, with practical enumeration, exploitation, foothold, and privilege escalation
  notes.
icon: linux
tags:
  - ctf-writeup
  - hackthebox
  - hackthebox-machine
  - linux
  - easy
  - mirai
  - identifying-an-iot-device
  - forensic-file-recovery
  - penetration-testing
  - privilege-escalation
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

# Mirai
{% embed url="https://app.hackthebox.com/machines/64" %}

{% hint style="warning" %}
**Skills:**

* Identifying an IoT device
* Forensic file recovery
{% endhint %}

## Reconnaissance

**Workspace Setup:**

Set up the workspace by creating three folders to store important content, exploits, and Nmap reconnaissance results.

<figure><img src="../../../.gitbook/assets/image (982).png" alt=""><figcaption></figcaption></figure>

**VPN Connectivity Check**

Check VPN connectivity to ensure stable communication with the target machine.

<figure><img src="../../../.gitbook/assets/image (983).png" alt=""><figcaption></figcaption></figure>

**Open Port Discovery with Nmap:**

Enumerate open ports and export the results to the "allPorts" file in the Nmap directory:

```bash
nmap -p- --open -sS -n -Pn --min-rate 5000 10.10.10.48 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/image (984).png" alt=""><figcaption></figcaption></figure>

**Open Port Analysis with extractPorts:**

Use the extractPorts function to display open ports in a concise format and copy them to the clipboard (22,53,80,1178,32400,32469)

<figure><img src="../../../.gitbook/assets/image (985).png" alt="" width="563"><figcaption></figcaption></figure>

Port version scan with Nmap:

Use Nmap to scan service versions and save the output in the "targeted" file:

```bash
nmap -sCV -p22,53,80,1178,32400,32469 10.10.10.48 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (986).png" alt=""><figcaption></figcaption></figure>

## Port 80 - Pi-hole

When scanning port 80, the Wappalyzer tool does not reveal any significant information.

<figure><img src="../../../.gitbook/assets/image (987).png" alt=""><figcaption></figcaption></figure>

However, after doing a bit of fuzzing, we discover a directory "`admin`" associated with Pi-hole, containing a login panel.

<figure><img src="../../../.gitbook/assets/image (988).png" alt=""><figcaption></figcaption></figure>

We then search the Internet for default credentials and find the following information:

* **User:** pi
* **Password:** raspberry

<figure><img src="../../../.gitbook/assets/image (989).png" alt=""><figcaption></figcaption></figure>

We are trying to connect via SSH because port 22 is open:

```bash
ssh pi@10.10.10.48
```

The connection is successful.

<figure><img src="../../../.gitbook/assets/image (990).png" alt=""><figcaption></figcaption></figure>

### Flag user.txt

<figure><img src="../../../.gitbook/assets/image (992).png" alt="" width="563"><figcaption></figcaption></figure>

## **Privilege Escalation :**

**Sudo Group:** Checking the user groups, we see that the user "pi" belongs to the sudo group. Since we already know its password, we can gain root privileges.

```bash
id
```

<figure><img src="../../../.gitbook/assets/image (991).png" alt=""><figcaption></figcaption></figure>

Next, we run `sudo su` and enter the password for user "pi":

```bash
sudo su
```

### Flag root.txt

**Recovery of the root.txt file:** The attacker informs us that he has lost the `root.txt` file and that we must look for it in a backup on a USB key.

<figure><img src="../../../.gitbook/assets/image (993).png" alt=""><figcaption></figcaption></figure>

We search for connected USB devices and find a `/dev/sdb` disk

```bash
df -h 
```

<figure><img src="../../../.gitbook/assets/image (994).png" alt="" width="563"><figcaption></figcaption></figure>

When attempting to read this disc directly, the data is unreadable. However, after using the `strings` command, we are able to recover readable information from the device:

<figure><img src="../../../.gitbook/assets/image (995).png" alt=""><figcaption></figcaption></figure>

```bash
strings /dev/sdb
```

<figure><img src="../../../.gitbook/assets/image (996).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (997).png" alt="" width="530"><figcaption></figcaption></figure>
