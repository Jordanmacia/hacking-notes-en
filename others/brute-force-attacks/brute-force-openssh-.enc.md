---
description: >-
  Offensive security notes for Brute Force - OpenSSH ENC Key, with practical
  commands, exploitation workflow, validation steps, and pentesting context.
icon: terminal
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

# Brute Force - OpenSSH ENC Key

> The **.enc** extension generally indicates a **cipher** (encrypted) file. It is used to mean that the content of the file is protected by a data protection algorithm, allowing the data to be illegible without the code or the appropriate pass code. These files may contain the amount of the type of data (text, images, videos, etc.) and are used to secure sensitive information.

The `.enc` file is encrypted with an **AES-256-CBC** algorithm and encoded in **Base64**.

<figure><img src="../../.gitbook/assets/image (2673).png" alt=""><figcaption></figcaption></figure>

**Step 1: Base64 Decoding**

```bash
cat .drupal.txt.enc | base64 -d > file_decoded.enc
```

<figure><img src="../../.gitbook/assets/image (2674).png" alt=""><figcaption></figcaption></figure>

**Step 2: Decryption with OpenSSL**

To decrypt the file, we Kissin' a password. Voice the command to attempt manual decryption:

```bash
openssl enc -aes-256-cbc -d -in .drupal.txt.enc -out .drupal.txt -base64
```

<figure><img src="../../.gitbook/assets/image (2675).png" alt=""><figcaption></figcaption></figure>

**Step 3: Automation script for brute force**

We use a Bash script to test a list of passwords (example: `rockyou.txt`).

```bash
#!/bin/bash

function ctrl_c(){
    echo -e "/n/n[!] Exiting.../n"
    tput cnorm; exit 1
}

# Ctrl+C
trap ctrl_c INT

tput civis
for password in $(cat /usr/share/wordlists/rockyou.txt); do
    openssl aes-256-cbc -d -in drupal.enc -out drupal.decrypted -pass pass:$password &>/dev/null

    if [ "$(echo $?)" == "0" ]; then
        echo -e "/n[+] The password is : $password/n"
        exit 0
    fi
done; tput cnorm
```

**Result:**

The password found is: **friends**

<figure><img src="../../.gitbook/assets/image (2676).png" alt=""><figcaption></figcaption></figure>

#### **Decrypted message**

The decrypted file contains a new password:

```bash
openssl enc -aes-256-cbc -d -in .drupal.txt.enc -out .drupal.txt -base64

friends
```

* **PencilKeyboardScanner123**

<figure><img src="../../.gitbook/assets/image (2677).png" alt=""><figcaption></figcaption></figure>
