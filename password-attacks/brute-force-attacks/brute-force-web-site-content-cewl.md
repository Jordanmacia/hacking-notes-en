---
description: >-
  CeWL website wordlist notes for crawling target content, generating custom password
  candidates, and improving brute force attacks in pentests.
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

# Brute Force - Website Wordlist with CeWL

### **Personalized dictionary**

Use **Cewl** to generate a dictionary based on the website:

```bash
cewl -w password.txt http://blunder.htb/ 
```

<figure><img src="../../.gitbook/assets/image (2463).png" alt="" width="563"><figcaption></figcaption></figure>
