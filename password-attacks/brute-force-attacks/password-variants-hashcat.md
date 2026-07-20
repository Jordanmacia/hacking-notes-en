---
description: >-
  Hashcat password variant notes for masks, rules, mutations, and candidate generation to
  improve cracking coverage in authorized audits.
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

# Password Variants with Hashcat

**Generation of variants with Hashcat**

With **Hashcat**, we will create variations of the password:

```bash
hashcat --stdout -r /usr/share/hashcat/rules/best64.rule password
```

<figure><img src="../../.gitbook/assets/image (741).png" alt=""><figcaption></figcaption></figure>

We will then attempt to crack the hash using **Hashcat** and the new dictionary:

```bash
hashcat -m 3200 -a 0 hash passwords
```

The password found is: **PleaseSubscribe!21**

<figure><img src="../../.gitbook/assets/image (742).png" alt=""><figcaption></figcaption></figure>
