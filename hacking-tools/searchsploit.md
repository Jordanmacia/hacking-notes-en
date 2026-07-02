---
description: >-
  Searchsploit usage notes for querying Exploit-DB locally, finding public exploits, and reviewing proof-of-concept code.
icon: magnifying-glass
tags:
  - searchsploit
  - exploit-db
  - public-exploits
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

# Searchsploit

{% hint style="info" %}
**Searchsploit** is a tool to quickly search for known exploits and vulnerability-related files from the **Exploit-DB** database. It is used on the command line and works offline, making it a handy tool for pentesters wanting to identify exploits on vulnerable systems.
{% endhint %}

{% embed url="https://www.exploit-db.com/searchsploit" %}

#### **Basic Search**

You can add as many search terms as you want. In the image below, we're looking for exploits containing the terms "oracle" and "windows".

```bash
searchsploit windows oracle 
```

<figure><img src="../.gitbook/assets/image (1036).png" alt=""><figcaption></figcaption></figure>

#### **Copying Exploit to Clipboard and Directory:**

If you want to copy the exploit to the clipboard, use "-p". For example: "searchsploit -p XYZ", where XYZ is the exploit ID. If you want to copy the exploit to your current working directory, use "-m". For example: "searchsploit -m XYZ", where XYZ is the exploit ID

```
searchsploit -m 44553
```

<figure><img src="../.gitbook/assets/image (1037).png" alt=""><figcaption></figcaption></figure>

#### **Examine an Exploit**

If you want to examine or study an exploit, use "--examine". For example: "searchsploit XYZ --examine", where XYZ is the exploit ID.

```bash
searchsploit 44553 -examine
```

<figure><img src="../.gitbook/assets/image (1038).png" alt=""><figcaption></figcaption></figure>
