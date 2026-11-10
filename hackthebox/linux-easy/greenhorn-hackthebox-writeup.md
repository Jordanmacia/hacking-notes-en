---
title: "Greenhorn HackTheBox Writeup: Git Credentials, Pluck CMS and DEPIX"
description: >-
  Greenhorn HackTheBox Easy Linux machine writeup covering Discovering embedded
  passwords in Git repositories, Unhashed SHA-512 passwords, Pluck Exploitation,
  Decrypting pixelated passwords (using DEPIX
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
  - greenhorn
  - unhashed-sha-512-passwords
  - pluck-exploitation
  - decrypting-pixelated-passwords-using-depix
  - penetration-testing
  - privilege-escalation
---

# Greenhorn

{% embed url="https://app.hackthebox.com/machines/GreenHorn" %}

{% hint style="warning" %}
**Skills:**

* Discovering embedded passwords in Git repositories
* Unhashed SHA-512 passwords
* Pluck Exploitation
* Decrypting pixelated passwords (using DEPIX)
{% endhint %}

## Reconnaissance <a href="#reconnaissance" id="reconnaissance"></a>

**Workspace Setup:**

Set up the workspace by creating three folders to store important content, exploits, and Nmap reconnaissance results.

<figure><img src="../../../.gitbook/assets/image (1433).png" alt="" width="563"><figcaption></figcaption></figure>

**VPN Connectivity Check**

Check VPN connectivity to ensure stable communication with the target machine.

<figure><img src="../../../.gitbook/assets/image (1434).png" alt="" width="563"><figcaption></figcaption></figure>

**Open Port Discovery with Nmap:**

Enumerate open ports and export the results to the "allPorts" file in the Nmap directory:

```bash
nmap -p- --open -sS --min-rate 5000 -vvv -n -Pn 10.10.11.25 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/image (1435).png" alt=""><figcaption></figcaption></figure>

**Open Port Analysis with extractPorts:**

Use the extractPorts function to display open ports in a concise format and copy them to the clipboard (22,80,3000)

<figure><img src="../../../.gitbook/assets/image (1436).png" alt="" width="563"><figcaption></figcaption></figure>

**Port Version Scan with Nmap:**

Use Nmap to scan service versions and save the output in the "targeted" file:

```bash
nmap -sCV -p80,22,3000 10.10.11.25 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (1437).png" alt=""><figcaption></figcaption></figure>

To resolve domain names into IP addresses via DNS, insert the domain name associated with its IP address into the `/etc/hosts` file.

<figure><img src="../../../.gitbook/assets/image (1438).png" alt="" width="563"><figcaption></figcaption></figure>

### **Password Discovery:**

On port 3000 we find a Git-like exposed service, similar to GitHub, but intended for internal corporate use

<figure><img src="../../../.gitbook/assets/image (1440).png" alt=""><figcaption></figcaption></figure>

We proceed to create an account

<figure><img src="../../../.gitbook/assets/image (1427).png" alt=""><figcaption></figcaption></figure>

Among the project files we find a file containing a password in "`pass.php`":

<figure><img src="../../../.gitbook/assets/image (1425).png" alt=""><figcaption></figcaption></figure>

```
d5443aef1b64544f3685bf112f6c405218c573c7279a831b1fe9612e3a4d770486743c5580556c0d838b51749de15530f87fb793afdcc689b6b39024d7790163
```

<figure><img src="../../../.gitbook/assets/image (1424).png" alt=""><figcaption></figcaption></figure>

This hash is in SHA512. After decryption, we obtain the password **`iloveyou1`**.

{% embed url="https://10015.io/tools/sha512-encrypt-decrypt" %}

<figure><img src="../../../.gitbook/assets/image (1432).png" alt=""><figcaption></figcaption></figure>

## Pluck CMS Vulnerability

On port 80 we find a Pluck web service.

<figure><img src="../../../.gitbook/assets/image (1439).png" alt=""><figcaption></figcaption></figure>

The `login.php` file requires a password to access the manager interface.

<figure><img src="../../../.gitbook/assets/image (1422).png" alt=""><figcaption></figcaption></figure>

The content manager has a version `4.7.18`, vulnerable to remote code execution (RCE).

<figure><img src="../../../.gitbook/assets/image (1423).png" alt=""><figcaption></figcaption></figure>

{% embed url="https://github.com/Rai2en/CVE-2023-50564_Pluck-v4.7.18_PoC" %}

### Fase d'exploitation:

1. Clone the repository containing the exploit script:

```bash
git clone https://github.com/Rai2en/CVE-2023-50564_Pluck-v4.7.18_PoC.git
cd CVE-2023-50564_Pluck-v4.7.18_PoC
```

2. We modify the `poc.py` script with the server IP address and the password "_iloveyou1_".

<figure><img src="../../../.gitbook/assets/image (2254).png" alt=""><figcaption></figcaption></figure>

2. Next, create a `payload.zip` file containing the malicious payload, with the `<your_ip>` and port fields adjusted to match our listener.

<figure><img src="../../../.gitbook/assets/image (1429).png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (1430).png" alt="" width="512"><figcaption></figcaption></figure>

5. We run the exploitation script:

```bash
python poc.py

/home/jordan/......./payload.zip
```

<figure><img src="../../../.gitbook/assets/image (1420).png" alt=""><figcaption></figcaption></figure>

At the same time, we open a listening session on port `4444` with Netcat and gain access to the server as user `www-data`.

<figure><img src="../../../.gitbook/assets/image (1421).png" alt=""><figcaption></figcaption></figure>

By inspecting the `/etc/passwd` file, we discover the user "junior". We succeed in connecting with the password **iloveyou1**:

<figure><img src="../../../.gitbook/assets/image (1419).png" alt=""><figcaption></figcaption></figure>

### user.txt Flag Obtained:

<figure><img src="../../../.gitbook/assets/image (2255).png" alt="" width="563"><figcaption></figcaption></figure>

## Privilege Escalation

1. We locate the PDF file: `Using OpenVAS.pdf`.
2. Transfer the file using Python 3 by running:

```bash
python3 -m http.server 1234
```

<figure><img src="../../../.gitbook/assets/image (2256).png" alt="" width="563"><figcaption></figcaption></figure>

3. We download the PDF file with the following command:

<pre class="language-bash"><code class="lang-bash"><strong>wget http://10.10.11.25:1234/Using%20OpenVAS.pdf
</strong></code></pre>

<figure><img src="../../../.gitbook/assets/image (2257).png" alt=""><figcaption></figcaption></figure>

When opening this file, we discover the pixelated password for the administrator account

<figure><img src="../../../.gitbook/assets/image (2258).png" alt=""><figcaption></figcaption></figure>

### Password decryption:

To crack the hidden password, we use Depix software:

{% embed url="https://github.com/spipm/Depix" %}

<figure><img src="../../../.gitbook/assets/image (2261).png" alt=""><figcaption></figcaption></figure>

```bash
git clone https://github.com/spipm/Depix
cd Depix
```

Next, we execute the command:

```bash
python3 depix.py /
    -p pixel.png /
    -s images/searchimages/debruinseq_notepad_Windows10_closeAndSpaced.png /
    -o /home/jordan/Desktop/password.png
```

<figure><img src="../../../.gitbook/assets/image (2260).png" alt=""><figcaption></figcaption></figure>

The decrypted password is:

<figure><img src="../../../.gitbook/assets/image (2265).png" alt=""><figcaption></figcaption></figure>

`sidefromsidetheothersidesidefromsidetheotherside`

We log in as root user with this password.

<figure><img src="../../../.gitbook/assets/image (2262).png" alt="" width="554"><figcaption></figcaption></figure>

### Flag root :)

<figure><img src="../../../.gitbook/assets/image (2263).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (1418).png" alt="" width="563"><figcaption></figcaption></figure>
