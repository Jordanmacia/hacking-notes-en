---
description: >-
  Offensive security notes for Hash Type Identification with hashid, with
  practical commands, exploitation workflow, validation steps, and pentesting
  context.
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

On constate que c'est **bcrypt**
