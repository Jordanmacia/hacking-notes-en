---
description: >-
  SSH private key cracking notes for converting keys to hash formats, recovering
  passphrases with John, and validating access with recovered keys.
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

# Brute Force - SSH Key

### **SSH Key Decryption:**

The extracted SSH key is protected by a passcode. New uses `ssh2john` to convert the key to a usable format by `john` and links to an attack by brute force:

<figure><img src="../../.gitbook/assets/{5368B79E-2E0F-45B7-8896-89E2EADC84F9}.png" alt="" width="371"><figcaption></figcaption></figure>

```bash
ssh2john id_rsa > id_rsa.hash
```

<figure><img src="../../.gitbook/assets/image (2419).png" alt=""><figcaption></figcaption></figure>

```bash
john -w:/usr/share/SecLists/Passwords/Leaked-Databases/rockyou.txt id_rsa.hash
```

<figure><img src="../../.gitbook/assets/image (2420).png" alt="" width="563"><figcaption></figcaption></figure>

Password found: `hunter`.

```bash
ssh -i id_rsa david@10.10.10.165
```

<figure><img src="../../.gitbook/assets/image (2421).png" alt="" width="563"><figcaption></figcaption></figure>
