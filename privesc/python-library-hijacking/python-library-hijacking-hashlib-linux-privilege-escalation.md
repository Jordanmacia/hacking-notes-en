---
title: "Python hashlib Library Hijacking | Linux Privilege Escalation"
description: >-
  Python Library Hijacking (hashlib) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.
icon: python
layout:
  title:
    visible: true
---

# Python hashlib Hijacking

## What It Is

Python library hijacking abuses Python import resolution when a privileged script imports modules from a writable location. By placing a malicious module earlier in the import path, the attacker can execute code as the privileged user. This specific page focuses on **Python Library Hijacking (hashlib)** and keeps the exploitation flow practical: identify the condition, validate it safely, then run the smallest payload needed to prove impact.

## Enumeration

Start by confirming the local context and the exact misconfiguration before running the exploit path.

```bash
python3 -c "import sys; print('/n'.join(sys.path))"
find / -name '*.py' -writable 2>/dev/null
```

## Examples
As **user jordan**, we see what the sudoers privileges are, we try to run the **Python script** as jordanmacia and it works correctly:

<figure><img src="../../.gitbook/assets/Pasted image 20231123232109.png" alt=""><figcaption></figcaption></figure>

In this case, we have **reading permissions but no writing**. We observe that it imports the **variable hashlib**. If we make a **locate** with the name of the variable, we will see where it is **stored**. Finally, we observe that in the **PATH of Python**, the first is empty and this is a vulnerability:

<figure><img src="../../.gitbook/assets/Pasted image 20231123233030.png" alt=""><figcaption></figcaption></figure>

In the same /tmp directory, we create the **hashlib.py** file with the following content. This script, when we run the script **example.py** in general, Python starts searching for these libraries in the current working directory, then in the paths defined in the **variable sys.path**.

```python
import os 
os.system("bash)
```

Finally, by running the **example.py**, it will give us access to Bash as a jordanmacia user (we will have **migrated to a user** with probably more privileges):

<figure><img src="../../.gitbook/assets/Pasted image 20231123233815.png" alt="" width="563"><figcaption></figcaption></figure>
