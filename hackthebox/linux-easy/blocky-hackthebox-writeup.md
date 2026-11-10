---
title: "Blocky HackTheBox Writeup: JAR Analysis and Sudo Abuse"
description: >-
  Blocky HackTheBox Easy Linux machine writeup covering WordPress Enumeration,
  Information Leakage, Analyzing a jar file - JD-Gui + SSH Access, Abusing
  Sudoers Privilege (Privilege Escalation), with pra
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
    visible: false
  actions:
    visible: true
tags:
  - ctf-writeup
  - hackthebox
  - hackthebox-machine
  - linux
  - easy
  - blocky
  - wordpress-enumeration
  - information-leakage
  - analyzing-a-jar-file-jd-gui-ssh-access
  - abusing-sudoers-privilege-privilege-escalation
  - penetration-testing
  - privilege-escalation
---

# Blocky

{% embed url="https://app.hackthebox.com/machines/48" %}

{% hint style="warning" %}
**Skills:**

* WordPress Enumeration
* Information Leakage
* Analyzing a jar file - JD-Gui + SSH Access
* Abusing Sudoers Privilege (Privilege Escalation)
{% endhint %}

## Reconnaissance

**Workspace Setup:**

Set up the workspace by creating three folders to store important content, exploits, and Nmap reconnaissance results.

<figure><img src="../../../.gitbook/assets/image (952).png" alt=""><figcaption></figcaption></figure>

**VPN Connectivity Check**

Check VPN connectivity to ensure stable communication with the target machine.

<figure><img src="../../../.gitbook/assets/image (953).png" alt=""><figcaption></figcaption></figure>

**Open Port Discovery with Nmap:** Enumerate open ports and export the results to the "allPorts" file in the Nmap directory:

```bash
nmap -p- --open -sS -n -Pn --min-rate 5000 10.10.10.37 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/{D8CC492B-5DFE-40C4-9CB5-074FECAB3AF3}.png" alt=""><figcaption></figcaption></figure>

**Analysis of open ports with extractport:** Using the extractport function to synthetically display open ports and copy them to the clipboard. (21.22.80,25565)

<figure><img src="../../../.gitbook/assets/image (954).png" alt=""><figcaption></figcaption></figure>

**Scanning the port version with Nmap:** Using Nmap to scan the port version and extracting the information into the "targeted" file:

```bash
nmap -sCV -p21,22,80,25565 10.10.10.37 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (955).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (956).png" alt=""><figcaption></figcaption></figure>

### Port 80

<figure><img src="../../../.gitbook/assets/{FFA085C0-2D66-45F3-9B65-AEC3E396A7E2}.png" alt=""><figcaption></figcaption></figure>

**Enumeration of directories with Gobuster:**

We use **Gobuster** to enumerate directories on the target machine's web server.

```bash
gobuster dir -u http://blocky.htb/ -w /usr/share/SecLists/Discovery/Web-Content/directory-list-2.3-medium.txt -t 100
```

<figure><img src="../../../.gitbook/assets/image (957).png" alt=""><figcaption></figcaption></figure>

We discover a directory named **plugins**.

<figure><img src="../../../.gitbook/assets/image (958).png" alt=""><figcaption></figcaption></figure>

**Downloading and extracting the BlockyCore.jar file:**

We download the **BlockyCore.jar** file, which appears to be a custom plugin. Then we extract its contents.

```java
jar xf BlockyCore.jar
```

#### Decompiling the BlockyCore.class file

In the extracted file we find a **BlockyCore.class** file. We decompile it using **javap** to examine its contents

```bash
javap -c BlockyCore.class
```

We find a set of credentials for the database:

* **localhost**
* **root**
* **8YsqfCTnvxAUeduzjNSXe22**

<figure><img src="../../../.gitbook/assets/image (959).png" alt=""><figcaption></figcaption></figure>

#### Database access via PhpMyAdmin

Using the extracted credentials, we log in to **PhpMyAdmin** and discover a table in the database containing a user named **notch**.

<figure><img src="../../../.gitbook/assets/image (960).png" alt=""><figcaption></figcaption></figure>

**Connection by SSH:**

We use the password **`8YsqfCTnvxAUeduzjNSXe22`** for user **notch** and successfully log in.

<figure><img src="../../../.gitbook/assets/image (961).png" alt=""><figcaption></figcaption></figure>

### Flag User.txt

<figure><img src="../../../.gitbook/assets/image (962).png" alt=""><figcaption></figcaption></figure>

## Privilege Escalation

We notice that the user belongs to the **sudo** group, which allows us to use **sudo** to elevate our privileges

<figure><img src="../../../.gitbook/assets/image (963).png" alt=""><figcaption></figcaption></figure>

**Running the sudo su command:**/ We run the following command to get a root shell:

```bash
sudo su
8YsqfCTnvxAUeduzjNSXe22
```

### Flag root.txt : )

<figure><img src="../../../.gitbook/assets/image (964).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/{395319FC-ACD2-4902-B2FA-A831B9E272FE}.png" alt="" width="516"><figcaption></figcaption></figure>
