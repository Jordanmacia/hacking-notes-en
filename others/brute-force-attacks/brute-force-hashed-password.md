---
description: >-
  Offensive security notes for Brute Force - Hashed Password, with practical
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

# Brute Force - Hashed Password

## JOHN:

`david:$1$e7NfNpNi$A6nCwOTqrNR2oDuIKirRZ/`

**Password Decryption**:

Use `john` to crack the password:

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt hash
```

`david:Nowonly4me`

<figure><img src="../../.gitbook/assets/image (2414).png" alt=""><figcaption></figcaption></figure>

## gpp-decrypt:

Use `gpp-decrypt` to decrypt stored passwords.

```bash
gpp-decrypt 'edBSHOwhZLTjt/QS9FeIcJ83mjWA98gw9guKOhJOdcqh+ZGMeXOsQbCpZ3xUjTLfCuNH8pG5aSVYdYw/NglVmQ'
```

<figure><img src="../../.gitbook/assets/image (1651).png" alt=""><figcaption></figcaption></figure>

## Hashcat :

```bash
hashcat -a 0 -m 500 hash /usr/share/wordlists/rockyou.txt
```

<figure><img src="../../.gitbook/assets/image (665).png" alt=""><figcaption></figcaption></figure>
