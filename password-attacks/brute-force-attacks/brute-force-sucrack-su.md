---
description: >-
  sucrack brute force notes for testing Linux su passwords locally, preparing user and
  wordlist inputs, and validating privilege escalation paths.
icon: folder-tree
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

# Brute Force - sucrack

We will launch an attack against **su**:

```bash
sucrack -w 20 -u root passwords
```

<figure><img src="../../.gitbook/assets/{13E1E46B-97BA-494D-A41B-77447BA3BFCB}.png" alt=""><figcaption></figcaption></figure>

It tells us that the password is correct: **PleaseSubscribe!21**

We successfully log in as **root**.

<figure><img src="../../.gitbook/assets/image (743).png" alt="" width="563"><figcaption></figcaption></figure>
