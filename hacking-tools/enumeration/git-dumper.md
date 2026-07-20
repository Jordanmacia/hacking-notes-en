---
description: >-
  Git-Dumper notes for recovering exposed .git directories and reviewing leaked repository history during web assessments.
icon: code-branch
tags:
  - git-dumper
  - exposed-git
  - information-disclosure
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

# Git-Dumper

{% hint style="info" %}
GitDumper is a tool used to extract sensitive information from public Git repositories. It allows you to recover historical files (like passwords, API keys, or other confidential data) that were accidentally pushed to a Git repository, even after being deleted.
{% endhint %}

We discover the `.git` directory, which could indicate an exposed Git repository.

<figure><img src="../../.gitbook/assets/image (2602).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (2603).png" alt=""><figcaption></figcaption></figure>

### **File Extraction with Git-Dumper**

We use the `git-dumper` tool to extract files from the `.git` directory and analyze them:

```git
git-dumper http://dev.linkvortex.htb/.git .git
```

<figure><img src="../../.gitbook/assets/image (2604).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (2605).png" alt=""><figcaption></figcaption></figure>
