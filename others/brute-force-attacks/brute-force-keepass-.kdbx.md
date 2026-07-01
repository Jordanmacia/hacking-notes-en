---
description: >-
  Offensive security notes for Brute Force - KeePass KDBX, with practical
  commands, exploitation workflow, validation steps, and pentesting context.
icon: key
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

# Brute Force - KeePass KDBX

## **Cracked KeePass file**

In the **Documents** directory of the **Kosure** user we find a file with the extension **.kdbx** (KeePass file).

<figure><img src="../../.gitbook/assets/{B4F89894-B8DC-43D7-8F49-C5C0AD0387CD}.png" alt=""><figcaption></figcaption></figure>

### **Extracting the hash from the KDBX file**

To extract the hash from the **KDBX** file, we use the **keepass2john** tool, which is part of **John the Ripper**:

```bash
keepass2john CEH.kdbx
```

<figure><img src="../../.gitbook/assets/image (896).png" alt=""><figcaption></figcaption></figure>

### **Hash cracking**

We use **John the Ripper** to perform a brute force attack on the extracted hash, with the list of passwords **rockyou.txt**:

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt hash
```

The discovered password is:

* `moonshine1`

<figure><img src="../../.gitbook/assets/{73E24078-BE61-4C21-B2AF-291236ECEF55}.png" alt=""><figcaption></figcaption></figure>

### **Viewing the contents of the KeePass file**

We use **KeePassXC** to open and view the contents of the **KeePass** file

<figure><img src="../../.gitbook/assets/{56F3C508-D64D-447F-931A-D205498BA437}.png" alt=""><figcaption></figcaption></figure>
