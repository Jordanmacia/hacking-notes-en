---
description: >-
  KeePass memory dump notes for extracting password candidates from process memory,
  handling .mdp artifacts, and validating recovered credentials safely.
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

# KeePass memory dump (.mdp)

### **KeePass - memory dump analysis**

{% embed url="https://github.com/matro7sh/keepass-dump-masterkey" %}

We use the `.dmp` file with a Python script:

```bash
python3 poc.py KeePassDumpFull.dmp
```

This reveals unreadable characters. An online search leads us to a likely password:

<figure><img src="../.gitbook/assets/image (724).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (725).png" alt="" width="563"><figcaption></figcaption></figure>

**Result**: rødgrød med fløde

<figure><img src="../.gitbook/assets/image (726).png" alt="" width="563"><figcaption></figcaption></figure>
