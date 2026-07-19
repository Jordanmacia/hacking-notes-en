---
description: >-
  hashid notes for identifying password hash types, comparing likely algorithms, and
  selecting the right cracking mode for John or hashcat.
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

# Hash Type Identification with hashid

We use **hashid** to identify the hash type:

```bash
hashid hash
```

<figure><img src="../../.gitbook/assets/{1694F1C2-3C17-42FB-9D7D-9BF0B3B59F4C}.png" alt=""><figcaption></figcaption></figure>

The hash is identified as **bcrypt**.
