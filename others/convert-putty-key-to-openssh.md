---
description: >-
  Offensive security notes for Convert a PuTTY key to OpenSSH, with practical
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

# Convert a PuTTY key to OpenSSH

### Convert PuTTY key to OpenSSH format

Here we convert the PuTTY key to OpenSSH format:

```bash
puttygen key.ppk -O private-openssh -o id_rsa
```

Next, make sure your private key has the right permissions:

```bash
chmod 600 id_rsa
```

#### **Connect to SSH server**

```bash
ssh -i id_rsa root@10.10.11.227
```

<figure><img src="../.gitbook/assets/image (730).png" alt=""><figcaption></figcaption></figure>
