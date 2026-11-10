---
title: "Delivery HackTheBox Writeup: Support Tickets and Mattermost Credentials"
description: >-
  Delivery HackTheBox Easy Linux machine writeup covering Virtual Hosting
  Enumeration, Abusing Support Ticket System, Access to MatterMost, Information
  Leakage, with practical enumeration, exploitation,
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
  - delivery
  - virtual-hosting-enumeration
  - abusing-support-ticket-system
  - access-to-mattermost
  - information-leakage
  - database-enumeration-mysql
  - cracking-hashes
  - penetration-testing
  - privilege-escalation
---

# Delivery

{% embed url="https://app.hackthebox.com/machines/Delivery" %}

{% hint style="warning" %}
**Skills:**

* Virtual Hosting Enumeration
* Abusing Support Ticket System
* Access to MatterMost
* Information Leakage
* Database Enumeration - MYSQL
* Cracking Hashes
* Playing with hashcat rules in order to create passwords
* Playing with sucrack to find out a user's password
{% endhint %}

## Reconnaissance

**Workspace Setup:**

Set up the workspace by creating three folders to store important content, exploits, and Nmap reconnaissance results.

<figure><img src="../../../.gitbook/assets/{1C1F20B5-D840-4482-B0D2-8A05EADEA5E0}.png" alt="" width="563"><figcaption></figcaption></figure>

**VPN Connectivity Check**

Check VPN connectivity to ensure stable communication with the target machine.

<figure><img src="../../../.gitbook/assets/image (750).png" alt="" width="563"><figcaption></figcaption></figure>

**Open Port Discovery with Nmap:**

Enumerate open ports and export the results to the "allPorts" file in the Nmap directory:

```bash
nmap -p- --open -sS -n -Pn --min-rate 5000 -vvv 10.10.10.222 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/{91218D2F-9795-451B-A2D3-A7DA3C8D2E7B}.png" alt=""><figcaption></figcaption></figure>

**Open Port Analysis with extractPorts:**

Use the extractPorts function to display open ports in a concise format and copy them to the clipboard (22,80,8085)

<figure><img src="../../../.gitbook/assets/{C0B865A9-8259-4251-8974-92367092021F}.png" alt="" width="563"><figcaption></figcaption></figure>

**Port Version Scan with Nmap:**

Use Nmap to scan service versions and save the output in the "targeted" file:

```bash
nmap -sCV -p22,80,8065 10.10.10.222 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (751).png" alt=""><figcaption></figcaption></figure>

### Port 80:

<figure><img src="../../../.gitbook/assets/{7E0DE2F5-EC9E-4BD4-91C5-B604E84601EC}.png" alt=""><figcaption></figcaption></figure>

**Identification of information with WhatWeb:**

Running WhatWeb reveals a user **jane** with the email address **jane@untitled.tld**.

```bash
whatweb 10.10.10.222
```

<figure><img src="../../../.gitbook/assets/{A379B407-C232-4203-BE82-1B31B7164832}.png" alt=""><figcaption></figcaption></figure>

We also find a domain **delivery.htb** and a subdomain **helpdesk.delivery.htb**.

<figure><img src="../../../.gitbook/assets/image (752).png" alt="" width="563"><figcaption></figcaption></figure>

**Configuration of the /etc/hosts file**

We add the target's IP address to our `/etc/hosts` file to facilitate local DNS resolutions.

<figure><img src="../../../.gitbook/assets/{929EEA18-AAD2-4AF3-A7A0-BDD4BF829C7A}.png" alt="" width="563"><figcaption></figcaption></figure>

## **Support Center - HelpDesk :**

The `helpdesk.delivery.htb` subdomain allows you to create support tickets. We are trying to create an account with the following information:

<figure><img src="../../../.gitbook/assets/{D0BF59CE-783B-4519-9920-BFD438BE8AC4}.png" alt=""><figcaption></figcaption></figure>

**Opening a Ticket**

* `jordan@delivery.com`

<figure><img src="../../../.gitbook/assets/{E9D3738A-F8BD-442F-A91B-AD3077C4FDAA}.png" alt=""><figcaption></figcaption></figure>

A new ticket is opened, and we receive an email containing an identifier:

* **Email** : 7990131@delivery.htb
* **Ticket ID**: 7990131

<figure><img src="../../../.gitbook/assets/{744DC8C7-DE38-4AE0-8091-C986BC92526A}.png" alt=""><figcaption></figcaption></figure>

When checking the ticket, we use our own email address (**jordan@delivery.com**), although we did not create it, as well as the number of the ticket received (**7990131**).

<figure><img src="../../../.gitbook/assets/image (754).png" alt=""><figcaption></figcaption></figure>

This allows us to access the associated mailbox.

<figure><img src="../../../.gitbook/assets/{F765C4C1-6CC7-4158-8A2F-8BFD11836AE4}.png" alt=""><figcaption></figcaption></figure>

### Port 8065 - Mattermost

**Discovery of Mattermost:**

Port **8065** hosts a **Mattermost** CMS.

<figure><img src="../../../.gitbook/assets/{74803BDD-4207-423C-8AC2-DD0756456E5B}.png" alt=""><figcaption></figcaption></figure>

**Attempting to create an account:**

We are trying to create an account, we then use the email address: 7990131@delivery.htb name: jordan1 password Jordan1234#

<figure><img src="../../../.gitbook/assets/{08E0C8B3-F7E1-43BA-B28A-8CAAA206B347}.png" alt=""><figcaption></figcaption></figure>

We receive a verification message containing a **token** to activate the account:

<figure><img src="../../../.gitbook/assets/{F545C6A6-80E3-49A4-BC01-CCDCEEC92F19}.png" alt="" width="563"><figcaption></figcaption></figure>

{% code overflow="wrap" %}
```
http://delivery.htb:8065/do_verify_email?token=hs36amqfpkm3hcguxsmrton83e7a9k7xp595rga6zhwzd35awf1krpftfqink3go&email=7990131%40delivery.htb 
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{0231EB37-8E78-4441-AEC8-73D3796A5582}.png" alt=""><figcaption></figcaption></figure>

After validation, we connect with our credentials and access the Mattermost **management panel**.

<figure><img src="../../../.gitbook/assets/{9A62E0C9-F9A7-4243-AB2C-A76090AC0618}.png" alt=""><figcaption></figcaption></figure>

**Recovery of credentials**

In the **"Switch Channels"** section we find a message containing a username and password:

* **Username**: `maildeliverer`
* **Password**: Youve/\_G0t/\_Mail!

<figure><img src="../../../.gitbook/assets/image (755).png" alt=""><figcaption></figcaption></figure>

We then attempt an SSH connection with these credentials:

```bash
ssh maildeliverer@delivery.htb
```

<figure><img src="../../../.gitbook/assets/{508B9289-B626-4B26-8F8B-41372EE0148E}.png" alt=""><figcaption></figcaption></figure>

### Flag user.txt :)

<figure><img src="../../../.gitbook/assets/{53F43C13-99E5-4DE3-8182-78E8398EAD51}.png" alt="" width="563"><figcaption></figcaption></figure>

## **Privilege Escalation**

We go to the root of the system, in the `/var/www/html/osticket` folder, and we filter by the word **password**:

```bash
grep -ir "password"
```

We don't find anything interesting.

We will now search for information for **Mattermost** by filtering the running processes:

```bash
ps -faux
```

<figure><img src="../../../.gitbook/assets/{5CC7E834-B210-45C9-9EF2-31FCC3A089A5}.png" alt=""><figcaption></figcaption></figure>

We notice that Mattermost is installed in `/opt` and find a **config.json** file.

<figure><img src="../../../.gitbook/assets/image (745).png" alt=""><figcaption></figcaption></figure>

Opening it, we discover credentials for the SQL database:

<figure><img src="../../../.gitbook/assets/image (746).png" alt=""><figcaption></figcaption></figure>

* Username: `mmuser`
* Password: `Crack_The_MM_Admin_PW`

### Connecting to MySQL

We use these credentials to connect to the database:

```bash
mysql -u mmuser -p
```

We list the databases:

```sql
show databases;
use mattermost
```

<figure><img src="../../../.gitbook/assets/image (747).png" alt="" width="563"><figcaption></figcaption></figure>

We list the available tables and describe the structure of the **Users** table:

```sql
show tables;
describe Users;
```

<figure><img src="../../../.gitbook/assets/image (748).png" alt=""><figcaption></figcaption></figure>

Finally, we select the **Username** and **Password** columns:

```sql
select Username, Password from Users;
```

We then find the **hash of root's password:**

`$2a$10$VM6EeymRxJ29r8Wjkr8Dtev0O.1STWb4.4ScG.anuu7v0EFJwgjjO`

<figure><img src="../../../.gitbook/assets/image (749).png" alt=""><figcaption></figcaption></figure>

### 1. Brute Force - Hash

We use **hashid** to identify the hash type:

```bash
hashid hash
```

<figure><img src="../../../.gitbook/assets/{1694F1C2-3C17-42FB-9D7D-9BF0B3B59F4C}.png" alt=""><figcaption></figcaption></figure>

The hash is identified as **bcrypt**.

With **John the Ripper**, we will launch a brute force attack by specifying the **bcrypt** format:

```bash
john --format=bcrypt hash -w /usr/share/wordlists/rockyou.txt
```

However, it doesn't work with **rockyou.txt**, no password found.

<figure><img src="../../../.gitbook/assets/{38E73751-9A32-4FF2-8775-74B6670BA6A1}.png" alt=""><figcaption></figcaption></figure>

Observing the group chat, we notice that they directly say that the password **"PleaseSubscribe!"** is reused. This password does not appear in **rockyou.txt**, but a hacker could use **hashcat** to generate variations.

<figure><img src="../../../.gitbook/assets/{E041B89E-F414-4042-9D2A-D44922A37A3B}.png" alt=""><figcaption></figcaption></figure>

### Password Variants - Hashcat

**Generation of variants with Hashcat**

With **hashcat**, we will create variations of the password:

```bash
hashcat --stdout -r /usr/share/hashcat/rules/best64.rule password
```

<figure><img src="../../../.gitbook/assets/image (741).png" alt=""><figcaption></figcaption></figure>

We will then attempt to crack the hash using **hashcat** and the new dictionary:

```bash
hashcat -m 3200 -a 0 hash passwords
```

The password found is: **PleaseSubscribe!21**

<figure><img src="../../../.gitbook/assets/image (742).png" alt=""><figcaption></figcaption></figure>

### 2. Brute Force on "su" - sucrack

We will launch an attack against **su**:

```bash
sucrack -w 20 -u root passwords
```

<figure><img src="../../../.gitbook/assets/{13E1E46B-97BA-494D-A41B-77447BA3BFCB}.png" alt=""><figcaption></figcaption></figure>

It tells us that the password is correct: **PleaseSubscribe!21**

We successfully log in as **root**.

<figure><img src="../../../.gitbook/assets/image (743).png" alt="" width="563"><figcaption></figcaption></figure>

### Flag root.txt :)

<figure><img src="../../../.gitbook/assets/image (744).png" alt="" width="530"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/{C516A959-09B3-4DAB-B667-FB312770BC66}.png" alt="" width="498"><figcaption></figcaption></figure>
