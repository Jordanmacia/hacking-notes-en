---
icon: python
---

# Python Library Hijacking (hashlib) - Linux Privilege Escalation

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
